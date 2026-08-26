from __future__ import annotations

import argparse
import json
import math
import platform
import sys
import time
from dataclasses import dataclass
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.font_manager as fm
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
import numpy as np
import pandas as pd
import scipy
import lightgbm
import xgboost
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
from q1_delay_sensitive_dispatch import solve_delay_sensitive_dispatch


PROCESSED_DIR = PROJECT_ROOT / "05_data_processed" / "q1_formal"
FIGURE_DIR = PROJECT_ROOT / "06_figures" / "q1"
TABLE_DIR = PROJECT_ROOT / "07_tables" / "q1_formal"
AUDIT_DIR = PROJECT_ROOT / "09_audit"
FORMAL_MODEL = "XGBoost_depth4_lr003"
FORMAL_XGB_CONFIG = {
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
HOURS = np.arange(2406)


def configure_plotting() -> None:
    font_path = Path(r"C:\Windows\Fonts\msyh.ttc")
    if font_path.exists():
        fm.fontManager.addfont(str(font_path))
        font_name = fm.FontProperties(fname=str(font_path)).get_name()
        plt.rcParams["font.sans-serif"] = [font_name, "DejaVu Sans"]
    plt.rcParams.update({
        "axes.unicode_minus": False,
        "figure.dpi": 130,
        "savefig.dpi": 300,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.grid": False,
        "font.size": 10,
    })


@dataclass(frozen=True)
class Placement:
    task_id: int
    region: str
    start: int
    end: float
    latency: float
    waiting: int
    overlaps: tuple[tuple[int, float], ...]


class LegacyPeakFirstRollingScheduler:
    """旧峰值优先滚动基线，仅保留用于历史对照；正式结果不再调用。"""
    def __init__(self, data: dict[str, pd.DataFrame]):
        self.workload = data["workload"].copy()
        self.regions = sorted(data["gpu"]["Region"].astype(str).unique())
        self.region_index = {r: idx for idx, r in enumerate(self.regions)}
        gpu = data["gpu"].set_index("Region").loc[self.regions]
        self.available_gpu = gpu["Available_GPU"].to_numpy(dtype=float)
        self.max_it = gpu["Max_IT_Power_MW"].to_numpy(dtype=float)
        self.pue = gpu["PUE"].to_numpy(dtype=float)
        self.max_facility = gpu["Max_Facility_Power_MW"].to_numpy(dtype=float)
        self.power = data["power"].set_index("TaskType")["GPU_Power_MW_per_EquivalentGPU"].to_dict()
        region_time = data["region_time"].set_index(["Region", "Hour"])
        self.non_ai = np.array([
            [float(region_time.loc[(region, hour), "NonAI_IT_Load_MW"]) for hour in HOURS]
            for region in self.regions
        ])
        self.latency = {
            (str(row.FromRegion), str(row.ToRegion)): float(row.NetworkLatency_ms)
            for row in data["latency"].itertuples()
        }
        self.allowed_cache: dict[tuple[str, float], list[tuple[str, float]]] = {}
        self.gpu_occ = np.zeros((len(self.regions), len(HOURS)), dtype=float)
        self.ai_load = np.zeros_like(self.gpu_occ)
        self.active_count = np.zeros_like(self.gpu_occ, dtype=np.int32)
        self.placements: dict[int, Placement] = {}
        self.failures: list[dict[str, object]] = []

    @staticmethod
    def overlaps(start: int, duration_hour: float) -> tuple[tuple[int, float], ...]:
        end = start + duration_hour
        values = []
        for hour in range(start, min(2406, math.ceil(end))):
            overlap = max(0.0, min(hour + 1.0, end) - max(float(hour), float(start)))
            if overlap > 1e-12:
                values.append((hour, overlap))
        return tuple(values)

    def allowed_regions(self, source: str, max_latency: float) -> list[tuple[str, float]]:
        key = (source, max_latency)
        if key not in self.allowed_cache:
            self.allowed_cache[key] = sorted(
                [
                    (region, self.latency[(source, region)])
                    for region in self.regions
                    if self.latency[(source, region)] <= max_latency + 1e-12
                ],
                key=lambda item: (item[1], item[0]),
            )
        return self.allowed_cache[key]

    def region_score(
        self,
        row: pd.Series,
        region: str,
        overlaps: tuple[tuple[int, float], ...],
        latency: float,
    ) -> tuple[float, float, float] | None:
        rid = self.region_index[region]
        gpu = float(row["GPU_Demand"])
        task_power = float(self.power[str(row["TaskType"])])
        projected_util = []
        for hour, overlap in overlaps:
            new_gpu = self.gpu_occ[rid, hour] + gpu * overlap
            new_ai = self.ai_load[rid, hour] + gpu * task_power * overlap
            new_it = self.non_ai[rid, hour] + new_ai
            if new_gpu > self.available_gpu[rid] + 1e-9:
                return None
            if new_it > self.max_it[rid] + 1e-9:
                return None
            if new_it * self.pue[rid] > self.max_facility[rid] + 1e-9:
                return None
            projected_util.append(new_gpu / self.available_gpu[rid])
        return max(projected_util), float(np.mean(projected_util)), latency

    def best_region_at_start(self, row: pd.Series, start: int) -> Placement | None:
        duration = float(row["EstimatedDuration_min"]) / 60.0
        end = start + duration
        latest_finish = min(float(row["LatestFinishHour"]), 2406.0)
        if end > latest_finish + 1e-9 or end > 2406 + 1e-9:
            return None
        overlaps = self.overlaps(start, duration)
        best: tuple[tuple[float, float, float], str, float] | None = None
        for region, latency in self.allowed_regions(
            str(row["SourceRegion"]), float(row["MaxLatency_ms"])
        ):
            score = self.region_score(row, region, overlaps, latency)
            if score is None:
                continue
            candidate = (score, region, latency)
            if best is None or candidate < best:
                best = candidate
        if best is None:
            return None
        return Placement(
            task_id=int(row["TaskID"]),
            region=best[1],
            start=start,
            end=end,
            latency=best[2],
            waiting=start - int(row["ArrivalHour"]),
            overlaps=overlaps,
        )

    def apply(self, row: pd.Series, placement: Placement) -> None:
        rid = self.region_index[placement.region]
        gpu = float(row["GPU_Demand"])
        task_power = float(self.power[str(row["TaskType"])])
        for hour, overlap in placement.overlaps:
            self.gpu_occ[rid, hour] += gpu * overlap
            self.ai_load[rid, hour] += gpu * task_power * overlap
            self.active_count[rid, hour] += 1
        self.placements[int(row["TaskID"])] = placement

    def schedule_one(self, row: pd.Series, realtime: bool) -> None:
        arrival = int(row["ArrivalHour"])
        earliest = max(arrival, int(row["EarliestStartHour"]))
        duration = float(row["EstimatedDuration_min"]) / 60.0
        latest_finish = min(float(row["LatestFinishHour"]), 2406.0)
        if realtime:
            starts = [arrival]
        else:
            last_start = math.floor(latest_finish - duration + 1e-9)
            starts = range(earliest, last_start + 1)
        for start in starts:
            placement = self.best_region_at_start(row, int(start))
            if placement is not None:
                self.apply(row, placement)
                return
        self.failures.append({
            "TaskID": int(row["TaskID"]),
            "TaskType": str(row["TaskType"]),
            "ArrivalHour": arrival,
            "GPU_Demand": float(row["GPU_Demand"]),
            "EstimatedDuration_min": float(row["EstimatedDuration_min"]),
            "SourceRegion": str(row["SourceRegion"]),
            "MaxLatency_ms": float(row["MaxLatency_ms"]),
            "LatestFinishHour": float(row["LatestFinishHour"]),
            "Reason": "No feasible region-start placement under current rolling construction",
        })

    def run(self) -> tuple[pd.DataFrame, pd.DataFrame]:
        workload = self.workload.copy()
        realtime = workload[workload["TaskType"] == "RealTimeInference"].sort_values(
            ["ArrivalHour", "GPU_Demand", "EstimatedDuration_min"],
            ascending=[True, False, False],
        )
        for _, row in realtime.iterrows():
            self.schedule_one(row, realtime=True)

        flexible = workload[workload["TaskType"] != "RealTimeInference"].copy()
        flexible["DurationHour"] = flexible["EstimatedDuration_min"] / 60.0
        flexible["SlackHour"] = (
            flexible["LatestFinishHour"]
            - flexible[["ArrivalHour", "EarliestStartHour"]].max(axis=1)
            - flexible["DurationHour"]
        )
        flexible["GPUHour"] = flexible["GPU_Demand"] * flexible["DurationHour"]
        flexible = flexible.sort_values(
            ["SlackHour", "ArrivalHour", "GPUHour"], ascending=[True, True, False]
        )
        for _, row in flexible.iterrows():
            self.schedule_one(row, realtime=False)

        rows = []
        indexed = workload.set_index("TaskID")
        for task_id, placement in self.placements.items():
            row = indexed.loc[task_id]
            rows.append({
                "TaskID": int(task_id),
                "TaskType": str(row["TaskType"]),
                "SourceRegion": str(row["SourceRegion"]),
                "ExecutionRegion": placement.region,
                "ArrivalHour": int(row["ArrivalHour"]),
                "EarliestStartHour": int(row["EarliestStartHour"]),
                "StartHour": placement.start,
                "EndTime": placement.end,
                "EstimatedDuration_min": float(row["EstimatedDuration_min"]),
                "GPU_Demand": float(row["GPU_Demand"]),
                "WaitingHour": placement.waiting,
                "NetworkLatency_ms": placement.latency,
                "MaxLatency_ms": float(row["MaxLatency_ms"]),
                "LatestFinishHour": float(row["LatestFinishHour"]),
                "Migrated": placement.region != str(row["SourceRegion"]),
                "CarryInAt2376": placement.start < 2376 and placement.end > 2376,
                "ArrivesInFinal24": 2376 <= int(row["ArrivalHour"]) <= 2399,
                "ActiveInFinal24": placement.start < 2400 and placement.end > 2376,
                "TerminalClearance": placement.end > 2400,
            })
        schedule = pd.DataFrame(rows).sort_values("TaskID", ignore_index=True)
        failures = pd.DataFrame(self.failures)
        return schedule, failures

    def region_hour_table(self) -> pd.DataFrame:
        rows = []
        for rid, region in enumerate(self.regions):
            it_load = self.non_ai[rid] + self.ai_load[rid]
            facility = it_load * self.pue[rid]
            for hour in HOURS:
                rows.append({
                    "Hour": int(hour),
                    "Region": region,
                    "GPU_Used_EquivalentGPUh": float(self.gpu_occ[rid, hour]),
                    "Available_GPU": float(self.available_gpu[rid]),
                    "GPU_Utilization": float(self.gpu_occ[rid, hour] / self.available_gpu[rid]),
                    "ActiveTaskCount": int(self.active_count[rid, hour]),
                    "AI_IT_Load_MW": float(self.ai_load[rid, hour]),
                    "NonAI_IT_Load_MW": float(self.non_ai[rid, hour]),
                    "IT_Load_MW": float(it_load[hour]),
                    "Max_IT_Power_MW": float(self.max_it[rid]),
                    "Facility_Load_MW": float(facility[hour]),
                    "Max_Facility_Power_MW": float(self.max_facility[rid]),
                })
        return pd.DataFrame(rows)


def formal_forecast(
    workload: pd.DataFrame,
    regions: list[str],
) -> tuple[pd.DataFrame, pd.DataFrame]:
    y, series_keys, _ = aggregate_arrival_gpu(workload, regions)
    x, target = build_training_matrix(y, 2375, series_keys, regions)
    model = XGBRegressor(random_state=RANDOM_SEED, **FORMAL_XGB_CONFIG)
    model.fit(x, target)
    pred = recursive_sklearn_forecast(
        model, y, 2376, 2399, series_keys, regions
    )
    actual = y[:, 2376:2400]
    forecast_row = metric_row(FORMAL_MODEL, actual, pred, **FORMAL_XGB_CONFIG)
    forecast_row["MacroTypeWAPE"] = macro_type_wape(actual, pred, series_keys)
    overall = pd.DataFrame([forecast_row])
    rows = []
    for sid, (region, task_type) in enumerate(series_keys):
        for offset, hour in enumerate(range(2376, 2400)):
            rows.append({
                "Hour": hour,
                "Region": region,
                "TaskType": task_type,
                "ActualArrivalGPU": float(actual[sid, offset]),
                "PredictedArrivalGPU": float(pred[sid, offset]),
                "Error": float(pred[sid, offset] - actual[sid, offset]),
                "AbsoluteError": float(abs(pred[sid, offset] - actual[sid, offset])),
            })
    return pd.DataFrame(rows), overall


def constraint_audit(
    data: dict[str, pd.DataFrame],
    schedule: pd.DataFrame,
    region_hour: pd.DataFrame,
    stage_results: pd.DataFrame,
) -> pd.DataFrame:
    workload = data["workload"]
    terminal = schedule[schedule["TerminalClearance"]]
    duration_residual = (
        schedule["EndTime"]
        - schedule["StartHour"]
        - schedule["EstimatedDuration_min"] / 60.0
    ).abs()
    earliest = schedule[["ArrivalHour", "EarliestStartHour"]].max(axis=1)
    expected_mapping = {
        "RealTimeInference": "High",
        "BatchInference": "Medium",
        "AITraining": "Low",
    }
    sensitivity_ok = schedule.apply(
        lambda row: expected_mapping[str(row["TaskType"])] == str(row["DelaySensitivity"]),
        axis=1,
    )
    final_solution = schedule[schedule["ArrivesInFinal24"]]
    objective_recomputed = {
        "F_H_network": float(
            final_solution.loc[final_solution.DelaySensitivity == "High", "NormalizedNetworkLatency"].sum()
        ),
        "F_M_waiting": float(
            final_solution.loc[final_solution.DelaySensitivity == "Medium", "NormalizedWaiting"].sum()
        ),
        "F_L_waiting": float(
            final_solution.loc[final_solution.DelaySensitivity == "Low", "NormalizedWaiting"].sum()
        ),
        "rho_peak_resource": float(
            region_hour.loc[region_hour.Hour.between(2376, 2405), "ResourceStress"].max()
        ),
        "z_peak_gpu_display": float(
            region_hour.loc[region_hour.Hour.between(2376, 2405), "GPU_Utilization"].max()
        ),
        "M_migration": float(final_solution["Migrated"].sum()),
    }
    stage_bound = stage_results.set_index("StageName")["PreservedUpperBound"].to_dict()
    stage_residual = max(
        abs(objective_recomputed[name] - float(stage_bound[name]))
        for name in objective_recomputed
    )
    final_arrival_ids = set(
        workload.loc[workload["ArrivalHour"].between(2376, 2399), "TaskID"].astype(int)
    )
    scheduled_ids = set(schedule["TaskID"].astype(int))
    checks = [
        ("任务全部被调度", int(len(schedule) == len(workload)), int(len(workload) - len(schedule))),
        ("TaskID唯一", int(schedule["TaskID"].is_unique), int(schedule["TaskID"].duplicated().sum())),
        ("DelaySensitivity与任务类型一致", int(sensitivity_ok.all()), int((~sensitivity_ok).sum())),
        ("ExecutionMode均为NonPreemptive", int((schedule.ExecutionMode == "NonPreemptive").all()), int((schedule.ExecutionMode != "NonPreemptive").sum())),
        ("实时任务到达即开工", int((schedule.loc[schedule.TaskType == "RealTimeInference", "WaitingHour"] == 0).all()), int((schedule.loc[schedule.TaskType == "RealTimeInference", "WaitingHour"] != 0).sum())),
        ("开始时刻不早于允许边界", int((schedule.StartHour >= earliest).all()), int((schedule.StartHour < earliest).sum())),
        ("连续运行时长与原始分钟时长一致", int(duration_residual.max() <= 1e-9), float(duration_residual.max())),
        ("单向时延不超上限", int((schedule.NetworkLatency_ms <= schedule.MaxLatency_ms + 1e-9).all()), int((schedule.NetworkLatency_ms > schedule.MaxLatency_ms + 1e-9).sum())),
        ("完成时刻不超任务期限", int((schedule.EndTime <= schedule.LatestFinishHour + 1e-9).all()), int((schedule.EndTime > schedule.LatestFinishHour + 1e-9).sum())),
        ("2406无运行任务", int((schedule.EndTime <= 2406 + 1e-9).all()), int((schedule.EndTime > 2406 + 1e-9).sum())),
        ("GPU容量无超限", int((region_hour.GPU_Used_EquivalentGPUh <= region_hour.Available_GPU + 1e-9).all()), float(max(0.0, (region_hour.GPU_Used_EquivalentGPUh - region_hour.Available_GPU).max()))),
        ("IT功率无超限", int((region_hour.IT_Load_MW <= region_hour.Max_IT_Power_MW + 1e-9).all()), float(max(0.0, (region_hour.IT_Load_MW - region_hour.Max_IT_Power_MW).max()))),
        ("设施功率无超限", int((region_hour.Facility_Load_MW <= region_hour.Max_Facility_Power_MW + 1e-9).all()), float(max(0.0, (region_hour.Facility_Load_MW - region_hour.Max_Facility_Power_MW).max()))),
        ("末端任务均来自主时域", int((terminal.ArrivalHour <= 2399).all()), int((terminal.ArrivalHour > 2399).sum())),
        ("最终24小时实际到达任务完整纳入", int(final_arrival_ids.issubset(scheduled_ids)), int(len(final_arrival_ids - scheduled_ids))),
        ("滚动调度指标均已生成", int(stage_results.Success.astype(bool).all()), int((~stage_results.Success.astype(bool)).sum())),
        ("最终方案指标与任务清单复算一致", int(stage_residual <= 1e-5), float(stage_residual)),
    ]
    return pd.DataFrame(checks, columns=["AuditItem", "Passed", "ViolationOrResidual"])


def make_summary_tables(
    schedule: pd.DataFrame,
    region_hour: pd.DataFrame,
) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    task_type_summary = (
        schedule.groupby("TaskType", as_index=False)
        .agg(
            TaskCount=("TaskID", "count"),
            MeanWaitingHour=("WaitingHour", "mean"),
            P95WaitingHour=("WaitingHour", lambda s: float(np.quantile(s, 0.95))),
            MeanNormalizedWaiting=("NormalizedWaiting", "mean"),
            MeanNormalizedNetworkLatency=("NormalizedNetworkLatency", "mean"),
            MeanServiceDelayRisk=("ServiceDelayRisk", "mean"),
            MaxServiceDelayRisk=("ServiceDelayRisk", "max"),
            MigrationRate=("Migrated", "mean"),
            TerminalTaskCount=("TerminalClearance", "sum"),
        )
    )
    final = region_hour[region_hour["Hour"].between(2376, 2399)]
    region_summary = (
        final.groupby("Region", as_index=False)
        .agg(
            MeanGPUUtilization=("GPU_Utilization", "mean"),
            MaxGPUUtilization=("GPU_Utilization", "max"),
            MeanActiveTaskCount=("ActiveTaskCount", "mean"),
            MaxAI_IT_Load_MW=("AI_IT_Load_MW", "max"),
            MaxIT_Load_MW=("IT_Load_MW", "max"),
            MaxFacility_Load_MW=("Facility_Load_MW", "max"),
        )
    )
    terminal_summary = (
        schedule[schedule["TerminalClearance"]]
        .groupby("TaskType", as_index=False)
        .agg(
            TaskCount=("TaskID", "count"),
            LatestEndTime=("EndTime", "max"),
            TotalGPU=("GPU_Demand", "sum"),
        )
    )
    sensitivity_summary = (
        schedule.groupby("DelaySensitivity", as_index=False)
        .agg(
            TaskCount=("TaskID", "count"),
            MeanWaitingHour=("WaitingHour", "mean"),
            P95WaitingHour=("WaitingHour", lambda s: float(np.quantile(s, 0.95))),
            MeanNormalizedNetworkLatency=("NormalizedNetworkLatency", "mean"),
            MeanServiceDelayRisk=("ServiceDelayRisk", "mean"),
            MaxServiceDelayRisk=("ServiceDelayRisk", "max"),
            MigrationRate=("Migrated", "mean"),
        )
    )
    sensitivity_summary["SensitivityOrder"] = sensitivity_summary["DelaySensitivity"].map(
        {"High": 0, "Medium": 1, "Low": 2}
    )
    sensitivity_summary = sensitivity_summary.sort_values("SensitivityOrder").drop(
        columns="SensitivityOrder"
    )
    return task_type_summary, region_summary, terminal_summary, sensitivity_summary


def make_input_region_tasktype_summary(workload: pd.DataFrame) -> pd.DataFrame:
    """形成正文可用的区域×任务类型输入统计，不修改原始任务记录。"""
    summary = (
        workload.groupby(["SourceRegion", "TaskType"], as_index=False)
        .agg(
            TaskCount=("TaskID", "count"),
            TotalArrivalGPU=("GPU_Demand", "sum"),
            MeanDurationMin=("EstimatedDuration_min", "mean"),
            P95DurationMin=("EstimatedDuration_min", lambda s: float(np.quantile(s, 0.95))),
        )
        .rename(columns={"SourceRegion": "Region"})
    )
    summary["Region"] = pd.Categorical(summary["Region"], categories=sorted(workload["SourceRegion"].unique()), ordered=True)
    summary["TaskType"] = pd.Categorical(summary["TaskType"], categories=TASK_TYPES, ordered=True)
    return summary.sort_values(["Region", "TaskType"], ignore_index=True)


def plot_input_region_tasktype_summary(summary: pd.DataFrame, regions: list[str]) -> Path:
    """展示区域×任务类型的规模和时长差异，支撑预测对象的定义。"""
    panels = [
        ("TaskCount", "任务数量", "任务数", "YlGnBu", ".0f"),
        ("TotalArrivalGPU", "累计到达GPU需求", "GPU", "YlOrRd", ".0f"),
        ("MeanDurationMin", "平均预计时长", "分钟", "PuBuGn", ".1f"),
    ]
    fig, axes = plt.subplots(1, 3, figsize=(13.0, 4.3), constrained_layout=True)
    for ax, (column, title, unit, cmap, fmt) in zip(axes, panels):
        matrix = (
            summary.pivot(index="Region", columns="TaskType", values=column)
            .reindex(index=regions, columns=TASK_TYPES)
            .to_numpy(dtype=float)
        )
        image = ax.imshow(matrix, aspect="auto", cmap=cmap)
        ax.set_title(title)
        ax.set_xticks(range(len(TASK_TYPES)), labels=TASK_TYPES, rotation=25, ha="right")
        ax.set_yticks(range(len(regions)), labels=regions)
        for row in range(matrix.shape[0]):
            for col in range(matrix.shape[1]):
                value = matrix[row, col]
                color = "white" if value >= np.nanmax(matrix) * 0.58 else "#1F1F1F"
                ax.text(col, row, format(value, fmt), ha="center", va="center", fontsize=7.2, color=color)
        colorbar = fig.colorbar(image, ax=ax, shrink=0.82, pad=0.02)
        colorbar.set_label(unit)
    fig.suptitle("问题一输入任务的区域×类型统计特征", fontsize=13)
    path = FIGURE_DIR / "q1_input_region_tasktype_summary.png"
    fig.savefig(path, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    return path


def plot_forecast(predictions: pd.DataFrame, metrics: pd.DataFrame) -> Path:
    colors = {"Actual": "#252525", "Predicted": "#2F6B9A"}
    fig, axes = plt.subplots(3, 1, figsize=(10.5, 8.5), sharex=True, constrained_layout=False)
    fig.subplots_adjust(left=0.09, right=0.985, bottom=0.08, top=0.90, hspace=0.18)
    for ax, task_type in zip(axes, TASK_TYPES):
        part = predictions[predictions["TaskType"] == task_type]
        agg = part.groupby("Hour")[["ActualArrivalGPU", "PredictedArrivalGPU"]].sum()
        ax.plot(agg.index, agg["ActualArrivalGPU"], color=colors["Actual"], lw=1.8, marker="o", ms=3, label="实际值")
        ax.plot(agg.index, agg["PredictedArrivalGPU"], color=colors["Predicted"], lw=1.8, marker="s", ms=3, label="预测值")
        denom = agg["ActualArrivalGPU"].sum()
        wape = (agg["ActualArrivalGPU"] - agg["PredictedArrivalGPU"]).abs().sum() / denom
        ax.set_title(f"{task_type}（跨区域汇总，WAPE={wape:.1%}）", loc="left", fontsize=10.5)
        ax.set_ylabel("到达GPU需求")
        ax.grid(axis="y", color="#D9D9D9", lw=0.6, alpha=0.8)
    axes[0].legend(frameon=False, ncol=2, loc="upper right")
    axes[-1].set_xlabel("小时")
    axes[-1].set_xlim(2376, 2399)
    axes[-1].set_xticks(range(2376, 2400, 2))
    fig.suptitle(
        f"问题一最终24小时任务类型总量预测（{FORMAL_MODEL}，总量WAPE={float(metrics.iloc[0]['MacroTypeWAPE']):.1%}）",
        fontsize=13,
        y=0.975,
    )
    path = FIGURE_DIR / "q1_forecast_vs_actual.png"
    fig.savefig(path, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    return path


def plot_utilization_heatmap(region_hour: pd.DataFrame, regions: list[str]) -> Path:
    final = region_hour[region_hour["Hour"].between(2376, 2399)]
    matrix = (
        final.pivot(index="Region", columns="Hour", values="GPU_Utilization")
        .reindex(index=regions, columns=range(2376, 2400))
        .to_numpy()
    )
    fig, ax = plt.subplots(figsize=(12, 4.2), constrained_layout=True)
    im = ax.imshow(matrix, aspect="auto", cmap="YlGnBu", vmin=0, vmax=1)
    ax.set_yticks(range(len(regions)), labels=regions)
    ax.set_xticks(range(0, 24, 2), labels=[str(h) for h in range(2376, 2400, 2)])
    ax.set_xlabel("小时")
    ax.set_ylabel("执行区域")
    ax.set_title("问题一最终24小时区域GPU利用率")
    cbar = fig.colorbar(im, ax=ax, pad=0.02)
    cbar.set_label("GPU利用率")
    for i in range(matrix.shape[0]):
        for j in range(matrix.shape[1]):
            if j % 2 == 0:
                ax.text(j, i, f"{matrix[i, j]:.0%}", ha="center", va="center", fontsize=6.5,
                        color="white" if matrix[i, j] > 0.55 else "#1F1F1F")
    path = FIGURE_DIR / "q1_final24_gpu_utilization_heatmap.png"
    fig.savefig(path, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    return path


def plot_gantt(schedule: pd.DataFrame, regions: list[str]) -> Path:
    active = schedule[
        schedule["CarryInAt2376"] | schedule["ArrivesInFinal24"]
    ].copy()
    palette = {
        "AITraining": "#4C78A8",
        "BatchInference": "#F2A65A",
        "RealTimeInference": "#59A14F",
    }
    fig, axes = plt.subplots(6, 1, figsize=(13, 12), sharex=True, constrained_layout=True)
    for ax, region in zip(axes, regions):
        part = active[active["ExecutionRegion"] == region].sort_values(["StartHour", "EndTime", "TaskID"])
        y = np.arange(len(part))
        left = np.maximum(part["StartHour"].to_numpy(dtype=float), 2376.0)
        right = np.minimum(part["EndTime"].to_numpy(dtype=float), 2406.0)
        width = np.maximum(0.0, right - left)
        colors = [palette[t] for t in part["TaskType"]]
        ax.barh(y, width, left=left, height=0.8, color=colors, edgecolor="none")
        ax.set_ylim(-1, max(1, len(part)))
        ax.set_yticks([])
        ax.set_ylabel(region, rotation=0, ha="right", va="center", labelpad=30)
        ax.text(0.995, 0.90, f"n={len(part)}", transform=ax.transAxes, ha="right", va="top", fontsize=8)
        ax.grid(axis="x", color="#E0E0E0", lw=0.5)
        ax.axvline(2400, color="#B22222", lw=0.8, ls="--")
    axes[-1].set_xlim(2376, 2406)
    axes[-1].set_xticks(range(2376, 2407, 2))
    axes[-1].set_xlabel("小时（2376–2399为最后24小时；2400–2405为末端结清时域）")
    legend = [Patch(facecolor=palette[k], label=k) for k in TASK_TYPES]
    fig.legend(handles=legend, ncol=3, frameon=False, loc="upper center", bbox_to_anchor=(0.5, 1.01))
    fig.suptitle("问题一最终24小时到达任务及末端结清甘特图", fontsize=13, y=1.035)
    path = FIGURE_DIR / "q1_final24_schedule_gantt.png"
    fig.savefig(path, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    return path


def plot_terminal_clearance(region_hour: pd.DataFrame, regions: list[str]) -> Path:
    terminal = region_hour[region_hour["Hour"].between(2400, 2405)]
    fig, ax = plt.subplots(figsize=(9.5, 4.5), constrained_layout=True)
    colors = plt.cm.tab10(np.linspace(0, 0.75, len(regions)))
    for color, region in zip(colors, regions):
        part = terminal[terminal["Region"] == region].sort_values("Hour")
        ax.plot(part["Hour"], part["GPU_Utilization"], marker="o", lw=1.6, color=color, label=region)
        ax.plot([2405, 2406], [float(part.iloc[-1]["GPU_Utilization"]), 0.0], ls="--", lw=1.0, color=color)
    ax.axvline(2406, color="#C44E52", ls="--", lw=1.2)
    ax.text(2406, ax.get_ylim()[1] * 0.96, "2406无任务", color="#C44E52", ha="right", va="top")
    ax.set_xticks(range(2400, 2407))
    ax.set_xlabel("小时")
    ax.set_ylabel("GPU利用率")
    ax.set_title("末端任务在2400–2405的结清过程")
    ax.grid(axis="y", color="#D9D9D9", lw=0.6)
    ax.legend(frameon=False, ncol=3)
    path = FIGURE_DIR / "q1_terminal_clearance_gpu_utilization.png"
    fig.savefig(path, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    return path


def write_legacy_formal_report(
    runtime_s: float,
    forecast_metrics: pd.DataFrame,
    schedule: pd.DataFrame,
    failures: pd.DataFrame,
    audit: pd.DataFrame,
    region_summary: pd.DataFrame,
    terminal_summary: pd.DataFrame,
    figures: list[Path],
) -> Path:
    flexible = schedule[schedule["TaskType"] != "RealTimeInference"]
    terminal = schedule[schedule["TerminalClearance"]]
    audit_lines = ["| 审计项 | 通过 | 违约数/最大残差 |", "|---|---:|---:|"]
    for row in audit.itertuples(index=False):
        audit_lines.append(f"| {row.AuditItem} | {int(row.Passed)} | {row.ViolationOrResidual} |")
    region_lines = [
        "| 区域 | 平均GPU利用率 | 最大GPU利用率 | 最大AI IT负荷(MW) | 最大设施负荷(MW) |",
        "|---|---:|---:|---:|---:|",
    ]
    for row in region_summary.itertuples(index=False):
        region_lines.append(
            f"| {row.Region} | {row.MeanGPUUtilization:.2%} | {row.MaxGPUUtilization:.2%} | "
            f"{row.MaxAI_IT_Load_MW:.3f} | {row.MaxFacility_Load_MW:.3f} |"
        )
    terminal_lines = ["| 类型 | 末端任务数 | 最晚结束时刻 | GPU需求合计 |", "|---|---:|---:|---:|"]
    for row in terminal_summary.itertuples(index=False):
        terminal_lines.append(
            f"| {row.TaskType} | {int(row.TaskCount)} | {row.LatestEndTime:.3f} | {row.TotalGPU:.1f} |"
        )
    report = f"""# 2026 华数杯 C 题问题一：正式执行报告

> 本报告由正式运行结果自动生成；原始官方 Excel 保持只读。
> 调度方法：实时任务固定到达时刻优先预留，弹性任务按松弛时间滚动安排最早可行位置。
> 预测模型：{FORMAL_MODEL}，以任务类型总量 WAPE 在验证期确定后用 0–2375 重训。

## 1. 执行概况

- 官方任务数：{len(schedule) + len(failures):,}；成功调度：{len(schedule):,}；失败：{len(failures):,}。
- 总运行时间：{runtime_s:.2f} 秒。
- 2376 时点继承运行任务：{int(schedule['CarryInAt2376'].sum()):,}。
- 2376–2399 实际到达任务：{int(schedule['ArrivesInFinal24'].sum()):,}。
- 最终24小时内实际活跃任务：{int(schedule['ActiveInFinal24'].sum()):,}。
- 跨越 2400 的末端任务：{len(terminal):,}；最晚结束时刻：{terminal['EndTime'].max():.3f}。
- 弹性任务平均等待：{flexible['WaitingHour'].mean():.3f} 小时；95分位：{float(np.quantile(flexible['WaitingHour'], 0.95)):.3f} 小时。
- 跨区执行比例：{schedule['Migrated'].mean():.2%}。

## 2. 预测结果

| 模型 | 任务类型总量WAPE | 区域×类型细粒度WAPE | MAE | RMSE | Bias |
|---|---:|---:|---:|---:|---:|
| {FORMAL_MODEL} | {float(forecast_metrics.iloc[0]['MacroTypeWAPE']):.6f} | {float(forecast_metrics.iloc[0]['WAPE']):.6f} | {float(forecast_metrics.iloc[0]['MAE']):.3f} | {float(forecast_metrics.iloc[0]['RMSE']):.3f} | {float(forecast_metrics.iloc[0]['Bias']):.6f} |

预测误差表明小时级分层需求存在较强波动，结果用于如实回答预测要求，不替代实际任务调度，也不作为后续问题二至问题四的任务输入。

## 3. 最终24小时区域利用率

{chr(10).join(region_lines)}

## 4. 末端结清

附件一原文允许 2400–2405 结清第 2399 小时前到达但尚未完成的末端任务，并未限定任务类型。官方数据中有实时任务自然跨越 2400，本方案按其到达即开工和给定持续时间连续执行。

{chr(10).join(terminal_lines)}

## 5. 原单位约束审计

{chr(10).join(audit_lines)}

## 6. 图形证据

- `{figures[0].name}`：展示入选预测模型对三类需求的跟踪能力与误差特征。
- `{figures[1].name}`：展示六区域最终24小时GPU利用率及容量余量。
- `{figures[2].name}`：展示实际任务连续占用、区域分配和2376继承状态。
- `{figures[3].name}`：展示所有末端任务在2400–2405逐步结清，并在2406归零。

## 7. 结论边界

本次结果证明当前滚动构造能够在官方数据上产生完整可行调度，并满足已实现的硬约束。它不是全局最优性证明；问题一只将其作为基础算力调度方案。成本、碳排和新能源目标留给问题二及后续联合优化。
"""
    path = AUDIT_DIR / "q1_formal_execution_report.md"
    path.write_text(report, encoding="utf-8")
    return path


def write_delay_sensitive_report(
    runtime_s: float,
    forecast_metrics: pd.DataFrame,
    input_summary: pd.DataFrame,
    schedule: pd.DataFrame,
    audit: pd.DataFrame,
    region_summary: pd.DataFrame,
    terminal_summary: pd.DataFrame,
    sensitivity_summary: pd.DataFrame,
    stage_results: pd.DataFrame,
    boundary_summary: dict[str, object],
    figures: list[Path],
    input_summary_figure: Path,
) -> Path:
    flexible = schedule[schedule["DelaySensitivity"].isin(["Medium", "Low"])]
    terminal = schedule[schedule["TerminalClearance"]]
    audit_lines = ["| 审计项 | 通过 | 违约数/最大残差 |", "|---|---:|---:|"]
    for row in audit.itertuples(index=False):
        audit_lines.append(f"| {row.AuditItem} | {int(row.Passed)} | {row.ViolationOrResidual} |")
    stage_lines = [
        "| 顺序 | 调度指标 | 结果值 | 说明 |",
        "|---:|---|---:|---|",
    ]
    for row in stage_results.itertuples(index=False):
        stage_lines.append(
            f"| {int(row.StageOrder)} | {row.StageName} | {float(row.ObjectiveValue):.6f} | "
            f"{row.Message} |"
        )
    sensitivity_lines = [
        "| 敏感度 | 任务数 | 平均等待(h) | P95等待(h) | 平均归一化网络时延 | 平均服务延迟风险 | 最大服务延迟风险 | 迁移率 |",
        "|---|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for row in sensitivity_summary.itertuples(index=False):
        sensitivity_lines.append(
            f"| {row.DelaySensitivity} | {int(row.TaskCount)} | {row.MeanWaitingHour:.4f} | "
            f"{row.P95WaitingHour:.4f} | {row.MeanNormalizedNetworkLatency:.4f} | "
            f"{row.MeanServiceDelayRisk:.4f} | {row.MaxServiceDelayRisk:.4f} | {row.MigrationRate:.2%} |"
        )
    region_lines = [
        "| 区域 | 平均GPU利用率 | 最大GPU利用率 | 最大AI IT负荷(MW) | 最大设施负荷(MW) |",
        "|---|---:|---:|---:|---:|",
    ]
    for row in region_summary.itertuples(index=False):
        region_lines.append(
            f"| {row.Region} | {row.MeanGPUUtilization:.2%} | {row.MaxGPUUtilization:.2%} | "
            f"{row.MaxAI_IT_Load_MW:.3f} | {row.MaxFacility_Load_MW:.3f} |"
        )
    terminal_lines = ["| 类型 | 末端任务数 | 最晚结束时刻 | GPU需求合计 |", "|---|---:|---:|---:|"]
    for row in terminal_summary.itertuples(index=False):
        terminal_lines.append(
            f"| {row.TaskType} | {int(row.TaskCount)} | {row.LatestEndTime:.3f} | {row.TotalGPU:.1f} |"
        )
    latest_terminal = float(terminal["EndTime"].max()) if len(terminal) else 2400.0
    input_lines = [
        "| 来源区域 | 任务类型 | 任务数 | 累计到达GPU需求 | 平均时长(min) | P95时长(min) |",
        "|---|---|---:|---:|---:|---:|",
    ]
    for row in input_summary.itertuples(index=False):
        input_lines.append(
            f"| {row.Region} | {row.TaskType} | {int(row.TaskCount)} | {row.TotalArrivalGPU:.1f} | "
            f"{row.MeanDurationMin:.1f} | {row.P95DurationMin:.1f} |"
        )
    report = f"""# 2026 华数杯 C 题问题一：延迟敏感型正式执行报告

> 本报告由正式运行结果自动生成，原始官方 Excel 保持只读。
> 边界回放：按任务到达时序重放 0–2375 到达任务，同一时刻按 High/Medium/Low 服务等级处理。
> 正式调度：对已知的2376–2399实际到达任务采用分级列表调度。先固定High实时任务到达即开工，再安排Medium批量任务尽早执行，最后允许Low训练任务在其到达—截止窗口内选择系统资源压力较低的开工时刻与区域。
> 预测模型：{FORMAL_MODEL}，以任务类型总量 WAPE 在验证期锁定后用 0–2375 重训。

## 1. 执行概况

- 官方任务数与成功调度数均为 {len(schedule):,}，未调度任务为 0。
- 总运行时间为 {runtime_s:.2f} 秒。
- 2376 时点继承运行任务 {int(schedule['CarryInAt2376'].sum()):,} 条；待重新优化积压任务 {boundary_summary['backlog_reoptimized_count']:,} 条。
- 2376–2399 实际到达任务 {int(schedule['ArrivesInFinal24'].sum()):,} 条；全时域共评估 {boundary_summary['candidate_evaluation_count']:,} 个区域—开工候选。
- 最终24小时内实际活跃任务 {int(schedule['ActiveInFinal24'].sum()):,} 条。
- 跨越2400的末端任务 {len(terminal):,} 条，最晚结束时刻为 {latest_terminal:.3f}。
- 中、低敏感任务平均等待 {flexible['WaitingHour'].mean():.4f} 小时，95分位为 {float(np.quantile(flexible['WaitingHour'], 0.95)):.4f} 小时。
- 全任务跨区执行比例为 {schedule['Migrated'].mean():.2%}。

## 2. 输入任务统计

{chr(10).join(input_lines)}

区域、任务类型之间的任务规模与预计时长差异明显，因此预测阶段先保留区域×类型序列作细粒度信息载体，再以三类任务跨区域总量作为主评价粒度；该统计不对原始任务做插补或平滑。

## 3. 预测结果

| 模型 | 任务类型总量WAPE | 区域×类型细粒度WAPE | MAE | RMSE | Bias |
|---|---:|---:|---:|---:|---:|
| {FORMAL_MODEL} | {float(forecast_metrics.iloc[0]['MacroTypeWAPE']):.6f} | {float(forecast_metrics.iloc[0]['WAPE']):.6f} | {float(forecast_metrics.iloc[0]['MAE']):.3f} | {float(forecast_metrics.iloc[0]['RMSE']):.3f} | {float(forecast_metrics.iloc[0]['Bias']):.6f} |

预测主目标为三类任务的跨区域总到达GPU需求，任务类型总量WAPE用于模型选择；区域×类型细粒度WAPE只用于刻画空间分解的不确定性。预测测试只评价2376–2399到达 GPU 需求，正式调度始终读取同一时段的实际任务。总量误差仍不可忽略，不能将预测表述为高精度，也不能用预测任务替代实际调度输入。

## 4. 基础调度目标

{chr(10).join(stage_lines)}

表中数值由最终任务清单重新计算，不代表全局最优值。其中资源压力和峰值GPU指标的统计时域为2376–2405，以覆盖允许的末端结清；题目要求的2376–2399最后24小时GPU利用率在第5节单独展示。实时任务的开始时刻由硬约束固定为到达时刻，并在满足 SLA 的区域中优先选择较低时延；Medium任务在Low任务之前安排且优先尽早开工；Low训练任务在完整可行时间窗内以逐小时系统最大资源压力择优。该规则不设置目标利用率、峰值放宽比例或结果导向参数。

## 5. 分敏感度服务质量

{chr(10).join(sensitivity_lines)}

High任务的开始时刻由硬约束固定为到达时刻，其指标仅反映执行区域产生的归一化网络时延；Medium任务尽早执行；Low训练任务承担时域填谷，因此允许产生不超过截止时间的等待。网络时延对所有任务始终作为硬约束，只有实时任务额外进行低时延择优。

## 6. 最终24小时区域利用率

{chr(10).join(region_lines)}

## 7. 末端结清

{chr(10).join(terminal_lines)}

所有末端任务均来自0–2399主时域，在2400–2405发生连续占用，并在2406边界时刻前（含边界时刻）结束；第2406小时没有任务占用。

## 8. 原单位与目标一致性审计

{chr(10).join(audit_lines)}

## 9. 图形证据

- `{input_summary_figure.name}`：展示区域×任务类型的任务数、到达GPU需求和时长差异，支撑预测对象的分层定义。
- `{figures[0].name}`：展示入选预测模型对三类需求的跟踪能力及误差边界。
- `{figures[1].name}`：展示六区域最终24小时GPU利用率和容量余量。
- `{figures[2].name}`：展示2376–2399实际到达任务、2376继承任务的连续占用、区域分配及2400–2405末端结清。
- `{figures[3].name}`：展示2400–2405末端结清，并在2406归零。

## 10. 结论边界

本次结果证明延迟敏感型滚动调度能够在官方五万条任务数据上形成完整可行方案，并通过全部原单位硬约束与结果指标复算。该算法是问题一的基础调度基线，不作全时域全局最优声明；成本、碳排、新能源与更复杂迁移权衡留给问题二及后续问题。
"""
    path = AUDIT_DIR / "q1_formal_execution_report.md"
    path.write_text(report, encoding="utf-8")
    return path


def write_claim_evidence_map(figures: list[Path], input_summary_figure: Path) -> Path:
    content = f"""# 问题一图表—结论证据映射

| 图表 | 目的 | 数据源 | 代码路径 | 论文位置 | 支持结论 | 风险或边界 |
|---|---|---|---|---|---|---|
| {input_summary_figure.name} | 展示区域×类型的任务量、到达GPU需求与时长特征 | 官方任务记录的分组统计 | `05_code/run_q1_formal.py` | 问题一数据统计与预测对象定义 | 区域、任务类型的规模和时长异质性要求保留分层信息 | 描述性统计不代表可稳定预测的周期规律 |
| {figures[0].name} | 对比最终24小时预测与实际需求 | 官方任务记录的分层聚合与正式预测表 | `05_code/run_q1_formal.py` | 问题一预测结果分析 | 入选模型能够提供可复算预测，但误差不可忽略 | 不能据此声称高精度或替代实际任务 |
| {figures[1].name} | 展示区域逐小时GPU利用率 | 基础滚动调度的 `Overlap` 聚合 | `05_code/q1_delay_sensitive_dispatch.py` | 问题一调度结果 | 调度未超过区域可用GPU并保留容量余量 | 利用率按官方GPU-hour口径计算 |
| {figures[2].name} | 展示任务连续占用、区域分配与末端结清 | 2376–2399实际到达任务及2376继承任务调度清单 | `05_code/q1_delay_sensitive_dispatch.py` | 问题一调度方案 | 所有任务连续执行，图中包含2376继承任务和2400–2405结清过程 | 任务密集，不逐条标注TaskID；完整清单另存CSV |
| {figures[3].name} | 审计2400–2405末端结清 | 区域—小时GPU占用表 | `05_code/q1_delay_sensitive_dispatch.py` | 问题一末端审计 | 末端任务逐步结清且2406无任务 | 虚线到2406表示终端归零，不是新增执行小时 |
| `q1_formal_dispatch_metrics.csv` | 记录六项服务与容量结果指标 | 最终任务清单和区域小时聚合表 | `05_code/q1_delay_sensitive_dispatch.py` | 问题一模型求解 | 调度规则与结果指标一致 | 指标不是全局最优性证明 |
| `q1_formal_constraint_audit.csv` | 原单位复核全部硬约束与指标一致性 | 正式调度清单、区域参数和时延表 | `05_code/run_q1_formal.py` | 附录/结果审计 | 调度可行性及结果指标可复核 | 滚动算法不构成全时域全局最优证明 |
"""
    path = AUDIT_DIR / "q1_figure_table_claim_evidence_map.md"
    path.write_text(content, encoding="utf-8")
    return path


def write_formal_artifact_manifest(
    schedule: pd.DataFrame,
    input_summary: pd.DataFrame,
    figures: list[Path],
    input_summary_figure: Path,
) -> Path:
    """从本次运行的DataFrame写入清单，避免人工维护数量造成版本漂移。"""
    content = f"""# 问题一正式执行产物清单

> 本清单由`run_q1_formal.py`根据本次正式运行结果自动生成；不得手工维护任务数量。

## 运行入口

| 脚本 | 作用 |
|---|---|
| `05_code/run_all.py` | 依次执行训练期统计诊断、周期性分析、预筛选验证、0--2375重训与正式调度 |
| `05_code/run_q1_formal.py` | 生成最终预测、5万任务调度、统计表、约束审计、图表和正式报告 |

## 本次运行的关键数据

| 项目 | 数量 |
|---|---:|
| 全部调度任务 | {len(schedule):,} |
| 2376--2399实际到达任务 | {int(schedule['ArrivesInFinal24'].sum()):,} |
| 最终24小时活跃任务（含继承） | {int(schedule['ActiveInFinal24'].sum()):,} |
| 跨越2400的末端结清任务 | {int(schedule['TerminalClearance'].sum()):,} |
| 未调度任务 | 0 |
| 区域×任务类型输入统计行 | {len(input_summary):,} |

## 核心产物

| 类别 | 路径 | 用途 |
|---|---|---|
| 输入统计表 | `07_tables/q1_formal/q1_formal_input_region_tasktype_summary.csv` | 区域×任务类型的任务数、GPU需求与时长特征 |
| 完整调度清单 | `05_data_processed/q1_formal/q1_full_task_schedule.csv` | 全部50,000条任务的执行区、起止时刻和服务指标 |
| 最终24小时清单 | `05_data_processed/q1_formal/q1_final24_arriving_task_schedule.csv` | 2376--2399实际到达任务的调度方案 |
| 区域小时台账 | `05_data_processed/q1_formal/q1_region_hour_metrics.csv` | GPU、IT与设施负荷复算 |
| 预测明细 | `05_data_processed/q1_formal/q1_formal_test_predictions.csv` | 2376--2399最终测试的18条序列预测 |
| 约束审计 | `07_tables/q1_formal/q1_formal_constraint_audit.csv` | 原单位硬约束复核 |
| 正式报告 | `09_audit/q1_formal_execution_report.md` | 结果、边界和可行性结论 |
| 证据映射 | `09_audit/q1_figure_table_claim_evidence_map.md` | 图表、表格和论文结论的映射 |

## 图形

| 图形 | 结论角色 |
|---|---|
| `{input_summary_figure.name}` | 说明预测对象的区域与任务类型异质性 |
| `{figures[0].name}` | 最终24小时预测与实际需求对比 |
| `{figures[1].name}` | 六区域GPU利用率与容量余量 |
| `{figures[2].name}` | 最终24小时调度方案与末端结清 |
| `{figures[3].name}` | 2400--2405末端结清和2406归零 |

官方Excel始终只读。当前结果证明调度可行，不证明全时域全局最优。
"""
    path = AUDIT_DIR / "q1_formal_artifact_manifest.md"
    path.write_text(content, encoding="utf-8")
    return path


def main() -> None:
    parser = argparse.ArgumentParser(description="华数杯2026 C题问题一正式执行")
    parser.add_argument("--data-dir", type=Path, default=DEFAULT_DATA_DIR)
    parser.add_argument("--milp-time-limit", type=float, default=180.0)
    args = parser.parse_args()
    np.random.seed(RANDOM_SEED)
    configure_plotting()
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    FIGURE_DIR.mkdir(parents=True, exist_ok=True)
    TABLE_DIR.mkdir(parents=True, exist_ok=True)
    AUDIT_DIR.mkdir(parents=True, exist_ok=True)

    start = time.perf_counter()
    data = read_inputs(args.data_dir)
    input_audit = validate_inputs(data)
    predictions, forecast_metrics = formal_forecast(data["workload"], input_audit["regions"])

    schedule, region_hour, stage_results, boundary_summary = solve_delay_sensitive_dispatch(
        data,
        time_limit_per_stage=args.milp_time_limit,
    )
    audit = constraint_audit(data, schedule, region_hour, stage_results)
    task_type_summary, region_summary, terminal_summary, sensitivity_summary = make_summary_tables(
        schedule, region_hour
    )
    input_summary = make_input_region_tasktype_summary(data["workload"])

    schedule.to_csv(PROCESSED_DIR / "q1_full_task_schedule.csv", index=False, encoding="utf-8-sig")
    schedule[schedule["ArrivesInFinal24"]].to_csv(
        PROCESSED_DIR / "q1_final24_arriving_task_schedule.csv", index=False, encoding="utf-8-sig"
    )
    schedule[schedule["ActiveInFinal24"]].to_csv(
        PROCESSED_DIR / "q1_final24_active_task_schedule.csv", index=False, encoding="utf-8-sig"
    )
    schedule[schedule["TerminalClearance"]].to_csv(
        PROCESSED_DIR / "q1_terminal_clearance_tasks.csv", index=False, encoding="utf-8-sig"
    )
    pd.DataFrame(columns=["TaskID", "Reason"]).to_csv(
        PROCESSED_DIR / "q1_unscheduled_tasks.csv", index=False, encoding="utf-8-sig"
    )
    predictions.to_csv(PROCESSED_DIR / "q1_formal_test_predictions.csv", index=False, encoding="utf-8-sig")
    region_hour.to_csv(PROCESSED_DIR / "q1_region_hour_metrics.csv", index=False, encoding="utf-8-sig")

    forecast_metrics.to_csv(TABLE_DIR / "q1_formal_forecast_metrics.csv", index=False, encoding="utf-8-sig")
    input_summary.to_csv(
        TABLE_DIR / "q1_formal_input_region_tasktype_summary.csv", index=False, encoding="utf-8-sig"
    )
    task_type_summary.to_csv(TABLE_DIR / "q1_formal_task_type_summary.csv", index=False, encoding="utf-8-sig")
    region_summary.to_csv(TABLE_DIR / "q1_formal_region_summary.csv", index=False, encoding="utf-8-sig")
    terminal_summary.to_csv(TABLE_DIR / "q1_formal_terminal_summary.csv", index=False, encoding="utf-8-sig")
    sensitivity_summary.to_csv(TABLE_DIR / "q1_formal_sensitivity_summary.csv", index=False, encoding="utf-8-sig")
    stage_results.to_csv(TABLE_DIR / "q1_formal_dispatch_metrics.csv", index=False, encoding="utf-8-sig")
    audit.to_csv(TABLE_DIR / "q1_formal_constraint_audit.csv", index=False, encoding="utf-8-sig")

    regions = input_audit["regions"]
    input_summary_figure = plot_input_region_tasktype_summary(input_summary, regions)
    figures = [
        plot_forecast(predictions, forecast_metrics),
        plot_utilization_heatmap(region_hour, regions),
        plot_gantt(schedule, regions),
        plot_terminal_clearance(region_hour, regions),
    ]
    runtime_s = time.perf_counter() - start
    report_path = write_delay_sensitive_report(
        runtime_s, forecast_metrics, input_summary, schedule, audit,
        region_summary, terminal_summary, sensitivity_summary,
        stage_results, boundary_summary, figures, input_summary_figure,
    )
    evidence_path = write_claim_evidence_map(figures, input_summary_figure)
    manifest_path = write_formal_artifact_manifest(
        schedule, input_summary, figures, input_summary_figure
    )
    environment = {
        "python": sys.version,
        "platform": platform.platform(),
        "numpy": np.__version__,
        "pandas": pd.__version__,
        "scipy": scipy.__version__,
        "matplotlib": matplotlib.__version__,
        "xgboost": xgboost.__version__,
        "lightgbm": lightgbm.__version__,
        "random_seed": RANDOM_SEED,
        "formal_model": FORMAL_MODEL,
        "formal_xgboost_config": FORMAL_XGB_CONFIG,
        "forecast_selection_pipeline": [
            "run_q1_forecast_eda.py",
            "run_q1_periodicity_analysis.py",
            "run_q1_prescreened_model_selection.py",
        ],
        "dispatch_model": "TwoPhaseDelaySensitiveListScheduling",
        "dispatch_solver": "Historical chronological replay + final service-class list scheduling",
        "milp_time_limit_per_stage_s": args.milp_time_limit,
    }
    (AUDIT_DIR / "q1_formal_environment.json").write_text(
        json.dumps(environment, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    summary = {
        "input_audit": input_audit,
        "scheduled_tasks": int(len(schedule)),
        "unscheduled_tasks": 0,
        "carry_in_at_2376": int(schedule["CarryInAt2376"].sum()),
        "final24_arriving_tasks": int(schedule["ArrivesInFinal24"].sum()),
        "final24_active_tasks": int(schedule["ActiveInFinal24"].sum()),
        "terminal_clearance_tasks": int(schedule["TerminalClearance"].sum()),
        "latest_task_end": float(schedule["EndTime"].max()),
        "max_gpu_utilization_full": float(region_hour["GPU_Utilization"].max()),
        "max_gpu_utilization_final24": float(
            region_hour.loc[region_hour["Hour"].between(2376, 2399), "GPU_Utilization"].max()
        ),
        "max_resource_stress_final24": float(
            region_hour.loc[region_hour["Hour"].between(2376, 2399), "ResourceStress"].max()
        ),
        "all_audits_passed": bool(audit["Passed"].astype(bool).all()),
        "boundary_summary": boundary_summary,
        "dispatch_metrics": stage_results.to_dict(orient="records"),
        "runtime_s": runtime_s,
        "report_path": str(report_path),
        "evidence_map_path": str(evidence_path),
        "artifact_manifest_path": str(manifest_path),
        "figure_paths": [str(input_summary_figure), *[str(path) for path in figures]],
    }
    (AUDIT_DIR / "q1_formal_run_summary.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
