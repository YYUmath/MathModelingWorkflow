from __future__ import annotations

import argparse
import json
import time
from pathlib import Path

import numpy as np
import pandas as pd

from q1_delay_sensitive_dispatch import (
    DelaySensitiveReplayScheduler,
    FinalHorizonBasicMILP,
    build_region_hour_table,
    schedule_to_frame,
)
from run_q1_feasibility import DEFAULT_DATA_DIR, read_inputs, validate_inputs


PROJECT_DIR = Path(__file__).resolve().parents[1]
TABLE_DIR = PROJECT_DIR / "07_tables" / "q1_formal"
AUDIT_DIR = PROJECT_DIR / "09_audit"


def result_metrics(schedule: pd.DataFrame, region_hour: pd.DataFrame) -> dict[str, float]:
    return {
        "F_H_network": float(
            schedule.loc[
                schedule.DelaySensitivity == "High", "NormalizedNetworkLatency"
            ].sum()
        ),
        "F_M_waiting": float(
            schedule.loc[
                schedule.DelaySensitivity == "Medium", "NormalizedWaiting"
            ].sum()
        ),
        "F_L_waiting": float(
            schedule.loc[
                schedule.DelaySensitivity == "Low", "NormalizedWaiting"
            ].sum()
        ),
        "rho_peak_resource": float(
            region_hour.loc[region_hour.Hour.between(2376, 2405), "ResourceStress"].max()
        ),
        "z_peak_gpu_display": float(
            region_hour.loc[region_hour.Hour.between(2376, 2405), "GPU_Utilization"].max()
        ),
        "M_migration": float(schedule.Migrated.sum()),
    }


def feasibility(schedule: pd.DataFrame, region_hour: pd.DataFrame) -> bool:
    earliest = schedule[["ArrivalHour", "EarliestStartHour"]].max(axis=1)
    return bool(
        schedule.TaskID.is_unique
        and (schedule.StartHour >= earliest).all()
        and (
            schedule.loc[
                schedule.TaskType == "RealTimeInference", "StartHour"
            ]
            == schedule.loc[
                schedule.TaskType == "RealTimeInference", "ArrivalHour"
            ]
        ).all()
        and (schedule.NetworkLatency_ms <= schedule.MaxLatency_ms + 1e-9).all()
        and (schedule.EndTime <= schedule.LatestFinishHour + 1e-9).all()
        and (schedule.EndTime <= 2406 + 1e-9).all()
        and (
            region_hour.GPU_Used_EquivalentGPUh
            <= region_hour.Available_GPU + 1e-9
        ).all()
        and (region_hour.IT_Load_MW <= region_hour.Max_IT_Power_MW + 1e-9).all()
        and (
            region_hour.Facility_Load_MW
            <= region_hour.Max_Facility_Power_MW + 1e-9
        ).all()
    )


def main() -> None:
    parser = argparse.ArgumentParser(
        description="问题一基础滚动调度与小规模精确MILP对照"
    )
    parser.add_argument("--data-dir", type=Path, default=DEFAULT_DATA_DIR)
    parser.add_argument("--arrival-hour", type=int, default=2399)
    parser.add_argument("--milp-time-limit", type=float, default=60.0)
    args = parser.parse_args()

    TABLE_DIR.mkdir(parents=True, exist_ok=True)
    AUDIT_DIR.mkdir(parents=True, exist_ok=True)
    data = read_inputs(args.data_dir)
    validate_inputs(data)
    tasks = data["workload"].loc[
        data["workload"].ArrivalHour == args.arrival_hour
    ].copy()
    if tasks.empty:
        raise RuntimeError(f"小时 {args.arrival_hour} 没有任务")

    rolling_started = time.perf_counter()
    dispatcher = DelaySensitiveReplayScheduler(
        data,
        tasks,
        load_shift_low=True,
        solution_phase="SmallValidationRolling",
    )
    ordered = tasks.copy()
    ordered["DurationHour"] = ordered["EstimatedDuration_min"] / 60.0
    ordered["Earliest"] = ordered[["ArrivalHour", "EarliestStartHour"]].max(axis=1)
    ordered["SlackHour"] = (
        np.minimum(ordered["LatestFinishHour"], 2406)
        - ordered["Earliest"]
        - ordered["DurationHour"]
    )
    ordered["GPUHour"] = ordered["GPU_Demand"] * ordered["DurationHour"]
    ordered["SensitivityRank"] = ordered["DelaySensitivity"].map(
        {"High": 0, "Medium": 1, "Low": 2}
    )
    ordered = ordered.sort_values(
        ["SensitivityRank", "SlackHour", "GPUHour", "ArrivalHour", "TaskID"],
        ascending=[True, True, False, True, True],
    )
    for _, row in ordered.iterrows():
        dispatcher.place_one(row)
    rolling_placements = dispatcher.placements
    failures = pd.DataFrame(dispatcher.failures)
    rolling_runtime = time.perf_counter() - rolling_started
    if not failures.empty:
        raise RuntimeError(f"小样本滚动调度失败任务数: {len(failures)}")
    rolling_schedule = schedule_to_frame(tasks, rolling_placements)
    rolling_region_hour = build_region_hour_table(data, rolling_schedule)

    exact_started = time.perf_counter()
    exact_model = FinalHorizonBasicMILP(
        data=data,
        tasks=tasks,
        fixed_placements={},
        time_limit_per_stage=args.milp_time_limit,
    )
    exact_placements, exact_stages = exact_model.solve()
    exact_runtime = time.perf_counter() - exact_started
    exact_schedule = schedule_to_frame(tasks, exact_placements)
    exact_region_hour = build_region_hour_table(data, exact_schedule)

    rolling_metrics = result_metrics(rolling_schedule, rolling_region_hour)
    exact_metrics = result_metrics(exact_schedule, exact_region_hour)
    rows = []
    for method, runtime, schedule, region_hour, metrics in (
        (
            "ChronologicalRolling",
            rolling_runtime,
            rolling_schedule,
            rolling_region_hour,
            rolling_metrics,
        ),
        (
            "ExactSmallMILP",
            exact_runtime,
            exact_schedule,
            exact_region_hour,
            exact_metrics,
        ),
    ):
        rows.append(
            {
                "Method": method,
                "ArrivalHour": args.arrival_hour,
                "TaskCount": len(schedule),
                "Runtime_s": runtime,
                "AllHardConstraintsPassed": feasibility(schedule, region_hour),
                **metrics,
            }
        )
    comparison = pd.DataFrame(rows)
    comparison_path = TABLE_DIR / "q1_basic_scheduler_small_exact_validation.csv"
    stages_path = TABLE_DIR / "q1_basic_scheduler_small_exact_stages.csv"
    comparison.to_csv(comparison_path, index=False, encoding="utf-8-sig")
    exact_stages.to_csv(stages_path, index=False, encoding="utf-8-sig")

    rolling_row = comparison.iloc[0]
    exact_row = comparison.iloc[1]
    report = f"""# 问题一基础调度小规模精确对照

- 对照小时：{args.arrival_hour}；任务数：{len(tasks)}。
- 滚动调度运行时间：{rolling_runtime:.4f} 秒；小规模精确MILP运行时间：{exact_runtime:.4f} 秒。
- 两种方法硬约束均通过：{bool(comparison.AllHardConstraintsPassed.all())}。
- 滚动调度综合资源压力峰值：{rolling_row['rho_peak_resource']:.6f}；精确MILP：{exact_row['rho_peak_resource']:.6f}。
- 滚动调度GPU峰值：{rolling_row['z_peak_gpu_display']:.6f}；精确MILP：{exact_row['z_peak_gpu_display']:.6f}。
- 滚动调度迁移数：{int(rolling_row['M_migration'])}；精确MILP：{int(exact_row['M_migration'])}。

该对照只验证基础滚动规则在一个可精确求解的小样本上的可行性与结果量级，不能把小样本最优性外推为五万任务全局最优。全量正式方案仍以可复现的滚动调度结果和原单位硬约束复算为依据。
"""
    report_path = AUDIT_DIR / "q1_basic_scheduler_small_exact_validation.md"
    report_path.write_text(report, encoding="utf-8")
    print(
        json.dumps(
            {
                "comparison": comparison.to_dict(orient="records"),
                "exact_stages": exact_stages.to_dict(orient="records"),
                "comparison_path": str(comparison_path),
                "stages_path": str(stages_path),
                "report_path": str(report_path),
            },
            ensure_ascii=False,
            indent=2,
        )
    )


if __name__ == "__main__":
    np.random.seed(20260807)
    main()
