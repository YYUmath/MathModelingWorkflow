"""问题二：官方输入审计、任务柔性统计与基准能源指标同口径重算。"""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd

from run_q1_feasibility import DEFAULT_DATA_DIR, PROJECT_ROOT, read_inputs, validate_inputs


PROCESSED_DIR = PROJECT_ROOT / "05_data_processed" / "q2_data_audit"
TABLE_DIR = PROJECT_ROOT / "07_tables" / "q2_data_audit"
AUDIT_DIR = PROJECT_ROOT / "09_audit"
METRIC_HOURS = set(range(2406))


def read_q2_inputs(data_dir: Path) -> dict[str, pd.DataFrame]:
    return read_inputs(data_dir)


def validate_q2_inputs(data: dict[str, pd.DataFrame]) -> dict[str, object]:
    base = validate_inputs(data)
    required_time = {
        "Hour", "Region", "ElectricityPrice_CNY_per_MWh", "SellPrice_CNY_per_MWh",
        "CarbonIntensity_tCO2_per_MWh", "AvailableRenewable_MW", "UsedRenewable_MW",
        "RenewableCharge_MW", "Curtailment_MW", "GridPurchase_MW", "GridCharge_MW", "GridSell_MW",
        "Baseline_AI_IT_Load_MW", "NonAI_IT_Load_MW",
    }
    missing_time = sorted(required_time - set(data["region_time"].columns))
    if missing_time:
        raise ValueError(f"问题二字段不完整: region_time缺少={missing_time}")
    regions = set(data["gpu"]["Region"].astype(str))
    metric = data["region_time"].loc[data["region_time"]["Hour"].isin(METRIC_HOURS)]
    if len(metric) != len(regions) * 2406:
        raise ValueError("问题二结算时域应恰为 6×2406 条区域—小时记录")
    if metric.isna().any().any():
        raise ValueError("问题二结算时域存在缺失值")
    base.update({
        "q2_metric_rows": int(len(metric)),
        "q2_metric_hours": [0, 2405],
        "official_q2_input_files": [
            "GPU_information.xlsx", "workload_trace.xlsx", "network_latency.xlsx",
            "region_time_data.xlsx", "power_mapping.xlsx",
        ],
    })
    return base


def task_flexibility_table(data: dict[str, pd.DataFrame]) -> pd.DataFrame:
    workload = data["workload"].copy()
    regions = sorted(data["gpu"]["Region"].astype(str).unique())
    latency = data["latency"].copy()
    latency_map = {
        (str(row.FromRegion), str(row.ToRegion)): float(row.NetworkLatency_ms)
        for row in latency.itertuples(index=False)
    }
    workload["DurationHour"] = workload["EstimatedDuration_min"] / 60.0
    workload["EarliestHour"] = workload[["ArrivalHour", "EarliestStartHour"]].max(axis=1)
    workload["SlackHour"] = (
        np.minimum(workload["LatestFinishHour"], 2406)
        - workload["EarliestHour"]
        - workload["DurationHour"]
    )
    feasible_counts: list[int] = []
    remote_counts: list[int] = []
    min_latency: list[float] = []
    for row in workload.itertuples(index=False):
        allowed = [
            latency_map[(str(row.SourceRegion), region)]
            for region in regions
            if latency_map[(str(row.SourceRegion), region)] <= float(row.MaxLatency_ms) + 1e-12
        ]
        feasible_counts.append(len(allowed))
        remote_counts.append(sum(
            1 for region in regions
            if region != str(row.SourceRegion)
            and latency_map[(str(row.SourceRegion), region)] <= float(row.MaxLatency_ms) + 1e-12
        ))
        min_latency.append(float(min(allowed)))
    workload["FeasibleRegionCount"] = feasible_counts
    workload["FeasibleRemoteRegionCount"] = remote_counts
    workload["MinimumFeasibleLatency_ms"] = min_latency
    workload["GPUHour"] = workload["GPU_Demand"] * workload["DurationHour"]
    group_cols = ["TaskType", "DelaySensitivity", "SourceRegion"]
    summary = (
        workload.groupby(group_cols, observed=True)
        .agg(
            TaskCount=("TaskID", "size"),
            GPUHour=("GPUHour", "sum"),
            MeanGPU=("GPU_Demand", "mean"),
            MedianDuration_min=("EstimatedDuration_min", "median"),
            MeanSlackHour=("SlackHour", "mean"),
            P50SlackHour=("SlackHour", "median"),
            P10SlackHour=("SlackHour", lambda x: x.quantile(0.10)),
            MeanFeasibleRegions=("FeasibleRegionCount", "mean"),
            MeanFeasibleRemoteRegions=("FeasibleRemoteRegionCount", "mean"),
            NoRemoteFeasibleShare=("FeasibleRemoteRegionCount", lambda x: (x == 0).mean()),
            MeanMinimumFeasibleLatency_ms=("MinimumFeasibleLatency_ms", "mean"),
        )
        .reset_index()
        .sort_values(group_cols, ignore_index=True)
    )
    return workload, summary


def baseline_energy_table(data: dict[str, pd.DataFrame]) -> tuple[pd.DataFrame, pd.DataFrame]:
    frame = data["region_time"].loc[
        data["region_time"]["Hour"].isin(METRIC_HOURS)
    ].copy()
    frame["RecomputedCost_CNY"] = (
        frame["GridPurchase_MW"] * frame["ElectricityPrice_CNY_per_MWh"]
        - frame["GridSell_MW"] * frame["SellPrice_CNY_per_MWh"]
    )
    frame["RecomputedCarbon_tCO2"] = (
        frame["GridPurchase_MW"] * frame["CarbonIntensity_tCO2_per_MWh"]
    )
    frame["RenewableUtilized_MW"] = (
        frame["UsedRenewable_MW"]
        + frame["RenewableCharge_MW"]
        + frame["GridSell_MW"]
    )
    frame["RenewableCoveragePotential"] = np.where(
        frame["Total_Load_MW"] > 1e-12,
        frame["AvailableRenewable_MW"] / frame["Total_Load_MW"],
        np.nan,
    )
    summary = (
        frame.groupby("Region", observed=True)
        .agg(
            BaselineCost_CNY=("RecomputedCost_CNY", "sum"),
            BaselineCarbon_tCO2=("RecomputedCarbon_tCO2", "sum"),
            AvailableRenewable_MWh=("AvailableRenewable_MW", "sum"),
            UsedRenewable_MWh=("UsedRenewable_MW", "sum"),
            RenewableCharge_MWh=("RenewableCharge_MW", "sum"),
            RenewableExport_MWh=("GridSell_MW", "sum"),
            Curtailment_MWh=("Curtailment_MW", "sum"),
            GridPurchase_MWh=("GridPurchase_MW", "sum"),
            GridSell_MWh=("GridSell_MW", "sum"),
            MeanPrice_CNY_per_MWh=("ElectricityPrice_CNY_per_MWh", "mean"),
            MeanCarbonIntensity_tCO2_per_MWh=("CarbonIntensity_tCO2_per_MWh", "mean"),
            MeanRenewableCoveragePotential=("RenewableCoveragePotential", "mean"),
            BaselineAITLoad_MWh=("Baseline_AI_IT_Load_MW", "sum"),
            NonAIITLoad_MWh=("NonAI_IT_Load_MW", "sum"),
        )
        .reset_index()
    )
    summary["RenewableUtilization"] = (
        (summary["UsedRenewable_MWh"] + summary["RenewableCharge_MWh"] + summary["RenewableExport_MWh"])
        / summary["AvailableRenewable_MWh"]
    )
    total = {
        "Region": "ALL",
        "BaselineCost_CNY": summary["BaselineCost_CNY"].sum(),
        "BaselineCarbon_tCO2": summary["BaselineCarbon_tCO2"].sum(),
        "AvailableRenewable_MWh": summary["AvailableRenewable_MWh"].sum(),
        "UsedRenewable_MWh": summary["UsedRenewable_MWh"].sum(),
        "RenewableCharge_MWh": summary["RenewableCharge_MWh"].sum(),
        "RenewableExport_MWh": summary["RenewableExport_MWh"].sum(),
        "Curtailment_MWh": summary["Curtailment_MWh"].sum(),
        "GridPurchase_MWh": summary["GridPurchase_MWh"].sum(),
        "GridSell_MWh": summary["GridSell_MWh"].sum(),
        "MeanPrice_CNY_per_MWh": np.average(
            summary["MeanPrice_CNY_per_MWh"], weights=summary["GridPurchase_MWh"].clip(lower=1e-12)
        ),
        "MeanCarbonIntensity_tCO2_per_MWh": np.average(
            summary["MeanCarbonIntensity_tCO2_per_MWh"], weights=summary["GridPurchase_MWh"].clip(lower=1e-12)
        ),
        "MeanRenewableCoveragePotential": frame["RenewableCoveragePotential"].mean(),
        "BaselineAITLoad_MWh": summary["BaselineAITLoad_MWh"].sum(),
        "NonAIITLoad_MWh": summary["NonAIITLoad_MWh"].sum(),
        "RenewableUtilization": (
            (summary["UsedRenewable_MWh"].sum() + summary["RenewableCharge_MWh"].sum() + summary["RenewableExport_MWh"].sum())
            / summary["AvailableRenewable_MWh"].sum()
        ),
    }
    summary = pd.concat([summary, pd.DataFrame([total])], ignore_index=True)
    signal = (
        frame.groupby("Region", observed=True)
        .agg(
            PriceMin=("ElectricityPrice_CNY_per_MWh", "min"),
            PriceP50=("ElectricityPrice_CNY_per_MWh", "median"),
            PriceMax=("ElectricityPrice_CNY_per_MWh", "max"),
            CarbonMin=("CarbonIntensity_tCO2_per_MWh", "min"),
            CarbonP50=("CarbonIntensity_tCO2_per_MWh", "median"),
            CarbonMax=("CarbonIntensity_tCO2_per_MWh", "max"),
            RenewableMin_MW=("AvailableRenewable_MW", "min"),
            RenewableP50_MW=("AvailableRenewable_MW", "median"),
            RenewableMax_MW=("AvailableRenewable_MW", "max"),
            PriceCarbonCorrelation=("ElectricityPrice_CNY_per_MWh", lambda x: x.corr(frame.loc[x.index, "CarbonIntensity_tCO2_per_MWh"])),
            CarbonRenewableCorrelation=("CarbonIntensity_tCO2_per_MWh", lambda x: x.corr(frame.loc[x.index, "AvailableRenewable_MW"])),
        )
        .reset_index()
    )
    return summary, signal


def main() -> None:
    data = read_q2_inputs(DEFAULT_DATA_DIR)
    input_audit = validate_q2_inputs(data)
    task_detail, task_summary = task_flexibility_table(data)
    baseline_summary, signal_summary = baseline_energy_table(data)

    for directory in (PROCESSED_DIR, TABLE_DIR, AUDIT_DIR):
        directory.mkdir(parents=True, exist_ok=True)
    task_detail.to_csv(PROCESSED_DIR / "q2_task_flexibility_detail.csv", index=False, encoding="utf-8-sig")
    task_summary.to_csv(TABLE_DIR / "q2_task_flexibility_summary.csv", index=False, encoding="utf-8-sig")
    baseline_summary.to_csv(TABLE_DIR / "q2_baseline_energy_recalculation.csv", index=False, encoding="utf-8-sig")
    signal_summary.to_csv(TABLE_DIR / "q2_region_energy_signal_summary.csv", index=False, encoding="utf-8-sig")
    payload = {
        "input_audit": input_audit,
        "task_flexibility": {
            "total_tasks": int(len(task_detail)),
            "high_tasks": int((task_detail["DelaySensitivity"] == "High").sum()),
            "medium_tasks": int((task_detail["DelaySensitivity"] == "Medium").sum()),
            "low_tasks": int((task_detail["DelaySensitivity"] == "Low").sum()),
            "mean_feasible_regions": float(task_detail["FeasibleRegionCount"].mean()),
            "no_remote_feasible_share": float((task_detail["FeasibleRemoteRegionCount"] == 0).mean()),
        },
        "baseline_total": baseline_summary.loc[baseline_summary["Region"] == "ALL"].iloc[0].to_dict(),
        "outputs": {
            "task_detail": str(PROCESSED_DIR / "q2_task_flexibility_detail.csv"),
            "task_summary": str(TABLE_DIR / "q2_task_flexibility_summary.csv"),
            "baseline_summary": str(TABLE_DIR / "q2_baseline_energy_recalculation.csv"),
            "signal_summary": str(TABLE_DIR / "q2_region_energy_signal_summary.csv"),
        },
    }
    (AUDIT_DIR / "q2_data_audit_summary.json").write_text(
        json.dumps(payload, ensure_ascii=False, indent=2, default=float), encoding="utf-8"
    )
    print(json.dumps(payload, ensure_ascii=False, indent=2, default=float))


if __name__ == "__main__":
    main()
