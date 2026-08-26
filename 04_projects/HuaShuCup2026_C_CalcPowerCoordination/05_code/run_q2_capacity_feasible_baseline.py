"""问题二全时域严格容量可行基线。

先在全部 50,000 条任务上满足 GPU、IT、设施功率、SLA 与完成时限；该结果
仅是进入碳优化前的可行起点，不把容量优先的调度误当作最终低碳方案。
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np
import pandas as pd

from q1_delay_sensitive_dispatch import DelaySensitiveReplayScheduler
from q2_carbon_scheduler import (
    Q2Context,
    ScheduleOption,
    build_context,
    capacity_audit,
    evaluate_energy,
    service_metrics,
)
from run_q1_feasibility import DEFAULT_DATA_DIR, PROJECT_ROOT, read_inputs
from run_q2_data_audit import validate_q2_inputs


PROCESSED_DIR = PROJECT_ROOT / "05_data_processed" / "q2_capacity_baseline"
TABLE_DIR = PROJECT_ROOT / "07_tables" / "q2_capacity_baseline"
AUDIT_DIR = PROJECT_ROOT / "09_audit"


def build_schedule_frame(
    workload: pd.DataFrame, placements: dict[int, object], context: Q2Context
) -> tuple[pd.DataFrame, list[pd.Series], list[ScheduleOption]]:
    indexed = workload.set_index("TaskID", drop=False)
    records: list[dict[str, object]] = []
    rows: list[pd.Series] = []
    options: list[ScheduleOption] = []
    for task_id, placement in sorted(placements.items()):
        row = indexed.loc[task_id]
        option = ScheduleOption(placement.region, int(placement.start), float(placement.latency))
        rows.append(row)
        options.append(option)
        records.append({
            "TaskID": task_id,
            "TaskType": row["TaskType"],
            "DelaySensitivity": row["DelaySensitivity"],
            "SourceRegion": row["SourceRegion"],
            "ExecuteRegion": option.region,
            "ArrivalHour": row["ArrivalHour"],
            "EarliestStartHour": row["EarliestStartHour"],
            "StartHour": option.start,
            "FinishHour": placement.end,
            "LatestFinishHour": row["LatestFinishHour"],
            "GPU_Demand": row["GPU_Demand"],
            "Latency_ms": option.latency_ms,
            "MaxLatency_ms": row["MaxLatency_ms"],
            "WaitHour": option.start - float(row["ArrivalHour"]),
            "Migrated": option.region != str(row["SourceRegion"]),
            "ScheduleStage": "CapacityFeasibleChronologicalBaseline",
        })
    return pd.DataFrame(records), rows, options


def run(data_dir: Path) -> dict[str, object]:
    for directory in (PROCESSED_DIR, TABLE_DIR, AUDIT_DIR):
        directory.mkdir(parents=True, exist_ok=True)
    data = read_inputs(data_dir)
    validation = validate_q2_inputs(data)
    context = build_context(data)
    scheduler = DelaySensitiveReplayScheduler(
        data, data["workload"], load_shift_low=False, solution_phase="Q2CapacityFeasibleBaseline"
    )
    placements, failures = scheduler.run()
    if not failures.empty:
        failures.to_csv(PROCESSED_DIR / "q2_capacity_baseline_failures.csv", index=False, encoding="utf-8-sig")
        raise RuntimeError(f"全时域容量回放未完成，失败任务数={len(failures)}")
    schedule, rows, options = build_schedule_frame(data["workload"], placements, context)
    energy = evaluate_energy(scheduler.ai_load, context)
    capacity = capacity_audit(scheduler.gpu_occ, scheduler.ai_load, context)
    service = service_metrics(rows, options, context)
    source_energy = evaluate_energy(
        data["region_time"].loc[
            (data["region_time"]["Hour"] >= 0) & (data["region_time"]["Hour"] < 2406)
        ].pivot(index="Region", columns="Hour", values="Baseline_AI_IT_Load_MW")
        .reindex(index=context.regions, columns=range(2406)).to_numpy(dtype=float),
        context,
    )
    summary = pd.DataFrame([{
        "Scenario": "Official_source-arrival_energy_reference",
        "Cost_CNY": source_energy["cost"], "Carbon_tCO2": source_energy["carbon"],
        "RenewableUtilization": source_energy["renewable_utilization"],
    }, {
        "Scenario": "Capacity_feasible_chronological_baseline",
        "Cost_CNY": energy["cost"], "Carbon_tCO2": energy["carbon"],
        "RenewableUtilization": energy["renewable_utilization"],
        "D_H": service["D_H"], "D_M": service["D_M"], "D_L": service["D_L"],
        "Wait_M_hour": service["Wait_M"], "Wait_L_hour": service["Wait_L"],
        "MigrationCount": service["MigrationCount"],
        "MaxGPUExcess": capacity["gpu_excess"], "MaxITExcess_MW": capacity["it_excess"],
        "MaxFacilityExcess_MW": capacity["facility_excess"],
        "MaxEnergyResidual_MW": float(np.max(np.abs(energy["energy_residual"]))),
    }])
    schedule.to_csv(PROCESSED_DIR / "q2_capacity_feasible_schedule.csv", index=False, encoding="utf-8-sig")
    summary.to_csv(TABLE_DIR / "q2_capacity_feasible_summary.csv", index=False, encoding="utf-8-sig")
    audit = {
        "official_q2_input_files": validation["official_q2_input_files"],
        "scheduled_tasks": int(len(schedule)),
        "failed_tasks": 0,
        "capacity_audit": capacity,
        "energy_nonnegative": energy["nonnegative"],
        "max_energy_residual_mw": float(np.max(np.abs(energy["energy_residual"]))),
        "source_energy_reference_is_not_capacity_feasible": True,
        "scope_boundary": "该表是满足全部硬容量约束的全量可行起点；尚未执行碳优先候选重排，不能作为问题二最终方案。",
    }
    with (AUDIT_DIR / "q2_capacity_feasible_baseline.json").open("w", encoding="utf-8") as handle:
        json.dump(audit, handle, ensure_ascii=False, indent=2)
    return audit


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="问题二全时域容量可行基线")
    parser.add_argument("--data-dir", type=Path, default=DEFAULT_DATA_DIR)
    args = parser.parse_args()
    print(json.dumps(run(args.data_dir), ensure_ascii=False, indent=2))
