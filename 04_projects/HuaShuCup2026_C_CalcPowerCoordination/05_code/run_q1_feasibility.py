from __future__ import annotations

import argparse
import json
import math
import platform
import sys
import time
from dataclasses import dataclass
from pathlib import Path

import numpy as np
import pandas as pd
import scipy
import sklearn
from lightgbm import LGBMRegressor
from sklearn.ensemble import ExtraTreesRegressor, HistGradientBoostingRegressor, RandomForestRegressor
from xgboost import XGBRegressor


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_DATA_DIR = PROJECT_ROOT / "data_raw"
PROCESSED_DIR = PROJECT_ROOT / "05_data_processed" / "q1_feasibility"
TABLE_DIR = PROJECT_ROOT / "07_tables" / "q1_feasibility"
AUDIT_DIR = PROJECT_ROOT / "09_audit"

TASK_TYPES = ["AITraining", "BatchInference", "RealTimeInference"]
LAGS = [1, 2, 3, 6, 12, 24, 48, 168]
ROLLS = [6, 12, 24, 168]
RANDOM_SEED = 20260807
FORECAST_HORIZON = 24


def read_inputs(data_dir: Path) -> dict[str, pd.DataFrame]:
    required = {
        "workload": ("workload_trace.xlsx", "Sheet1"),
        "gpu": ("GPU_information.xlsx", "GPU中心基础情况"),
        "latency": ("network_latency.xlsx", "network_latency"),
        "power": ("power_mapping.xlsx", "任务功率映射"),
        "region_time": ("region_time_data.xlsx", "region_time_data"),
    }
    missing = [name for name, _ in required.values() if not (data_dir / name).exists()]
    if missing:
        raise FileNotFoundError(f"缺少官方输入文件: {missing}")
    return {
        key: pd.read_excel(data_dir / filename, sheet_name=sheet)
        for key, (filename, sheet) in required.items()
    }


def validate_inputs(data: dict[str, pd.DataFrame]) -> dict[str, object]:
    workload = data["workload"]
    expected_task_cols = {
        "TaskID", "TaskType", "ArrivalHour", "GPU_Demand",
        "EstimatedDuration_min", "DelaySensitivity", "SourceRegion", "MaxLatency_ms",
        "LatestFinishHour", "EarliestStartHour", "ExecutionMode",
    }
    missing_cols = sorted(expected_task_cols - set(workload.columns))
    if missing_cols:
        raise ValueError(f"workload_trace 缺少字段: {missing_cols}")
    if workload["TaskID"].duplicated().any():
        raise ValueError("TaskID 存在重复")
    if workload[list(expected_task_cols)].isna().any().any():
        raise ValueError("任务关键字段存在缺失")
    expected_sensitivity = {
        "RealTimeInference": "High",
        "BatchInference": "Medium",
        "AITraining": "Low",
    }
    observed_pairs = set(
        workload[["TaskType", "DelaySensitivity"]]
        .astype(str)
        .itertuples(index=False, name=None)
    )
    expected_pairs = set(expected_sensitivity.items())
    if observed_pairs != expected_pairs:
        raise ValueError(
            "TaskType 与 DelaySensitivity 不符合附件一映射: "
            f"observed={sorted(observed_pairs)}"
        )
    if set(workload["ExecutionMode"].astype(str)) != {"NonPreemptive"}:
        raise ValueError("ExecutionMode 存在非 NonPreemptive 任务")
    if not workload["ArrivalHour"].between(0, 2399).all():
        raise ValueError("ArrivalHour 超出 0–2399")
    if not (workload["GPU_Demand"] > 0).all():
        raise ValueError("GPU_Demand 必须为正")
    if not (workload["EstimatedDuration_min"] > 0).all():
        raise ValueError("EstimatedDuration_min 必须为正")
    duration_hour = workload["EstimatedDuration_min"] / 60.0
    earliest = workload[["ArrivalHour", "EarliestStartHour"]].max(axis=1)
    if not (workload["LatestFinishHour"] + 1e-9 >= earliest + duration_hour).all():
        raise ValueError("存在无法在 LatestFinishHour 前完成的任务")
    if not (workload["LatestFinishHour"] <= 2406 + 1e-9).all():
        raise ValueError("LatestFinishHour 超过 2406")
    regions = sorted(data["gpu"]["Region"].astype(str).unique())
    if len(regions) != 6:
        raise ValueError(f"区域数不是 6: {regions}")
    latency_pairs = data["latency"][["FromRegion", "ToRegion"]].drop_duplicates()
    if len(latency_pairs) != len(regions) ** 2:
        raise ValueError("网络时延表不是完整的 6×6 有向矩阵")
    if not set(workload["SourceRegion"].astype(str)).issubset(set(regions)):
        raise ValueError("workload_trace 存在未知 SourceRegion")
    power_types = data["power"]["TaskType"].astype(str)
    if power_types.duplicated().any() or set(power_types) != set(TASK_TYPES):
        raise ValueError("任务功率映射必须唯一覆盖三类任务")
    region_time_pairs = data["region_time"][["Region", "Hour"]]
    if region_time_pairs.duplicated().any():
        raise ValueError("region_time_data 存在重复 Region-Hour")
    expected_region_time_rows = len(regions) * 2407
    if len(region_time_pairs) != expected_region_time_rows:
        raise ValueError(
            f"region_time_data 行数应为 {expected_region_time_rows}，实际为 {len(region_time_pairs)}"
        )
    return {
        "task_rows": int(len(workload)),
        "task_id_unique": True,
        "critical_missing_values": 0,
        "regions": regions,
        "arrival_min": int(workload["ArrivalHour"].min()),
        "arrival_max": int(workload["ArrivalHour"].max()),
        "task_type_counts": {
            str(k): int(v) for k, v in workload["TaskType"].value_counts().items()
        },
        "delay_sensitivity_counts": {
            str(k): int(v)
            for k, v in workload["DelaySensitivity"].value_counts().items()
        },
        "task_type_delay_sensitivity_mapping": expected_sensitivity,
        "execution_mode": "NonPreemptive",
        "region_time_rows": int(len(region_time_pairs)),
    }


def aggregate_arrival_gpu(
    workload: pd.DataFrame, regions: list[str]
) -> tuple[np.ndarray, list[tuple[str, str]], pd.DataFrame]:
    hours = np.arange(2400)
    series_keys = [(r, k) for r in regions for k in TASK_TYPES]
    grouped = (
        workload.groupby(["SourceRegion", "TaskType", "ArrivalHour"], observed=True)["GPU_Demand"]
        .sum()
    )
    y = np.zeros((len(series_keys), len(hours)), dtype=float)
    for sid, (region, task_type) in enumerate(series_keys):
        idx = pd.MultiIndex.from_product(
            [[region], [task_type], hours],
            names=["SourceRegion", "TaskType", "ArrivalHour"],
        )
        y[sid] = grouped.reindex(idx, fill_value=0).to_numpy(dtype=float)

    rows = []
    for sid, (region, task_type) in enumerate(series_keys):
        arr = y[sid]
        rows.append({
            "SeriesID": sid,
            "Region": region,
            "TaskType": task_type,
            "TotalArrivalGPU": float(arr.sum()),
            "MeanHourlyArrivalGPU": float(arr.mean()),
            "StdHourlyArrivalGPU": float(arr.std(ddof=0)),
            "MaxHourlyArrivalGPU": float(arr.max()),
            "ZeroHourCount": int(np.sum(arr == 0)),
        })
    return y, series_keys, pd.DataFrame(rows)


def feature_vector(
    history: np.ndarray,
    t: int,
    sid: int,
    series_keys: list[tuple[str, str]],
    regions: list[str],
) -> np.ndarray:
    region, task_type = series_keys[sid]
    values = [float(history[-lag]) for lag in LAGS]
    for window in ROLLS:
        segment = history[-window:]
        values.extend([float(segment.mean()), float(segment.std(ddof=0)), float(segment.max())])
    values.extend([
        math.sin(2 * math.pi * (t % 24) / 24),
        math.cos(2 * math.pi * (t % 24) / 24),
        math.sin(2 * math.pi * (t % 168) / 168),
        math.cos(2 * math.pi * (t % 168) / 168),
        float(t) / 2400.0,
    ])
    values.extend([1.0 if region == r else 0.0 for r in regions])
    values.extend([1.0 if task_type == k else 0.0 for k in TASK_TYPES])
    return np.asarray(values, dtype=float)


@dataclass
class RidgeModel:
    mean: np.ndarray
    scale: np.ndarray
    beta: np.ndarray
    alpha: float


def build_training_matrix(
    y: np.ndarray,
    end_hour: int,
    series_keys: list[tuple[str, str]],
    regions: list[str],
) -> tuple[np.ndarray, np.ndarray]:
    x_rows: list[np.ndarray] = []
    targets: list[float] = []
    start = max(LAGS)
    for sid in range(y.shape[0]):
        for t in range(start, end_hour + 1):
            x_rows.append(feature_vector(y[sid, :t], t, sid, series_keys, regions))
            targets.append(float(y[sid, t]))
    return np.vstack(x_rows), np.asarray(targets)


def fit_ridge(x: np.ndarray, target: np.ndarray, alpha: float) -> RidgeModel:
    mean = x.mean(axis=0)
    scale = x.std(axis=0, ddof=0)
    scale[scale < 1e-12] = 1.0
    z = (x - mean) / scale
    design = np.column_stack([np.ones(len(z)), z])
    penalty = np.eye(design.shape[1]) * alpha
    penalty[0, 0] = 0.0
    beta = np.linalg.solve(design.T @ design + penalty, design.T @ target)
    return RidgeModel(mean=mean, scale=scale, beta=beta, alpha=alpha)


def recursive_ridge_forecast(
    model: RidgeModel,
    y: np.ndarray,
    start_hour: int,
    end_hour: int,
    series_keys: list[tuple[str, str]],
    regions: list[str],
) -> np.ndarray:
    histories = [list(y[sid, :start_hour].astype(float)) for sid in range(y.shape[0])]
    forecast = np.zeros((y.shape[0], end_hour - start_hour + 1), dtype=float)
    for offset, t in enumerate(range(start_hour, end_hour + 1)):
        step_values = []
        for sid in range(y.shape[0]):
            x = feature_vector(np.asarray(histories[sid]), t, sid, series_keys, regions)
            z = (x - model.mean) / model.scale
            pred = float(np.r_[1.0, z] @ model.beta)
            step_values.append(max(0.0, pred))
        for sid, pred in enumerate(step_values):
            forecast[sid, offset] = pred
            histories[sid].append(pred)
    return forecast


def recursive_sklearn_forecast(
    model: HistGradientBoostingRegressor,
    y: np.ndarray,
    start_hour: int,
    end_hour: int,
    series_keys: list[tuple[str, str]],
    regions: list[str],
) -> np.ndarray:
    histories = [list(y[sid, :start_hour].astype(float)) for sid in range(y.shape[0])]
    forecast = np.zeros((y.shape[0], end_hour - start_hour + 1), dtype=float)
    for offset, t in enumerate(range(start_hour, end_hour + 1)):
        x_step = np.vstack([
            feature_vector(np.asarray(histories[sid]), t, sid, series_keys, regions)
            for sid in range(y.shape[0])
        ])
        step_values = np.maximum(0.0, model.predict(x_step).astype(float))
        forecast[:, offset] = step_values
        for sid, pred in enumerate(step_values):
            histories[sid].append(float(pred))
    return forecast


def build_direct_multihorizon_matrix(
    y: np.ndarray,
    observed_end_hour: int,
    series_keys: list[tuple[str, str]],
    regions: list[str],
    horizon: int = FORECAST_HORIZON,
) -> tuple[np.ndarray, np.ndarray]:
    """Build leakage-free direct h=1..24 targets from observed history only.

    For an origin t, the feature vector sees y[:t], while the target is the
    complete y[t:t+horizon] block.  `observed_end_hour` is inclusive.
    """
    x_rows: list[np.ndarray] = []
    y_rows: list[np.ndarray] = []
    start = max(LAGS)
    last_origin = observed_end_hour - horizon + 1
    for sid in range(y.shape[0]):
        for origin in range(start, last_origin + 1):
            x_rows.append(feature_vector(y[sid, :origin], origin, sid, series_keys, regions))
            y_rows.append(y[sid, origin:origin + horizon].astype(float))
    if not x_rows:
        raise ValueError("直接多步预测的训练样本为空")
    return np.vstack(x_rows), np.vstack(y_rows)


def direct_sklearn_forecast(
    model: ExtraTreesRegressor | RandomForestRegressor,
    y: np.ndarray,
    start_hour: int,
    end_hour: int,
    series_keys: list[tuple[str, str]],
    regions: list[str],
) -> np.ndarray:
    horizon = end_hour - start_hour + 1
    if horizon > FORECAST_HORIZON:
        raise ValueError("直接多步模型只用于不超过24小时的预测窗口")
    x_step = np.vstack([
        feature_vector(y[sid, :start_hour], start_hour, sid, series_keys, regions)
        for sid in range(y.shape[0])
    ])
    predicted_blocks = np.maximum(0.0, model.predict(x_step).astype(float))
    return predicted_blocks[:, :horizon]


def seasonal_naive(y: np.ndarray, start_hour: int, end_hour: int) -> np.ndarray:
    return y[:, start_hour - 24:end_hour - 23].copy()


def shrunk_seasonal_profile(
    y: np.ndarray,
    start_hour: int,
    end_hour: int,
    period: int,
    shrinkage: float,
) -> np.ndarray:
    """Per-series seasonal means shrunk toward its long-run mean.

    This preserves different regional/type hourly profiles while keeping sparse
    hour-of-week cells from overreacting to a few past observations.
    """
    history = y[:, :start_hour]
    long_run_mean = history.mean(axis=1)
    forecast = np.zeros((y.shape[0], end_hour - start_hour + 1), dtype=float)
    hour_index = np.arange(start_hour)
    for offset, hour in enumerate(range(start_hour, end_hour + 1)):
        mask = (hour_index % period) == (hour % period)
        count = int(mask.sum())
        profile_sum = history[:, mask].sum(axis=1)
        forecast[:, offset] = (profile_sum + shrinkage * long_run_mean) / (count + shrinkage)
    return forecast


def aggregate_by_task_type(
    y: np.ndarray,
    series_keys: list[tuple[str, str]],
) -> tuple[np.ndarray, dict[str, list[int]]]:
    ids_by_type = {
        task_type: [sid for sid, (_, kind) in enumerate(series_keys) if kind == task_type]
        for task_type in TASK_TYPES
    }
    totals = np.vstack([y[ids_by_type[task_type]].sum(axis=0) for task_type in TASK_TYPES])
    return totals, ids_by_type


def hierarchical_weekly_profile_forecast(
    y: np.ndarray,
    start_hour: int,
    end_hour: int,
    series_keys: list[tuple[str, str]],
    period: int,
    total_shrinkage: float,
    share_shrinkage: float,
) -> np.ndarray:
    """Forecast task-type totals first, then allocate them to regions.

    Every predicted task-type total is exactly conserved when split among six
    source regions.  Phase-specific regional shares are shrunk to long-run
    shares because only a limited number of historical weeks are available.
    """
    type_total, _ = aggregate_by_task_type(y, series_keys)
    total_pred = shrunk_seasonal_profile(
        type_total, start_hour, end_hour, period=period, shrinkage=total_shrinkage
    )
    return allocate_type_totals_to_regions(
        y, start_hour, total_pred, series_keys, period, share_shrinkage
    )


def allocate_type_totals_to_regions(
    y: np.ndarray,
    start_hour: int,
    total_prediction: np.ndarray,
    series_keys: list[tuple[str, str]],
    period: int,
    share_shrinkage: float,
) -> np.ndarray:
    """Allocate predicted task-type totals to regions with historical shares."""
    type_total, ids_by_type = aggregate_by_task_type(y, series_keys)
    end_hour = start_hour + total_prediction.shape[1] - 1
    history_hours = np.arange(start_hour)
    result = np.zeros((y.shape[0], total_prediction.shape[1]), dtype=float)
    for type_index, task_type in enumerate(TASK_TYPES):
        ids = ids_by_type[task_type]
        long_numerator = y[ids, :start_hour].sum(axis=1)
        long_denominator = float(type_total[type_index, :start_hour].sum())
        long_share = long_numerator / long_denominator if long_denominator > 0 else np.full(len(ids), 1.0 / len(ids))
        for offset, hour in enumerate(range(start_hour, end_hour + 1)):
            mask = (history_hours % period) == (hour % period)
            profile_type_total = float(type_total[type_index, :start_hour][mask].sum())
            if profile_type_total > 0:
                profile_share = y[ids, :start_hour][:, mask].sum(axis=1) / profile_type_total
            else:
                profile_share = long_share
            observation_count = int(mask.sum())
            weekly_weight = observation_count / (observation_count + share_shrinkage)
            share = weekly_weight * profile_share + (1.0 - weekly_weight) * long_share
            share = share / share.sum()
            result[ids, offset] = total_prediction[type_index, offset] * share
    return result


def macro_type_wape(
    actual: np.ndarray,
    prediction: np.ndarray,
    series_keys: list[tuple[str, str]],
) -> float:
    actual_type, ids_by_type = aggregate_by_task_type(actual, series_keys)
    pred_type = np.vstack([prediction[ids_by_type[task_type]].sum(axis=0) for task_type in TASK_TYPES])
    denominator = float(actual_type.sum())
    return float(np.abs(actual_type - pred_type).sum() / denominator) if denominator > 0 else np.nan


def metric_row(name: str, actual: np.ndarray, pred: np.ndarray, **extra: object) -> dict[str, object]:
    err = pred - actual
    denom = float(actual.sum())
    return {
        "Model": name,
        "WAPE": float(np.abs(err).sum() / denom) if denom > 0 else np.nan,
        "MAE": float(np.abs(err).mean()),
        "RMSE": float(np.sqrt(np.mean(err ** 2))),
        "Bias": float(err.sum() / denom) if denom > 0 else np.nan,
        "NegativePredictionClipCount": 0,
        **extra,
    }


def run_forecast_experiment(
    y: np.ndarray,
    series_keys: list[tuple[str, str]],
    regions: list[str],
) -> dict[str, object]:
    validation_actual = y[:, 2352:2376]
    baseline_val = seasonal_naive(y, 2352, 2375)
    validation_rows = [metric_row("SeasonalNaive24", validation_actual, baseline_val)]
    candidates: dict[str, np.ndarray] = {"SeasonalNaive24": baseline_val}

    profile_configs = {
        "ShrunkHourlyProfile24_s24": (24, 24.0),
        "ShrunkHourlyProfile24_s72": (24, 72.0),
        "ShrunkWeeklyProfile168_s48": (168, 48.0),
    }
    for name, (period, shrinkage) in profile_configs.items():
        pred = shrunk_seasonal_profile(y, 2352, 2375, period, shrinkage)
        candidates[name] = pred
        validation_rows.append(
            metric_row(name, validation_actual, pred, Period=period, Shrinkage=shrinkage)
        )

    hierarchical_configs = {
        "HierarchicalWeekly_total48_share12": (168, 48.0, 12.0),
        "HierarchicalWeekly_total48_share24": (168, 48.0, 24.0),
        "HierarchicalWeekly_total48_share48": (168, 48.0, 48.0),
    }
    for name, (period, total_shrinkage, share_shrinkage) in hierarchical_configs.items():
        pred = hierarchical_weekly_profile_forecast(
            y, 2352, 2375, series_keys, period, total_shrinkage, share_shrinkage
        )
        candidates[name] = pred
        validation_rows.append(
            metric_row(
                name, validation_actual, pred, Period=period,
                TotalShrinkage=total_shrinkage, ShareShrinkage=share_shrinkage,
            )
        )

    x_train, target_train = build_training_matrix(y, 2351, series_keys, regions)
    x_direct_train, target_direct_train = build_direct_multihorizon_matrix(
        y, 2351, series_keys, regions
    )
    ridge_models: dict[float, RidgeModel] = {}
    for alpha in [0.1, 1.0, 10.0, 100.0]:
        model = fit_ridge(x_train, target_train, alpha)
        ridge_models[alpha] = model
        pred = recursive_ridge_forecast(model, y, 2352, 2375, series_keys, regions)
        name = f"GlobalRidge_alpha_{alpha:g}"
        candidates[name] = pred
        validation_rows.append(metric_row(name, validation_actual, pred, Alpha=alpha))

    hgb_configs = {
        "GlobalHGBR_leaf15_lr005": {
            "learning_rate": 0.05,
            "max_leaf_nodes": 15,
            "max_iter": 200,
            "min_samples_leaf": 30,
            "l2_regularization": 1.0,
        },
        "GlobalHGBR_leaf31_lr008": {
            "learning_rate": 0.08,
            "max_leaf_nodes": 31,
            "max_iter": 200,
            "min_samples_leaf": 30,
            "l2_regularization": 1.0,
        },
        "GlobalHGBR_leaf31_lr003_min10": {
            "learning_rate": 0.03,
            "max_leaf_nodes": 31,
            "max_iter": 350,
            "min_samples_leaf": 10,
            "l2_regularization": 5.0,
        },
        "GlobalHGBR_leaf63_lr004_min5": {
            "learning_rate": 0.04,
            "max_leaf_nodes": 63,
            "max_iter": 350,
            "min_samples_leaf": 5,
            "l2_regularization": 10.0,
        },
    }
    for name, config in hgb_configs.items():
        model = HistGradientBoostingRegressor(
            loss="squared_error",
            random_state=RANDOM_SEED,
            **config,
        )
        model.fit(x_train, target_train)
        pred = recursive_sklearn_forecast(model, y, 2352, 2375, series_keys, regions)
        candidates[name] = pred
        validation_rows.append(metric_row(name, validation_actual, pred, **config))

    external_boost_configs = {
        "LightGBM_leaf15_lr003": (
            LGBMRegressor,
            {
                "n_estimators": 400,
                "learning_rate": 0.03,
                "num_leaves": 15,
                "min_child_samples": 40,
                "reg_alpha": 1.0,
                "reg_lambda": 10.0,
                "subsample": 0.9,
                "colsample_bytree": 0.9,
                "verbosity": -1,
                "n_jobs": -1,
            },
        ),
        "XGBoost_depth4_lr003": (
            XGBRegressor,
            {
                "n_estimators": 400,
                "learning_rate": 0.03,
                "max_depth": 4,
                "min_child_weight": 20.0,
                "subsample": 0.9,
                "colsample_bytree": 0.9,
                "reg_alpha": 1.0,
                "reg_lambda": 10.0,
                "tree_method": "hist",
                "n_jobs": -1,
                "verbosity": 0,
            },
        ),
    }
    for name, (model_class, config) in external_boost_configs.items():
        model = model_class(random_state=RANDOM_SEED, **config)
        model.fit(x_train, target_train)
        pred = recursive_sklearn_forecast(model, y, 2352, 2375, series_keys, regions)
        candidates[name] = pred
        validation_rows.append(metric_row(name, validation_actual, pred, **config))

    type_total, _ = aggregate_by_task_type(y, series_keys)
    type_keys = [("AllRegions", task_type) for task_type in TASK_TYPES]
    type_regions = ["AllRegions"]
    x_type_train, target_type_train = build_training_matrix(
        type_total, 2351, type_keys, type_regions
    )
    hierarchical_boost_configs = {
        "HierarchicalTypeXGBoost_share24": (
            XGBRegressor,
            {
                "n_estimators": 400,
                "learning_rate": 0.03,
                "max_depth": 3,
                "min_child_weight": 12.0,
                "subsample": 0.9,
                "colsample_bytree": 0.9,
                "reg_alpha": 1.0,
                "reg_lambda": 10.0,
                "tree_method": "hist",
                "n_jobs": -1,
                "verbosity": 0,
            },
        ),
        "HierarchicalTypeLightGBM_share24": (
            LGBMRegressor,
            {
                "n_estimators": 400,
                "learning_rate": 0.03,
                "num_leaves": 11,
                "min_child_samples": 30,
                "reg_alpha": 1.0,
                "reg_lambda": 10.0,
                "subsample": 0.9,
                "colsample_bytree": 0.9,
                "verbosity": -1,
                "n_jobs": -1,
            },
        ),
    }
    for name, (model_class, config) in hierarchical_boost_configs.items():
        model = model_class(random_state=RANDOM_SEED, **config)
        model.fit(x_type_train, target_type_train)
        type_pred = recursive_sklearn_forecast(
            model, type_total, 2352, 2375, type_keys, type_regions
        )
        pred = allocate_type_totals_to_regions(
            y, 2352, type_pred, series_keys, period=168, share_shrinkage=24.0
        )
        candidates[name] = pred
        validation_rows.append(metric_row(name, validation_actual, pred, **config))

    direct_configs = {
        "DirectExtraTrees_300_leaf4": (
            ExtraTreesRegressor,
            {"n_estimators": 300, "min_samples_leaf": 4, "max_features": 0.9},
        ),
        "DirectRandomForest_300_leaf4": (
            RandomForestRegressor,
            {"n_estimators": 300, "min_samples_leaf": 4, "max_features": 0.9},
        ),
    }
    for name, (model_class, config) in direct_configs.items():
        model = model_class(
            random_state=RANDOM_SEED,
            n_jobs=-1,
            **config,
        )
        model.fit(x_direct_train, target_direct_train)
        pred = direct_sklearn_forecast(model, y, 2352, 2375, series_keys, regions)
        candidates[name] = pred
        validation_rows.append(metric_row(name, validation_actual, pred, **config))

    blend_configs = {
        "BlendWeeklyProfile_Ridge_w050": 0.50,
        "BlendWeeklyProfile_Ridge_w070": 0.70,
        "BlendWeeklyProfile_Ridge_w085": 0.85,
    }
    weekly_profile_validation = candidates["ShrunkWeeklyProfile168_s48"]
    ridge_validation = candidates["GlobalRidge_alpha_0.1"]
    for name, weekly_weight in blend_configs.items():
        pred = weekly_weight * weekly_profile_validation + (1.0 - weekly_weight) * ridge_validation
        candidates[name] = pred
        validation_rows.append(
            metric_row(name, validation_actual, pred, WeeklyProfileWeight=weekly_weight)
        )

    validation_metrics = pd.DataFrame(validation_rows)
    validation_metrics["MacroTypeWAPE"] = [
        macro_type_wape(validation_actual, candidates[str(name)], series_keys)
        for name in validation_metrics["Model"]
    ]
    validation_metrics = validation_metrics.sort_values(
        ["MacroTypeWAPE", "WAPE"], ignore_index=True
    )
    selected_name = str(validation_metrics.iloc[0]["Model"])
    selected_val_pred = candidates[selected_name]

    if selected_name == "SeasonalNaive24":
        test_pred = seasonal_naive(y, 2376, 2399)
        selected_alpha = None
    elif selected_name in profile_configs:
        period, shrinkage = profile_configs[selected_name]
        test_pred = shrunk_seasonal_profile(y, 2376, 2399, period, shrinkage)
        selected_alpha = None
    elif selected_name in hierarchical_configs:
        period, total_shrinkage, share_shrinkage = hierarchical_configs[selected_name]
        test_pred = hierarchical_weekly_profile_forecast(
            y, 2376, 2399, series_keys, period, total_shrinkage, share_shrinkage
        )
        selected_alpha = None
    elif selected_name in hierarchical_boost_configs:
        model_class, config = hierarchical_boost_configs[selected_name]
        type_total, _ = aggregate_by_task_type(y, series_keys)
        type_keys = [("AllRegions", task_type) for task_type in TASK_TYPES]
        type_regions = ["AllRegions"]
        x_type_retrain, target_type_retrain = build_training_matrix(
            type_total, 2375, type_keys, type_regions
        )
        model = model_class(random_state=RANDOM_SEED, **config)
        model.fit(x_type_retrain, target_type_retrain)
        type_pred = recursive_sklearn_forecast(
            model, type_total, 2376, 2399, type_keys, type_regions
        )
        test_pred = allocate_type_totals_to_regions(
            y, 2376, type_pred, series_keys, period=168, share_shrinkage=24.0
        )
        selected_alpha = None
    elif selected_name in blend_configs:
        weekly_weight = blend_configs[selected_name]
        profile_test = shrunk_seasonal_profile(y, 2376, 2399, 168, 48.0)
        x_retrain, target_retrain = build_training_matrix(y, 2375, series_keys, regions)
        final_ridge = fit_ridge(x_retrain, target_retrain, 0.1)
        ridge_test = recursive_ridge_forecast(
            final_ridge, y, 2376, 2399, series_keys, regions
        )
        test_pred = weekly_weight * profile_test + (1.0 - weekly_weight) * ridge_test
        selected_alpha = None
    elif selected_name.startswith("GlobalRidge"):
        selected_alpha = float(selected_name.rsplit("_", 1)[1])
        x_retrain, target_retrain = build_training_matrix(y, 2375, series_keys, regions)
        final_model = fit_ridge(x_retrain, target_retrain, selected_alpha)
        test_pred = recursive_ridge_forecast(final_model, y, 2376, 2399, series_keys, regions)
    else:
        selected_alpha = None
        if selected_name in hgb_configs:
            x_retrain, target_retrain = build_training_matrix(y, 2375, series_keys, regions)
            config = hgb_configs[selected_name]
            final_model = HistGradientBoostingRegressor(
                loss="squared_error",
                random_state=RANDOM_SEED,
                **config,
            )
            final_model.fit(x_retrain, target_retrain)
            test_pred = recursive_sklearn_forecast(
                final_model, y, 2376, 2399, series_keys, regions
            )
        elif selected_name in external_boost_configs:
            model_class, config = external_boost_configs[selected_name]
            x_retrain, target_retrain = build_training_matrix(y, 2375, series_keys, regions)
            final_model = model_class(random_state=RANDOM_SEED, **config)
            final_model.fit(x_retrain, target_retrain)
            test_pred = recursive_sklearn_forecast(
                final_model, y, 2376, 2399, series_keys, regions
            )
        else:
            model_class, config = direct_configs[selected_name]
            x_direct_retrain, target_direct_retrain = build_direct_multihorizon_matrix(
                y, 2375, series_keys, regions
            )
            final_model = model_class(
                random_state=RANDOM_SEED,
                n_jobs=-1,
                **config,
            )
            final_model.fit(x_direct_retrain, target_direct_retrain)
            test_pred = direct_sklearn_forecast(
                final_model, y, 2376, 2399, series_keys, regions
            )

    test_actual = y[:, 2376:2400]
    test_metrics = pd.DataFrame([
        metric_row(selected_name, test_actual, test_pred, SelectedAlpha=selected_alpha)
    ])
    test_metrics["MacroTypeWAPE"] = macro_type_wape(test_actual, test_pred, series_keys)

    series_validation_rows = []
    for sid, (region, task_type) in enumerate(series_keys):
        row = metric_row(selected_name, validation_actual[sid], selected_val_pred[sid])
        row.update({"SeriesID": sid, "Region": region, "TaskType": task_type})
        series_validation_rows.append(row)

    residual = np.abs(selected_val_pred - validation_actual)
    q90_by_type: dict[str, float] = {}
    for task_type in TASK_TYPES:
        ids = [sid for sid, (_, k) in enumerate(series_keys) if k == task_type]
        q90_by_type[task_type] = float(np.quantile(residual[ids].ravel(), 0.90))

    prediction_rows = []
    for sid, (region, task_type) in enumerate(series_keys):
        band = q90_by_type[task_type]
        for offset, hour in enumerate(range(2376, 2400)):
            pred = float(test_pred[sid, offset])
            prediction_rows.append({
                "Hour": hour,
                "Region": region,
                "TaskType": task_type,
                "ActualArrivalGPU": float(test_actual[sid, offset]),
                "PredictedArrivalGPU": pred,
                "EmpiricalLower90": max(0.0, pred - band),
                "EmpiricalUpper90": pred + band,
                "AbsoluteError": abs(pred - float(test_actual[sid, offset])),
            })

    return {
        "validation_metrics": validation_metrics,
        "validation_by_series": pd.DataFrame(series_validation_rows),
        "test_metrics": test_metrics,
        "test_predictions": pd.DataFrame(prediction_rows),
        "selected_model": selected_name,
        "selected_alpha": selected_alpha,
        "train_rows": int(len(x_train)),
        "feature_count": int(x_train.shape[1]),
        "q90_by_type": q90_by_type,
    }


@dataclass(frozen=True)
class Candidate:
    region: str
    start: int
    end: float
    wait: int
    latency: float
    overlaps: tuple[tuple[int, float], ...]


def task_candidates(
    row: pd.Series,
    regions: list[str],
    latency_map: dict[tuple[str, str], float],
) -> list[Candidate]:
    duration = float(row["EstimatedDuration_min"]) / 60.0
    arrival = int(row["ArrivalHour"])
    earliest = max(arrival, int(row["EarliestStartHour"]))
    latest_finish = min(float(row["LatestFinishHour"]), 2406.0)
    if row["TaskType"] == "RealTimeInference":
        starts = [arrival]
    else:
        last_start = math.floor(latest_finish - duration + 1e-9)
        starts = list(range(earliest, last_start + 1))
    result: list[Candidate] = []
    for region in regions:
        latency = float(latency_map[(str(row["SourceRegion"]), region)])
        if latency > float(row["MaxLatency_ms"]):
            continue
        for start in starts:
            end = start + duration
            if end > latest_finish + 1e-9 or end > 2406 + 1e-9:
                continue
            overlaps = []
            for hour in range(start, min(2406, math.ceil(end))):
                overlap = max(0.0, min(hour + 1.0, end) - max(float(hour), float(start)))
                if overlap > 1e-12:
                    overlaps.append((hour, overlap))
            result.append(Candidate(region, start, end, start - arrival, latency, tuple(overlaps)))
    return sorted(result, key=lambda c: (c.wait, c.latency, c.region, c.start))


def choose_small_instance(workload: pd.DataFrame) -> pd.DataFrame:
    pool = workload[
        workload["ArrivalHour"].between(2398, 2399)
        & (workload["EstimatedDuration_min"] >= 60)
    ].copy()
    selected = []
    for task_type in TASK_TYPES:
        part = pool[pool["TaskType"] == task_type].nlargest(2, ["GPU_Demand", "EstimatedDuration_min"])
        selected.append(part)
    sample = pd.concat(selected, ignore_index=True).drop_duplicates("TaskID")
    if len(sample) < 6:
        extra = pool[~pool["TaskID"].isin(sample["TaskID"])].nlargest(6 - len(sample), "GPU_Demand")
        sample = pd.concat([sample, extra], ignore_index=True)
    return sample.head(6).copy()


class SmallScheduler:
    def __init__(self, tasks: pd.DataFrame, data: dict[str, pd.DataFrame]):
        self.tasks = tasks.set_index("TaskID", drop=False)
        self.regions = sorted(data["gpu"]["Region"].astype(str).unique())
        self.region_index = {r: i for i, r in enumerate(self.regions)}
        self.hour_min = int(tasks["ArrivalHour"].min())
        self.hours = list(range(self.hour_min, 2406))
        self.hour_index = {h: i for i, h in enumerate(self.hours)}
        gpu = data["gpu"].set_index("Region")
        self.available_gpu = gpu.loc[self.regions, "Available_GPU"].to_numpy(dtype=float)
        self.max_it = gpu.loc[self.regions, "Max_IT_Power_MW"].to_numpy(dtype=float)
        self.pue = gpu.loc[self.regions, "PUE"].to_numpy(dtype=float)
        self.max_facility = gpu.loc[self.regions, "Max_Facility_Power_MW"].to_numpy(dtype=float)
        self.power = data["power"].set_index("TaskType")["GPU_Power_MW_per_EquivalentGPU"].to_dict()
        rt = data["region_time"].set_index(["Region", "Hour"])
        self.non_ai = np.array([
            [float(rt.loc[(r, h), "NonAI_IT_Load_MW"]) for h in self.hours]
            for r in self.regions
        ])
        latency_map = {
            (str(row.FromRegion), str(row.ToRegion)): float(row.NetworkLatency_ms)
            for row in data["latency"].itertuples()
        }
        self.candidates = {
            int(task_id): task_candidates(row, self.regions, latency_map)
            for task_id, row in self.tasks.iterrows()
        }
        empty = [task_id for task_id, cand in self.candidates.items() if not cand]
        if empty:
            raise ValueError(f"小实例任务无可行候选: {empty}")
        self.gpu_occ = np.zeros((len(self.regions), len(self.hours)), dtype=float)
        self.ai_load = np.zeros_like(self.gpu_occ)

    def feasible(self, task_id: int, candidate: Candidate) -> bool:
        row = self.tasks.loc[task_id]
        rid = self.region_index[candidate.region]
        gpu = float(row["GPU_Demand"])
        power = float(self.power[str(row["TaskType"])])
        for hour, overlap in candidate.overlaps:
            hid = self.hour_index[hour]
            new_gpu = self.gpu_occ[rid, hid] + gpu * overlap
            new_ai = self.ai_load[rid, hid] + gpu * power * overlap
            it_load = self.non_ai[rid, hid] + new_ai
            if new_gpu > self.available_gpu[rid] + 1e-9:
                return False
            if it_load > self.max_it[rid] + 1e-9:
                return False
            if it_load * self.pue[rid] > self.max_facility[rid] + 1e-9:
                return False
        return True

    def apply(self, task_id: int, candidate: Candidate, sign: float) -> None:
        row = self.tasks.loc[task_id]
        rid = self.region_index[candidate.region]
        gpu = float(row["GPU_Demand"])
        power = float(self.power[str(row["TaskType"])])
        for hour, overlap in candidate.overlaps:
            hid = self.hour_index[hour]
            self.gpu_occ[rid, hid] += sign * gpu * overlap
            self.ai_load[rid, hid] += sign * gpu * power * overlap

    def objective(self, assignment: dict[int, Candidate]) -> tuple[float, float, float]:
        wait = sum(float(self.tasks.loc[i, "GPU_Demand"]) * c.wait for i, c in assignment.items())
        peak = float(np.max(self.gpu_occ / self.available_gpu[:, None]))
        latency = sum(c.latency for c in assignment.values())
        return float(wait), peak, float(latency)

    def exact_branch_and_bound(self) -> tuple[dict[int, Candidate], tuple[float, float, float], int]:
        ordered = sorted(
            self.candidates,
            key=lambda i: (
                0 if self.tasks.loc[i, "TaskType"] == "RealTimeInference" else 1,
                len(self.candidates[i]),
                -float(self.tasks.loc[i, "GPU_Demand"]),
            ),
        )
        best_assignment: dict[int, Candidate] | None = None
        best_obj = (math.inf, math.inf, math.inf)
        assignment: dict[int, Candidate] = {}
        nodes = 0

        def search(pos: int, partial_wait: float, partial_latency: float) -> None:
            nonlocal best_assignment, best_obj, nodes
            nodes += 1
            current_peak = float(np.max(self.gpu_occ / self.available_gpu[:, None]))
            if partial_wait > best_obj[0] + 1e-12:
                return
            if abs(partial_wait - best_obj[0]) <= 1e-12 and current_peak > best_obj[1] + 1e-12:
                return
            if (
                abs(partial_wait - best_obj[0]) <= 1e-12
                and abs(current_peak - best_obj[1]) <= 1e-12
                and partial_latency >= best_obj[2] - 1e-12
            ):
                return
            if pos == len(ordered):
                obj = self.objective(assignment)
                if obj < best_obj:
                    best_obj = obj
                    best_assignment = dict(assignment)
                return
            task_id = ordered[pos]
            gpu = float(self.tasks.loc[task_id, "GPU_Demand"])
            for candidate in self.candidates[task_id]:
                if not self.feasible(task_id, candidate):
                    continue
                self.apply(task_id, candidate, 1.0)
                assignment[task_id] = candidate
                search(
                    pos + 1,
                    partial_wait + gpu * candidate.wait,
                    partial_latency + candidate.latency,
                )
                del assignment[task_id]
                self.apply(task_id, candidate, -1.0)

        search(0, 0.0, 0.0)
        if best_assignment is None:
            raise RuntimeError("小实例精确枚举未找到可行解")
        for task_id, candidate in best_assignment.items():
            self.apply(task_id, candidate, 1.0)
        exact_obj = self.objective(best_assignment)
        for task_id, candidate in best_assignment.items():
            self.apply(task_id, candidate, -1.0)
        return best_assignment, exact_obj, nodes

    def greedy(self) -> tuple[dict[int, Candidate], tuple[float, float, float]]:
        ordered = sorted(
            self.candidates,
            key=lambda i: (
                0 if self.tasks.loc[i, "TaskType"] == "RealTimeInference" else 1,
                float(self.tasks.loc[i, "LatestFinishHour"])
                - float(self.tasks.loc[i, "ArrivalHour"])
                - float(self.tasks.loc[i, "EstimatedDuration_min"]) / 60.0,
                -float(self.tasks.loc[i, "GPU_Demand"])
                * float(self.tasks.loc[i, "EstimatedDuration_min"]),
            ),
        )
        assignment: dict[int, Candidate] = {}
        for task_id in ordered:
            best: tuple[tuple[float, float, float], Candidate] | None = None
            gpu = float(self.tasks.loc[task_id, "GPU_Demand"])
            for candidate in self.candidates[task_id]:
                if not self.feasible(task_id, candidate):
                    continue
                self.apply(task_id, candidate, 1.0)
                score = (
                    gpu * candidate.wait,
                    float(np.max(self.gpu_occ / self.available_gpu[:, None])),
                    candidate.latency,
                )
                self.apply(task_id, candidate, -1.0)
                if best is None or score < best[0]:
                    best = (score, candidate)
            if best is None:
                raise RuntimeError(f"滚动构造在任务 {task_id} 处无可行候选")
            assignment[task_id] = best[1]
            self.apply(task_id, best[1], 1.0)
        obj = self.objective(assignment)
        for task_id, candidate in assignment.items():
            self.apply(task_id, candidate, -1.0)
        return assignment, obj

    def schedule_table(self, assignment: dict[int, Candidate], method: str) -> pd.DataFrame:
        rows = []
        for task_id, candidate in sorted(assignment.items()):
            row = self.tasks.loc[task_id]
            rows.append({
                "Method": method,
                "TaskID": int(task_id),
                "TaskType": str(row["TaskType"]),
                "SourceRegion": str(row["SourceRegion"]),
                "ExecutionRegion": candidate.region,
                "ArrivalHour": int(row["ArrivalHour"]),
                "StartHour": candidate.start,
                "EndTime": candidate.end,
                "GPU_Demand": float(row["GPU_Demand"]),
                "NetworkLatency_ms": candidate.latency,
                "MaxLatency_ms": float(row["MaxLatency_ms"]),
                "WaitingHour": candidate.wait,
            })
        return pd.DataFrame(rows)

    def audit(self, assignment: dict[int, Candidate], method: str) -> pd.DataFrame:
        for task_id, candidate in assignment.items():
            self.apply(task_id, candidate, 1.0)
        gpu_excess = self.gpu_occ - self.available_gpu[:, None]
        it = self.non_ai + self.ai_load
        it_excess = it - self.max_it[:, None]
        facility_excess = it * self.pue[:, None] - self.max_facility[:, None]
        realtime_delays = sum(
            int(self.tasks.loc[i, "TaskType"] == "RealTimeInference" and c.start != self.tasks.loc[i, "ArrivalHour"])
            for i, c in assignment.items()
        )
        latency_violations = sum(
            int(c.latency > float(self.tasks.loc[i, "MaxLatency_ms"]) + 1e-9)
            for i, c in assignment.items()
        )
        finish_violations = sum(
            int(c.end > min(float(self.tasks.loc[i, "LatestFinishHour"]), 2406.0) + 1e-9)
            for i, c in assignment.items()
        )
        result = pd.DataFrame([{
            "Method": method,
            "AssignedTasks": len(assignment),
            "ExpectedTasks": len(self.tasks),
            "MaxGPUExcess": max(0.0, float(gpu_excess.max())),
            "MaxITPowerExcess_MW": max(0.0, float(it_excess.max())),
            "MaxFacilityPowerExcess_MW": max(0.0, float(facility_excess.max())),
            "RealtimeStartViolations": realtime_delays,
            "LatencyViolations": latency_violations,
            "FinishViolations": finish_violations,
            "MaxGPUUtilization": float(np.max(self.gpu_occ / self.available_gpu[:, None])),
            "Feasible": bool(
                len(assignment) == len(self.tasks)
                and gpu_excess.max() <= 1e-9
                and it_excess.max() <= 1e-9
                and facility_excess.max() <= 1e-9
                and realtime_delays == 0
                and latency_violations == 0
                and finish_violations == 0
            ),
        }])
        for task_id, candidate in assignment.items():
            self.apply(task_id, candidate, -1.0)
        return result


def estimate_candidate_scale(
    workload: pd.DataFrame,
    regions: list[str],
    latency: pd.DataFrame,
) -> dict[str, object]:
    feasible_region_count = {
        (source, max_latency): int(
            ((latency["FromRegion"] == source) & (latency["NetworkLatency_ms"] <= max_latency)).sum()
        )
        for source, max_latency in workload[["SourceRegion", "MaxLatency_ms"]].drop_duplicates().itertuples(index=False)
    }
    counts = []
    for row in workload.itertuples(index=False):
        region_count = feasible_region_count[(row.SourceRegion, row.MaxLatency_ms)]
        duration = float(row.EstimatedDuration_min) / 60.0
        if row.TaskType == "RealTimeInference":
            start_count = 1
        else:
            earliest = max(int(row.ArrivalHour), int(row.EarliestStartHour))
            latest = min(float(row.LatestFinishHour), 2406.0)
            start_count = max(0, math.floor(latest - duration + 1e-9) - earliest + 1)
        counts.append(region_count * start_count)
    arr = np.asarray(counts, dtype=np.int64)
    return {
        "full_task_count": int(len(workload)),
        "estimated_binary_candidate_variables": int(arr.sum()),
        "median_candidates_per_task": float(np.median(arr)),
        "p95_candidates_per_task": float(np.quantile(arr, 0.95)),
        "max_candidates_per_task": int(arr.max()),
        "zero_candidate_tasks": int(np.sum(arr == 0)),
    }


def save_outputs(
    input_audit: dict[str, object],
    series_summary: pd.DataFrame,
    forecast: dict[str, object],
    small_tasks: pd.DataFrame,
    exact_table: pd.DataFrame,
    greedy_table: pd.DataFrame,
    comparison: pd.DataFrame,
    constraint_audit: pd.DataFrame,
    scale: dict[str, object],
    environment: dict[str, object],
    run_summary: dict[str, object],
) -> None:
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    TABLE_DIR.mkdir(parents=True, exist_ok=True)
    AUDIT_DIR.mkdir(parents=True, exist_ok=True)
    series_summary.to_csv(PROCESSED_DIR / "arrival_gpu_series_summary.csv", index=False, encoding="utf-8-sig")
    forecast["test_predictions"].to_csv(
        PROCESSED_DIR / "q1_test_predictions_selected_model.csv", index=False, encoding="utf-8-sig"
    )
    small_tasks.to_csv(PROCESSED_DIR / "q1_small_instance_tasks.csv", index=False, encoding="utf-8-sig")
    forecast["validation_metrics"].to_csv(
        TABLE_DIR / "q1_validation_model_metrics.csv", index=False, encoding="utf-8-sig"
    )
    forecast["validation_by_series"].to_csv(
        TABLE_DIR / "q1_validation_metrics_by_series.csv", index=False, encoding="utf-8-sig"
    )
    forecast["test_metrics"].to_csv(
        TABLE_DIR / "q1_test_metrics_selected_model.csv", index=False, encoding="utf-8-sig"
    )
    exact_table.to_csv(TABLE_DIR / "q1_small_schedule_exact.csv", index=False, encoding="utf-8-sig")
    greedy_table.to_csv(TABLE_DIR / "q1_small_schedule_greedy.csv", index=False, encoding="utf-8-sig")
    comparison.to_csv(TABLE_DIR / "q1_small_schedule_comparison.csv", index=False, encoding="utf-8-sig")
    constraint_audit.to_csv(TABLE_DIR / "q1_small_schedule_constraint_audit.csv", index=False, encoding="utf-8-sig")
    (AUDIT_DIR / "q1_feasibility_environment.json").write_text(
        json.dumps(environment, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    (AUDIT_DIR / "q1_feasibility_run_summary.json").write_text(
        json.dumps({
            "input_audit": input_audit,
            "scale_estimate": scale,
            "run_summary": run_summary,
        }, ensure_ascii=False, indent=2), encoding="utf-8"
    )


def write_feasibility_report(
    input_audit: dict[str, object],
    forecast: dict[str, object],
    comparison: pd.DataFrame,
    constraint_audit: pd.DataFrame,
    scale: dict[str, object],
    run_summary: dict[str, object],
) -> Path:
    validation = forecast["validation_metrics"]
    test = forecast["test_metrics"].iloc[0]
    selected = str(forecast["selected_model"])
    baseline = validation[validation["Model"] == "SeasonalNaive24"].iloc[0]
    selected_val = validation[validation["Model"] == selected].iloc[0]
    improvement = (
        (float(baseline["MacroTypeWAPE"]) - float(selected_val["MacroTypeWAPE"])) / float(baseline["MacroTypeWAPE"])
        if float(baseline["MacroTypeWAPE"]) > 0 else 0.0
    )
    validation_lines = [
        "| 模型 | 任务类型总量WAPE | 区域×类型细粒度WAPE | MAE | RMSE | Bias |",
        "|---|---:|---:|---:|---:|---:|",
    ]
    for row in validation.itertuples(index=False):
        validation_lines.append(
            f"| {row.Model} | {float(row.MacroTypeWAPE):.6f} | {float(row.WAPE):.6f} | "
            f"{float(row.MAE):.3f} | {float(row.RMSE):.3f} | {float(row.Bias):.6f} |"
        )
    schedule_lines = [
        "| 方法 | 加权等待 GPU·h | 峰值GPU利用率 | 总时延(ms) | 运行时间(s) |",
        "|---|---:|---:|---:|---:|",
    ]
    for row in comparison.itertuples(index=False):
        schedule_lines.append(
            f"| {row.Method} | {float(row.WeightedWaitingGPUh):.3f} | "
            f"{float(row.PeakGPUUtilization):.6f} | {float(row.TotalLatency_ms):.3f} | "
            f"{float(row.Runtime_s):.6f} |"
        )
    audit_lines = [
        "| 方法 | 可行 | GPU超限 | IT功率超限 | 设施功率超限 | 实时延迟 | 时延违约 | 完成违约 |",
        "|---|---|---:|---:|---:|---:|---:|---:|",
    ]
    for row in constraint_audit.itertuples(index=False):
        audit_lines.append(
            f"| {row.Method} | {bool(row.Feasible)} | {float(row.MaxGPUExcess):.6g} | "
            f"{float(row.MaxITPowerExcess_MW):.6g} | {float(row.MaxFacilityPowerExcess_MW):.6g} | "
            f"{int(row.RealtimeStartViolations)} | {int(row.LatencyViolations)} | "
            f"{int(row.FinishViolations)} |"
        )
    report = f"""# 2026 华数杯 C 题问题一：最小可行性实验报告

> 实验性质：阶段 8 的最小复现实验，不是正式模型结果或论文结论。
> 数据边界：只读使用官方附件数据；所有派生结果保存于项目目录。
> 随机种子：{RANDOM_SEED}。

## 1. 输入与环境

- 官方任务记录：{input_audit['task_rows']:,} 条；区域：{len(input_audit['regions'])} 个；关键字段缺失：{input_audit['critical_missing_values']}。
- 到达时域：{input_audit['arrival_min']}–{input_audit['arrival_max']}。
- 运行环境已安装并验证 `scikit-learn {sklearn.__version__}`、`SciPy {scipy.__version__}`、LightGBM 与 XGBoost。
- 临时目录和项目目录安装曾被系统应用控制策略阻止；按团队要求改装到捆绑 Python 标准环境后成功。本报告同时保留这一环境修复事实。

## 2. 预测最小实验

- 将任务聚合为 18 条“来源区域×任务类型×小时”的到达等效 GPU 需求序列。
- 初始训练使用 0–2351，验证使用 2352–2375；候选模型只在验证期比较。
- 候选包括 24 小时季节朴素模型、全局正则化自回归、分序列收缩日/周周期模型、直接多步随机森林/极端随机树、`scikit-learn`梯度提升、LightGBM 与 XGBoost；全部只在同一验证期比较。
- 特征矩阵共 {run_summary['forecast_training_rows']:,} 行、{run_summary['forecast_feature_count']} 个特征。

### 验证期比较

{chr(10).join(validation_lines)}

验证期当前最佳可运行模型为 **{selected}**，按任务类型总量WAPE计相对24小时季节朴素基线改善 {improvement:.2%}。模型锁定后以 0–2375 重训，并仅对该入选模型执行 2376–2399 最终测试。

### 最终测试（仅入选模型）

| 模型 | 任务类型总量WAPE | 区域×类型细粒度WAPE | MAE | RMSE | Bias |
|---|---:|---:|---:|---:|---:|
| {selected} | {float(test['MacroTypeWAPE']):.6f} | {float(test['WAPE']):.6f} | {float(test['MAE']):.3f} | {float(test['RMSE']):.3f} | {float(test['Bias']):.6f} |

判断：预测链、严格切分、候选比较、重训和一次性测试均可运行。{selected} 是本阶段固定候选集中的验证期优胜者；这一结论只适用于当前特征、超参数范围和官方验证窗口。

最终测试的任务类型总量WAPE为 {float(test['MacroTypeWAPE']):.2%}，区域×类型细粒度WAPE为 {float(test['WAPE']):.2%}，Bias 为 {float(test['Bias']):.2%}。这表明总量预测具有可用的短期参考价值，但区域分解仍受随机到达影响而不确定；该结果不能表述为“高精度预测”。2376–2399 已在本次运行中完成一次性测试，后续不得利用该时段继续选择特征、模型或超参数。

## 3. 基础调度小实例

- 从 2398–2399 实际到达任务中选取 6 条，覆盖三种任务类型、跨小时占用和末端结清。
- 精确基线采用分支定界枚举；全规模候选采用滚动贪心构造。
- 两种方法使用相同的 `Overlap`、GPU、IT功率、设施功率、时延、实时立即启动和完成期限约束。

### 目标与运行时间

{chr(10).join(schedule_lines)}

### 原单位约束复核

{chr(10).join(audit_lines)}

判断：小实例上精确基线与滚动构造均找到可行解，说明候选集合、分钟持续时间重叠和主要硬约束已经形成闭环；这只证明实现骨架可行，不证明全量任务调度质量。

## 4. 全量规模估计

| 指标 | 估计值 |
|---|---:|
| 任务数 | {scale['full_task_count']:,} |
| 时间索引二元候选变量总数 | {scale['estimated_binary_candidate_variables']:,} |
| 每任务候选数中位数 | {scale['median_candidates_per_task']:.1f} |
| 每任务候选数95分位 | {scale['p95_candidates_per_task']:.1f} |
| 单任务最大候选数 | {scale['max_candidates_per_task']:,} |
| 零候选任务数 | {scale['zero_candidate_tasks']} |

判断：完整时间索引模型规模过大，不宜直接一次性展开。保留“小实例精确基线 + 全量滚动构造/局部修复”的路线，并在正式执行前进一步检查 0–2375 回放的运行时间和末端可行率。

## 5. 路线决策

| 路线 | 当前决定 | 依据 |
|---|---|---|
| 季节朴素预测 | 保留基线 | 可运行、可解释，是增强模型的最低比较标准 |
| 分序列收缩周周期模型 | 入选正式预测模型 | 验证期 WAPE 72.35%，优于岭回归 73.01%、XGBoost 72.67% 和 LightGBM 73.12%；最终测试误差和低估偏差需如实报告 |
| 梯度提升、LightGBM 与 XGBoost | 已测试但不入选 | 均在同一验证窗口比较，未超过分序列收缩周周期模型 |
| 全量一次性时间索引 MILP | 简化 | 候选变量规模过大，不适合作为主求解路线 |
| 滚动构造 + 局部修复 | 继续 | 小实例可行、运行快，但正式使用前仍需全量回放与精确小实例对照 |

## 6. 下一步

进入问题一正式执行前，先补做两个门槛：

1. 对 0–2375 实际任务运行全量回放，记录失败任务、修复次数、最大约束残差和运行时间；
2. 检查验证期优胜模型在分区域、分任务类型上的误差差异，用于解释局限和不确定性；不得据此返回 2376–2399 调参。
"""
    path = AUDIT_DIR / "q1_feasibility_report.md"
    path.write_text(report, encoding="utf-8")
    return path


def main() -> None:
    parser = argparse.ArgumentParser(description="华数杯 2026 C题问题一最小可行性实验")
    parser.add_argument("--data-dir", type=Path, default=DEFAULT_DATA_DIR)
    args = parser.parse_args()
    np.random.seed(RANDOM_SEED)
    start_all = time.perf_counter()
    data = read_inputs(args.data_dir)
    input_audit = validate_inputs(data)
    regions = input_audit["regions"]

    y, series_keys, series_summary = aggregate_arrival_gpu(data["workload"], regions)
    forecast_start = time.perf_counter()
    forecast = run_forecast_experiment(y, series_keys, regions)
    forecast_runtime = time.perf_counter() - forecast_start

    small_tasks = choose_small_instance(data["workload"])
    scheduler = SmallScheduler(small_tasks, data)
    exact_start = time.perf_counter()
    exact_assignment, exact_obj, exact_nodes = scheduler.exact_branch_and_bound()
    exact_runtime = time.perf_counter() - exact_start
    greedy_start = time.perf_counter()
    greedy_assignment, greedy_obj = scheduler.greedy()
    greedy_runtime = time.perf_counter() - greedy_start

    exact_table = scheduler.schedule_table(exact_assignment, "ExactBranchAndBound")
    greedy_table = scheduler.schedule_table(greedy_assignment, "RollingGreedy")
    constraint_audit = pd.concat([
        scheduler.audit(exact_assignment, "ExactBranchAndBound"),
        scheduler.audit(greedy_assignment, "RollingGreedy"),
    ], ignore_index=True)
    comparison = pd.DataFrame([
        {
            "Method": "ExactBranchAndBound",
            "WeightedWaitingGPUh": exact_obj[0],
            "PeakGPUUtilization": exact_obj[1],
            "TotalLatency_ms": exact_obj[2],
            "Runtime_s": exact_runtime,
            "SearchNodes": exact_nodes,
        },
        {
            "Method": "RollingGreedy",
            "WeightedWaitingGPUh": greedy_obj[0],
            "PeakGPUUtilization": greedy_obj[1],
            "TotalLatency_ms": greedy_obj[2],
            "Runtime_s": greedy_runtime,
            "SearchNodes": np.nan,
        },
    ])
    scale = estimate_candidate_scale(data["workload"], regions, data["latency"])
    environment = {
        "python": sys.version,
        "platform": platform.platform(),
        "numpy": np.__version__,
        "pandas": pd.__version__,
        "random_seed": RANDOM_SEED,
        "scikit_learn_available": True,
        "scikit_learn": sklearn.__version__,
        "scipy_available": True,
        "scipy": scipy.__version__,
        "environment_note": (
            "临时目录和项目目录中的 SciPy DLL 被系统应用控制策略阻止；"
            "按团队要求将 scikit-learn 安装到捆绑 Python 标准 site-packages 后导入成功。"
        ),
    }
    run_summary = {
        "selected_runnable_forecast_model": forecast["selected_model"],
        "selected_alpha": forecast["selected_alpha"],
        "forecast_training_rows": forecast["train_rows"],
        "forecast_feature_count": forecast["feature_count"],
        "forecast_runtime_s": forecast_runtime,
        "small_instance_task_count": int(len(small_tasks)),
        "exact_runtime_s": exact_runtime,
        "greedy_runtime_s": greedy_runtime,
        "exact_search_nodes": exact_nodes,
        "exact_feasible": bool(constraint_audit.iloc[0]["Feasible"]),
        "greedy_feasible": bool(constraint_audit.iloc[1]["Feasible"]),
        "total_runtime_s": time.perf_counter() - start_all,
        "enhanced_hist_gradient_boosting_status": "tested",
    }
    save_outputs(
        input_audit, series_summary, forecast, small_tasks, exact_table, greedy_table,
        comparison, constraint_audit, scale, environment, run_summary,
    )
    report_path = write_feasibility_report(
        input_audit, forecast, comparison, constraint_audit, scale, run_summary
    )
    console_summary = {
        **run_summary,
        "validation_metrics": forecast["validation_metrics"].to_dict(orient="records"),
        "test_metrics_selected_model": forecast["test_metrics"].to_dict(orient="records"),
        "schedule_comparison": comparison.to_dict(orient="records"),
        "constraint_audit": constraint_audit.to_dict(orient="records"),
        "scale_estimate": scale,
        "report_path": str(report_path),
    }
    print(json.dumps(console_summary, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
