"""问题二：基于真实附件的小样本精确候选枚举验证。

该脚本不将缩小实例的最优值外推为 50,000 条任务的全局最优；它只验证
当前问题二的任务约束、容量约束、基准保持边际结算和基准守护目标可共同运行。
"""

from __future__ import annotations

import argparse
import itertools
import json
from pathlib import Path

import numpy as np
import pandas as pd

from q2_carbon_scheduler import (
    HORIZON,
    Q2Context,
    ScheduleOption,
    add_option_load,
    build_context,
    candidate_options,
    capacity_audit,
    evaluate_energy,
    reconstruct_source_baseline,
    service_metrics,
    source_option,
)
from run_q1_feasibility import DEFAULT_DATA_DIR, PROJECT_ROOT, read_inputs
from run_q2_data_audit import validate_q2_inputs


PROCESSED_DIR = PROJECT_ROOT / "05_data_processed" / "q2_small_exact"
TABLE_DIR = PROJECT_ROOT / "07_tables" / "q2_small_exact"
AUDIT_DIR = PROJECT_ROOT / "09_audit"
TOL = 1e-6


def _select_sample(
    workload: pd.DataFrame, context: Q2Context, sample_size: int, window_start: int, window_end: int
) -> list[tuple[pd.Series, list[ScheduleOption]]]:
    """选取有跨区及移时空间的真实批量/训练任务，规则固定且可重复。"""

    duration_hour = workload["EstimatedDuration_min"].astype(float) / 60.0
    flexible = workload[
        workload["DelaySensitivity"].isin(["Medium", "Low"])
        & (workload["ArrivalHour"] >= window_start)
        & (workload["ArrivalHour"] + duration_hour <= window_end)
    ].sort_values(["TaskID"], kind="stable")
    selected: list[tuple[pd.Series, list[ScheduleOption]]] = []
    for _, row in flexible.iterrows():
        options = candidate_options(
            row, context, max_options=3, start_floor=window_start, finish_ceiling=window_end
        )
        if len(options) == 3 and any(option.region != str(row["SourceRegion"]) or option.start != int(row["ArrivalHour"]) for option in options[1:]):
            selected.append((row, options))
        if len(selected) >= sample_size:
            break
    if len(selected) < sample_size:
        raise RuntimeError(f"仅找到 {len(selected)} 条具有三个可行候选的弹性任务，无法构造样本")
    return selected


def _evaluate_choice(
    selected: list[tuple[pd.Series, list[ScheduleOption]]],
    choice: tuple[int, ...],
    base_gpu: np.ndarray,
    base_ai: np.ndarray,
    context: Q2Context,
    window: slice,
) -> dict[str, object]:
    gpu = base_gpu.copy()
    ai = base_ai.copy()
    rows: list[pd.Series] = []
    options: list[ScheduleOption] = []
    for (row, candidates), option_index in zip(selected, choice):
        base_option = source_option(row, context)
        add_option_load(gpu, ai, row, base_option, context, sign=-1.0)
        option = candidates[option_index]
        add_option_load(gpu, ai, row, option, context, sign=1.0)
        rows.append(row)
        options.append(option)
    capacity = capacity_audit(gpu, ai, context, hours=window)
    energy = evaluate_energy(ai, context)
    service = service_metrics(rows, options, context)
    return {"gpu": gpu, "ai": ai, "capacity": capacity, "energy": energy, "service": service, "options": options}


def _row_for_result(label: str, result: dict[str, object], baseline: dict[str, object]) -> dict[str, object]:
    energy = result["energy"]
    capacity = result["capacity"]
    service = result["service"]
    base_energy = baseline["energy"]
    return {
        "Scenario": label,
        "Cost_CNY": energy["cost"],
        "Carbon_tCO2": energy["carbon"],
        "RenewableUtilization": energy["renewable_utilization"],
        "CostChange_CNY": energy["cost"] - base_energy["cost"],
        "CarbonChange_tCO2": energy["carbon"] - base_energy["carbon"],
        "RenewableUtilizationChange": energy["renewable_utilization"] - base_energy["renewable_utilization"],
        "D_H": service["D_H"],
        "D_M": service["D_M"],
        "D_L": service["D_L"],
        "Wait_M_hour": service["Wait_M"],
        "Wait_L_hour": service["Wait_L"],
        "MigrationCount": service["MigrationCount"],
        "MaxGPUExcess": capacity["gpu_excess"],
        "MaxITExcess_MW": capacity["it_excess"],
        "MaxFacilityExcess_MW": capacity["facility_excess"],
        "MaxEnergyResidual_MW": float(np.max(np.abs(energy["energy_residual"]))),
        "EnergyNonnegative": energy["nonnegative"],
    }


def run(data_dir: Path, sample_size: int = 6, window_start: int = 0, window_hours: int = 24) -> dict[str, object]:
    for directory in (PROCESSED_DIR, TABLE_DIR, AUDIT_DIR):
        directory.mkdir(parents=True, exist_ok=True)
    data = read_inputs(data_dir)
    validation = validate_q2_inputs(data)
    context = build_context(data)
    workload = data["workload"].copy()
    base_gpu, base_ai = reconstruct_source_baseline(workload, context)
    official_baseline = data["region_time"].loc[
        (data["region_time"]["Hour"] >= 0) & (data["region_time"]["Hour"] < HORIZON)
    ]
    rebuilt_error = float(np.max(np.abs(
        base_ai - official_baseline.pivot(index="Region", columns="Hour", values="Baseline_AI_IT_Load_MW")
        .reindex(index=context.regions, columns=range(HORIZON)).to_numpy(dtype=float)
    )))
    if rebuilt_error > 1e-5:
        raise RuntimeError(f"任务轨迹无法复现附件基准AI负荷，最大误差={rebuilt_error}")

    window_end = window_start + window_hours
    if not (0 <= window_start < window_end <= HORIZON):
        raise ValueError("验证窗口必须位于 0--2406 小时内")
    window = slice(window_start, window_end)
    selected = _select_sample(workload, context, sample_size, window_start, window_end)
    baseline = _evaluate_choice(selected, tuple(0 for _ in selected), base_gpu, base_ai, context, window)
    base_energy = baseline["energy"]
    if not baseline["capacity"]["feasible"] or not baseline["energy"]["nonnegative"]:
        raise RuntimeError("官方基准在问题二的容量或边际结算审计中不满足可行性")

    feasible_results: list[tuple[tuple[int, ...], dict[str, object]]] = []
    for choice in itertools.product(range(3), repeat=len(selected)):
        result = _evaluate_choice(selected, choice, base_gpu, base_ai, context, window)
        energy = result["energy"]
        if not result["capacity"]["feasible"] or not energy["nonnegative"]:
            continue
        if energy["cost"] > base_energy["cost"] + TOL:
            continue
        if energy["renewable_utilization"] < base_energy["renewable_utilization"] - TOL:
            continue
        feasible_results.append((choice, result))
    if not feasible_results:
        raise RuntimeError("缩小实例中没有满足成本/新能源基准守护的可行方案")

    # 碳优先；同碳时按高、中、低敏感时延和等待时间打破平局。
    best_choice, best = min(
        feasible_results,
        key=lambda item: (
            item[1]["energy"]["carbon"], item[1]["service"]["D_H"], item[1]["service"]["D_M"],
            item[1]["service"]["Wait_M"], item[1]["service"]["D_L"], item[1]["service"]["Wait_L"],
        ),
    )

    candidate_rows: list[dict[str, object]] = []
    schedule_rows: list[dict[str, object]] = []
    for sample_order, ((row, options), selected_index) in enumerate(zip(selected, best_choice), start=1):
        for option_index, option in enumerate(options):
            candidate_rows.append({
                "SampleOrder": sample_order, "TaskID": row["TaskID"], "TaskType": row["TaskType"],
                "DelaySensitivity": row["DelaySensitivity"], "SourceRegion": row["SourceRegion"],
                "CandidateIndex": option_index, "ExecuteRegion": option.region, "StartHour": option.start,
                "Latency_ms": option.latency_ms, "WaitHour": option.start - float(row["ArrivalHour"]),
                "SelectedByExactEnumeration": option_index == selected_index,
            })
        chosen = options[selected_index]
        schedule_rows.append({
            "SampleOrder": sample_order, "TaskID": row["TaskID"], "TaskType": row["TaskType"],
            "DelaySensitivity": row["DelaySensitivity"], "SourceRegion": row["SourceRegion"],
            "ExecuteRegion": chosen.region, "ArrivalHour": row["ArrivalHour"], "StartHour": chosen.start,
            "FinishHour": chosen.start + float(row["EstimatedDuration_min"]) / 60.0,
            "LatestFinishHour": row["LatestFinishHour"], "Latency_ms": chosen.latency_ms,
            "MaxLatency_ms": row["MaxLatency_ms"], "WaitHour": chosen.start - float(row["ArrivalHour"]),
            "Migrated": chosen.region != str(row["SourceRegion"]),
        })
    candidate_frame = pd.DataFrame(candidate_rows)
    schedule_frame = pd.DataFrame(schedule_rows)
    comparison = pd.DataFrame([
        _row_for_result("Official-baseline-schedule", baseline, baseline),
        _row_for_result("Exact-small-instance-best", best, baseline),
    ])
    audit = {
        "official_q2_input_files": validation["official_q2_input_files"],
        "sample_size": sample_size,
        "capacity_validation_window_hours": [window_start, window_end - 1],
        "candidate_count_per_task": 3,
        "enumerated_combinations": int(3 ** sample_size),
        "feasible_combinations_after_baseline_guards": len(feasible_results),
        "selected_choice_indices": list(best_choice),
        "source_arrival_baseline_ai_max_abs_error_mw": rebuilt_error,
        "baseline_cost_cny": base_energy["cost"],
        "baseline_carbon_tco2": base_energy["carbon"],
        "baseline_renewable_utilization": base_energy["renewable_utilization"],
        "best_cost_cny": best["energy"]["cost"],
        "best_carbon_tco2": best["energy"]["carbon"],
        "best_renewable_utilization": best["energy"]["renewable_utilization"],
        "best_capacity_audit": best["capacity"],
        "best_max_energy_residual_mw": float(np.max(np.abs(best["energy"]["energy_residual"]))),
        "scope_boundary": "这是固定候选集、指定连续窗口上的精确枚举验证，不是全量50000任务的全局最优证明；全时域容量需由后续正式调度统一满足。",
    }
    candidate_frame.to_csv(PROCESSED_DIR / "q2_small_exact_candidates.csv", index=False, encoding="utf-8-sig")
    schedule_frame.to_csv(PROCESSED_DIR / "q2_small_exact_schedule.csv", index=False, encoding="utf-8-sig")
    comparison.to_csv(TABLE_DIR / "q2_small_exact_comparison.csv", index=False, encoding="utf-8-sig")
    with (AUDIT_DIR / "q2_small_exact_validation.json").open("w", encoding="utf-8") as handle:
        json.dump(audit, handle, ensure_ascii=False, indent=2)
    return audit


def main() -> None:
    parser = argparse.ArgumentParser(description="问题二小样本精确候选枚举验证")
    parser.add_argument("--data-dir", type=Path, default=DEFAULT_DATA_DIR)
    parser.add_argument("--sample-size", type=int, default=6)
    parser.add_argument("--window-start", type=int, default=0)
    parser.add_argument("--window-hours", type=int, default=24)
    args = parser.parse_args()
    audit = run(args.data_dir, args.sample_size, args.window_start, args.window_hours)
    print(json.dumps(audit, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
