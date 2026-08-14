"""问题四：算—储—电联合优化的官方输入与可行域审计。

仅审计真实任务、真实逐时电力参数和官方边界；不把问题二或问题三的
调度输出作为问题四输入。
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_DATA_DIR = PROJECT_ROOT / "data_raw"
TABLE_DIR = PROJECT_ROOT / "07_tables" / "q4_data_audit"
AUDIT_DIR = PROJECT_ROOT / "09_audit"


def read_inputs(data_dir: Path) -> dict[str, pd.DataFrame]:
    spec = {
        "workload": ("workload_trace.xlsx", "Sheet1"),
        "gpu": ("GPU_information.xlsx", "GPU中心基础情况"),
        "latency": ("network_latency.xlsx", "network_latency"),
        "power": ("power_mapping.xlsx", "任务功率映射"),
        "region_time": ("region_time_data.xlsx", "region_time_data"),
        "storage": ("storage_information.xlsx", "storage_information"),
    }
    missing = [file for file, _ in spec.values() if not (data_dir / file).exists()]
    if missing:
        raise FileNotFoundError(f"缺少问题四官方文件: {missing}")
    return {name: pd.read_excel(data_dir / file, sheet_name=sheet) for name, (file, sheet) in spec.items()}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--data-dir", type=Path, default=DEFAULT_DATA_DIR)
    args = parser.parse_args()
    TABLE_DIR.mkdir(parents=True, exist_ok=True)
    AUDIT_DIR.mkdir(parents=True, exist_ok=True)
    data = read_inputs(args.data_dir)
    w, gpu, latency, power, rt, storage = (data[k] for k in ("workload", "gpu", "latency", "power", "region_time", "storage"))
    regions = sorted(gpu.Region.astype(str).unique())
    expected_task_cols = {"TaskID", "TaskType", "ArrivalHour", "GPU_Demand", "EstimatedDuration_min", "DelaySensitivity", "SourceRegion", "MaxLatency_ms", "LatestFinishHour", "EarliestStartHour", "ExecutionMode"}
    if missing := sorted(expected_task_cols - set(w.columns)):
        raise ValueError(f"任务表缺少字段: {missing}")
    if len(regions) != 6 or set(storage.Region.astype(str)) != set(regions):
        raise ValueError("GPU 信息和储能表的区域集合不一致")
    if len(latency[["FromRegion", "ToRegion"]].drop_duplicates()) != 36:
        raise ValueError("网络时延矩阵不是完整的 6×6 有向矩阵")
    if rt[["Region", "Hour"]].duplicated().any() or len(rt) != 6 * 2407:
        raise ValueError("逐时区域表未完整覆盖六区 0--2406 小时")
    if not set(w.SourceRegion.astype(str)).issubset(set(regions)):
        raise ValueError("任务来源区域存在未知值")
    if not w.ArrivalHour.between(0, 2399).all():
        raise ValueError("存在主时域外到达任务")
    if not (w.EstimatedDuration_min > 0).all() or not (w.GPU_Demand > 0).all():
        raise ValueError("任务 GPU 需求或持续时间非正")
    duration_h = w.EstimatedDuration_min / 60.0
    earliest = w[["ArrivalHour", "EarliestStartHour"]].max(axis=1)
    if not (w.LatestFinishHour >= earliest + duration_h).all():
        raise ValueError("存在按官方最早开工也无法在最迟完成时刻前完成的任务")
    if not (w.LatestFinishHour <= 2406 + 1e-9).all():
        raise ValueError("LatestFinishHour 超过 2406")

    lat = latency.pivot(index="FromRegion", columns="ToRegion", values="NetworkLatency_ms").reindex(index=regions, columns=regions)
    realtime = w.TaskType.astype(str).eq("RealTimeInference")
    feasible_destination_count = []
    for row in w.loc[realtime, ["SourceRegion", "MaxLatency_ms"]].itertuples(index=False):
        feasible_destination_count.append(int((lat.loc[str(row.SourceRegion)] <= float(row.MaxLatency_ms)).sum()))
    task_summary = (
        w.assign(DurationHour=duration_h, IsRealTime=realtime)
        .groupby(["TaskType", "DelaySensitivity"], as_index=False)
        .agg(TaskCount=("TaskID", "count"), TotalGPUh=("GPU_Demand", lambda x: float((x * duration_h.loc[x.index]).sum())),
             MeanGPU=("GPU_Demand", "mean"), MeanDurationHour=("DurationHour", "mean"),
             LatestFinishMax=("LatestFinishHour", "max"))
    )
    task_summary.to_csv(TABLE_DIR / "q4_task_type_summary.csv", index=False, encoding="utf-8-sig")
    region_summary = gpu[["Region", "Total_GPU", "Available_GPU", "Max_IT_Power_MW", "PUE", "Max_Facility_Power_MW"]].merge(
        storage[["Region", "StorageCapacity_MWh", "InitialSOC_MWh", "MaxChargePower_MW", "MaxDischargePower_MW", "MaxGridImport_MW", "MaxGridExport_MW", "SellLimit_MW"]], on="Region", how="left"
    )
    region_summary.to_csv(TABLE_DIR / "q4_region_capacity_storage_summary.csv", index=False, encoding="utf-8-sig")
    electricity_summary = (
        rt.groupby("Region", as_index=False)
        .agg(MeanPrice=("ElectricityPrice_CNY_per_MWh", "mean"), MinPrice=("ElectricityPrice_CNY_per_MWh", "min"), MaxPrice=("ElectricityPrice_CNY_per_MWh", "max"),
             MeanCarbon=("CarbonIntensity_tCO2_per_MWh", "mean"), MinCarbon=("CarbonIntensity_tCO2_per_MWh", "min"), MaxCarbon=("CarbonIntensity_tCO2_per_MWh", "max"),
             MeanRenewable=("AvailableRenewable_MW", "mean"), MinRenewable=("AvailableRenewable_MW", "min"), MaxRenewable=("AvailableRenewable_MW", "max"))
    )
    electricity_summary.to_csv(TABLE_DIR / "q4_electricity_parameter_summary.csv", index=False, encoding="utf-8-sig")
    audit = {
        "question": "Q4_joint_compute_storage_power",
        "task_rows": int(len(w)),
        "regions": regions,
        "region_time_rows": int(len(rt)),
        "time_range": [int(rt.Hour.min()), int(rt.Hour.max())],
        "task_type_counts": {str(k): int(v) for k, v in w.TaskType.value_counts().items()},
        "realtime_tasks": int(realtime.sum()),
        "realtime_feasible_destination_min": min(feasible_destination_count),
        "realtime_feasible_destination_max": max(feasible_destination_count),
        "terminal_crossing_tasks": int((w.LatestFinishHour > 2399).sum()),
        "q4_input_rule": "实际任务和实际逐时电力参数；不以Q1预测、Q2调度或Q3储能结果替代输入",
        "joint_decisions": ["任务执行区域", "实时任务执行区域", "弹性任务开工时段", "储能充放电", "购售电", "新能源分配"],
        "fixed_rules": ["实时任务到达即开工并满足单向时延", "任务连续不可抢占不可拆分", "2406不安排任务", "SOC(2406)>=InitialSOC", "不建立线路潮流或网络带宽模型"],
        "scenario_dimensions": ["碳约束", "电价机制", "新能源波动"],
    }
    (AUDIT_DIR / "q4_official_input_audit.json").write_text(json.dumps(audit, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(audit, ensure_ascii=False, indent=2))
    print("\n任务类型汇总：")
    print(task_summary.to_string(index=False))


if __name__ == "__main__":
    main()
