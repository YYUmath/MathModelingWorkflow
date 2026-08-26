from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np
import pandas as pd
from lightgbm import LGBMRegressor
from xgboost import XGBRegressor

from run_q1_feasibility import (
    DEFAULT_DATA_DIR,
    PROJECT_ROOT,
    RANDOM_SEED,
    TASK_TYPES,
    aggregate_arrival_gpu,
    build_training_matrix,
    macro_type_wape,
    metric_row,
    read_inputs,
    recursive_sklearn_forecast,
    shrunk_seasonal_profile,
    validate_inputs,
)


TABLE_DIR = PROJECT_ROOT / "07_tables" / "q1_forecast_selection"
PROCESSED_DIR = PROJECT_ROOT / "05_data_processed" / "q1_forecast_selection"
AUDIT_DIR = PROJECT_ROOT / "09_audit"
VALIDATION_START, VALIDATION_END = 2352, 2375
TEST_START, TEST_END = 2376, 2399

XGB_CONFIG = {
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
}
LGB_CONFIG = {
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
}


def prediction_rows(
    actual: np.ndarray,
    pred: np.ndarray,
    series_keys: list[tuple[str, str]],
    start_hour: int,
) -> pd.DataFrame:
    rows = []
    for sid, (region, task_type) in enumerate(series_keys):
        for offset in range(pred.shape[1]):
            rows.append({
                "Hour": start_hour + offset,
                "Region": region,
                "TaskType": task_type,
                "ActualArrivalGPU": float(actual[sid, offset]),
                "PredictedArrivalGPU": float(pred[sid, offset]),
                "AbsoluteError": float(abs(actual[sid, offset] - pred[sid, offset])),
            })
    return pd.DataFrame(rows)


def main(data_dir: Path = DEFAULT_DATA_DIR) -> None:
    data = read_inputs(data_dir)
    input_audit = validate_inputs(data)
    regions = input_audit["regions"]
    y, series_keys, _ = aggregate_arrival_gpu(data["workload"], regions)
    actual_validation = y[:, VALIDATION_START:VALIDATION_END + 1]

    # This is the pre-screened candidate set declared in the training-only EDA report.
    x_train, target_train = build_training_matrix(y, VALIDATION_START - 1, series_keys, regions)
    candidates: dict[str, np.ndarray] = {
        "ShrunkWeeklyProfile168_s48": shrunk_seasonal_profile(
            y, VALIDATION_START, VALIDATION_END, period=168, shrinkage=48.0
        )
    }
    xgb = XGBRegressor(random_state=RANDOM_SEED, **XGB_CONFIG)
    xgb.fit(x_train, target_train)
    candidates["XGBoost_depth4_lr003"] = recursive_sklearn_forecast(
        xgb, y, VALIDATION_START, VALIDATION_END, series_keys, regions
    )
    lgb = LGBMRegressor(random_state=RANDOM_SEED, **LGB_CONFIG)
    lgb.fit(x_train, target_train)
    candidates["LightGBM_leaf15_lr003"] = recursive_sklearn_forecast(
        lgb, y, VALIDATION_START, VALIDATION_END, series_keys, regions
    )

    validation_rows = []
    for name, pred in candidates.items():
        row = metric_row(name, actual_validation, pred)
        row["MacroTypeWAPE"] = macro_type_wape(actual_validation, pred, series_keys)
        validation_rows.append(row)
    validation_metrics = pd.DataFrame(validation_rows).sort_values(
        ["MacroTypeWAPE", "WAPE"], ignore_index=True
    )
    selected = str(validation_metrics.iloc[0]["Model"])

    if selected == "ShrunkWeeklyProfile168_s48":
        test_pred = shrunk_seasonal_profile(y, TEST_START, TEST_END, period=168, shrinkage=48.0)
    elif selected == "XGBoost_depth4_lr003":
        x_retrain, target_retrain = build_training_matrix(y, TEST_START - 1, series_keys, regions)
        model = XGBRegressor(random_state=RANDOM_SEED, **XGB_CONFIG)
        model.fit(x_retrain, target_retrain)
        test_pred = recursive_sklearn_forecast(model, y, TEST_START, TEST_END, series_keys, regions)
    else:
        x_retrain, target_retrain = build_training_matrix(y, TEST_START - 1, series_keys, regions)
        model = LGBMRegressor(random_state=RANDOM_SEED, **LGB_CONFIG)
        model.fit(x_retrain, target_retrain)
        test_pred = recursive_sklearn_forecast(model, y, TEST_START, TEST_END, series_keys, regions)

    actual_test = y[:, TEST_START:TEST_END + 1]
    test_row = metric_row(selected, actual_test, test_pred)
    test_row["MacroTypeWAPE"] = macro_type_wape(actual_test, test_pred, series_keys)
    test_metrics = pd.DataFrame([test_row])

    TABLE_DIR.mkdir(parents=True, exist_ok=True)
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    AUDIT_DIR.mkdir(parents=True, exist_ok=True)
    validation_metrics.to_csv(TABLE_DIR / "q1_prescreened_validation_metrics.csv", index=False, encoding="utf-8-sig")
    test_metrics.to_csv(TABLE_DIR / "q1_prescreened_test_metrics.csv", index=False, encoding="utf-8-sig")
    prediction_rows(actual_test, test_pred, series_keys, TEST_START).to_csv(
        PROCESSED_DIR / "q1_prescreened_test_predictions.csv", index=False, encoding="utf-8-sig"
    )
    report = f"""# 问题一预测：预筛选候选验证报告

> 候选集依据`q1_forecast_statistical_prescreen.md`的训练期统计诊断事先确定。

## 1. 验证规则

- 训练：0--2351小时；验证：2352--2375小时。
- 主选型指标：三类任务跨区域总到达GPU需求的WAPE。
- 区域×类型细粒度WAPE仅报告为不确定性指标，不参与主模型排序。

## 2. 验证结果

| 模型 | 任务类型总量WAPE | 区域×类型细粒度WAPE | MAE | RMSE | Bias |
|---|---:|---:|---:|---:|---:|
"""
    for row in validation_metrics.itertuples(index=False):
        report += (
            f"| {row.Model} | {float(row.MacroTypeWAPE):.6f} | {float(row.WAPE):.6f} | "
            f"{float(row.MAE):.3f} | {float(row.RMSE):.3f} | {float(row.Bias):.6f} |\n"
        )
    report += f"""

入选模型为 **{selected}**。它随后用0--2375小时重训，并只对2376--2399小时生成一次最终测试结果。

## 3. 最终测试

| 模型 | 任务类型总量WAPE | 区域×类型细粒度WAPE | MAE | RMSE | Bias |
|---|---:|---:|---:|---:|---:|
| {selected} | {float(test_row['MacroTypeWAPE']):.6f} | {float(test_row['WAPE']):.6f} | {float(test_row['MAE']):.3f} | {float(test_row['RMSE']):.3f} | {float(test_row['Bias']):.6f} |

总量指标用于问题一需求预测的主结论；空间细粒度指标仅说明区域分配的不确定性。问题一基础调度仍读取实际到达任务，因此不会将预测误差传递进调度可行性结论。
"""
    (AUDIT_DIR / "q1_prescreened_forecast_validation.md").write_text(report, encoding="utf-8")
    print(json.dumps({
        "selected_model": selected,
        "validation": validation_metrics.to_dict(orient="records"),
        "test": test_metrics.to_dict(orient="records"),
        "report_path": str(AUDIT_DIR / "q1_prescreened_forecast_validation.md"),
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="华数杯2026 C题问题一预筛选模型验证")
    parser.add_argument("--data-dir", type=Path, default=DEFAULT_DATA_DIR)
    args = parser.parse_args()
    main(args.data_dir)
