"""问题二全量碳感知局部改进策略。

流程为：先构造严格容量可行的全量调度，再只对批量推理和训练任务进行有限
候选重排。每一次接受的移动均即时复核 GPU/IT/设施功率，以及相对于附件
能源基准的成本和新能源守护条件。因此它是可复现近似算法，而非全局最优声明。
"""

from __future__ import annotations

import argparse
import json
from collections import defaultdict
from pathlib import Path

import numpy as np
import pandas as pd

from q1_delay_sensitive_dispatch import DelaySensitiveReplayScheduler
from q2_carbon_scheduler import (
    Q2Context, ScheduleOption, add_option_load, build_context, candidate_options,
    capacity_audit, evaluate_energy, service_metrics, task_overlaps,
)
from run_q1_feasibility import DEFAULT_DATA_DIR, PROJECT_ROOT, read_inputs
from run_q2_data_audit import validate_q2_inputs


PROCESSED_DIR = PROJECT_ROOT / "05_data_processed" / "q2_full_heuristic"
TABLE_DIR = PROJECT_ROOT / "07_tables" / "q2_full_heuristic"
AUDIT_DIR = PROJECT_ROOT / "09_audit"
TOL = 1e-7


def cell_settlement(ai_value: float, r: int, h: int, context: Q2Context) -> tuple[float, float, float, float]:
    """给出单个区域--小时的购电、直接新能源、成本和碳排。"""
    facility = context.pue[r] * (context.non_ai[r, h] + ai_value)
    delta = facility - context.total_facility_base[r, h]
    positive, negative = max(delta, 0.0), max(-delta, 0.0)
    alpha = min(positive, context.curtailment_base[r, h])
    grid_load_base = context.grid_purchase_base[r, h] - context.grid_charge_base[r, h]
    if grid_load_base < -TOL:
        raise ValueError("附件出现 GridCharge 大于 GridPurchase，无法拆分供负荷购电")
    beta = min(negative, max(grid_load_base, 0.0))
    gamma = negative - beta
    used = context.used_renewable_base[r, h] + alpha - gamma
    grid = context.grid_purchase_base[r, h] + positive - alpha - beta
    cost = grid * context.price[r, h] - context.grid_sell_base[r, h] * context.sell_price[r, h]
    carbon = grid * context.carbon_intensity[r, h]
    return grid, used, cost, carbon


def move_delta(
    row: pd.Series, old: ScheduleOption, new: ScheduleOption,
    gpu: np.ndarray, ai: np.ndarray, context: Q2Context,
) -> tuple[bool, dict[str, float], dict[tuple[int, int], tuple[float, float]]]:
    """在不修改状态下评价单任务移动；返回容量/能源非负性是否可行。"""
    changes: dict[tuple[int, int], list[float]] = defaultdict(lambda: [0.0, 0.0])
    task_gpu = float(row["GPU_Demand"])
    task_power = context.power_by_type[str(row["TaskType"])]
    for option, sign in ((old, -1.0), (new, 1.0)):
        rid = context.region_index[option.region]
        for hour, overlap in task_overlaps(row, option.start):
            changes[(rid, hour)][0] += sign * task_gpu * overlap
            changes[(rid, hour)][1] += sign * task_gpu * task_power * overlap
    d_cost = d_carbon = d_renewable = 0.0
    checked: dict[tuple[int, int], tuple[float, float]] = {}
    for (rid, hour), (d_gpu, d_ai) in changes.items():
        if abs(d_gpu) <= TOL and abs(d_ai) <= TOL:
            continue
        new_gpu, new_ai = gpu[rid, hour] + d_gpu, ai[rid, hour] + d_ai
        new_it = context.non_ai[rid, hour] + new_ai
        if (
            new_gpu > context.max_gpu[rid] + TOL
            or new_it > context.max_it[rid] + TOL
            or context.pue[rid] * new_it > context.max_facility[rid] + TOL
            or new_gpu < -TOL or new_ai < -TOL
        ):
            return False, {}, {}
        _, old_used, old_cost, old_carbon = cell_settlement(ai[rid, hour], rid, hour, context)
        new_grid, new_used, new_cost, new_carbon = cell_settlement(new_ai, rid, hour, context)
        if new_grid < -TOL or new_used < -TOL:
            return False, {}, {}
        d_cost += new_cost - old_cost
        d_carbon += new_carbon - old_carbon
        d_renewable += new_used - old_used
        checked[(rid, hour)] = (d_gpu, d_ai)
    return True, {"cost": d_cost, "carbon": d_carbon, "renewable": d_renewable}, checked


def build_initial_state(data: dict[str, pd.DataFrame]) -> tuple[DelaySensitiveReplayScheduler, dict[int, object]]:
    scheduler = DelaySensitiveReplayScheduler(
        data, data["workload"], load_shift_low=False, solution_phase="Q2CapacityFeasibleBaseline"
    )
    placements, failures = scheduler.run()
    if not failures.empty:
        raise RuntimeError(f"全量容量可行起点构造失败任务数={len(failures)}")
    return scheduler, placements


def load_schedule_state(
    schedule_path: Path, data: dict[str, pd.DataFrame], context: Q2Context,
) -> tuple[np.ndarray, np.ndarray, dict[int, ScheduleOption]]:
    """从已审计的全量调度表恢复状态，用于以严格主方案为锚点的情景重优化。"""
    schedule = pd.read_csv(schedule_path)
    workload = data["workload"].set_index("TaskID", drop=False)
    if len(schedule) != len(workload) or schedule["TaskID"].duplicated().any():
        raise ValueError("初始调度表不满足一任务一安排")
    gpu = np.zeros((len(context.regions), 2406), dtype=float)
    ai = np.zeros_like(gpu)
    options: dict[int, ScheduleOption] = {}
    for item in schedule.itertuples(index=False):
        task_id = int(item.TaskID)
        row = workload.loc[task_id]
        option = ScheduleOption(str(item.ExecuteRegion), int(item.StartHour), float(item.Latency_ms))
        add_option_load(gpu, ai, row, option, context)
        options[task_id] = option
    if not capacity_audit(gpu, ai, context)["feasible"]:
        raise ValueError("初始调度表未满足容量约束")
    return gpu, ai, options


def run(
    data_dir: Path, max_options: int = 4, cost_epsilon: float = 0.0, renewable_loss_epsilon: float = 0.0,
    initial_schedule: Path | None = None, cost_cap: float | None = None,
    renewable_floor: float | None = None, local_passes: int = 1, output_label: str = "CarbonAwareLocalImprovement",
) -> dict[str, object]:
    if cost_epsilon < 0 or renewable_loss_epsilon < 0 or local_passes < 1:
        raise ValueError("epsilon 参数必须非负")
    for directory in (PROCESSED_DIR, TABLE_DIR, AUDIT_DIR):
        directory.mkdir(parents=True, exist_ok=True)
    data = read_inputs(data_dir)
    validation = validate_q2_inputs(data)
    context = build_context(data)
    scheduler, placements = build_initial_state(data)
    reference_ai = data["region_time"].loc[
        (data["region_time"]["Hour"] >= 0) & (data["region_time"]["Hour"] < 2406)
    ].pivot(index="Region", columns="Hour", values="Baseline_AI_IT_Load_MW").reindex(
        index=context.regions, columns=range(2406)
    ).to_numpy(dtype=float)
    reference = evaluate_energy(reference_ai, context)
    if initial_schedule is None:
        gpu, ai = scheduler.gpu_occ.copy(), scheduler.ai_load.copy()
        current_options = {
            int(task_id): ScheduleOption(placement.region, int(placement.start), float(placement.latency))
            for task_id, placement in placements.items()
        }
    else:
        gpu, ai, current_options = load_schedule_state(initial_schedule, data, context)
    initial = evaluate_energy(ai, context)
    denominator = float(np.sum(context.available_renewable))
    current_cost, current_carbon = initial["cost"], initial["carbon"]
    current_renewable = initial["renewable_utilization"] * denominator
    reference_renewable = reference["renewable_utilization"] * denominator
    active_cost_cap = (1.0 + cost_epsilon) * reference["cost"] if cost_cap is None else float(cost_cap)
    active_renewable_floor = (
        reference["renewable_utilization"] - renewable_loss_epsilon if renewable_floor is None else float(renewable_floor)
    )
    if current_cost > active_cost_cap + TOL or initial["renewable_utilization"] < active_renewable_floor - TOL:
        raise ValueError("初始调度未满足情景成本/新能源约束，不能作为该情景锚点")
    rows = data["workload"].set_index("TaskID", drop=False)
    accepted = 0
    considered = 0
    accepted_by_pass: list[int] = []
    # 保护实时任务的已有即时响应；Medium/Low 在严格 SLA、截止期下做碳改进。
    flexible = data["workload"].loc[
        data["workload"]["DelaySensitivity"].isin(["Medium", "Low"])
    ].sort_values(["DelaySensitivity", "ArrivalHour", "TaskID"], kind="stable")
    for pass_index in range(local_passes):
        accepted_before_pass = accepted
        pass_tasks = flexible if pass_index % 2 == 0 else flexible.iloc[::-1]
        for _, row in pass_tasks.iterrows():
            task_id = int(row["TaskID"])
            old = current_options[task_id]
            candidates = candidate_options(row, context, max_options=max_options)
            if old not in candidates:
                candidates.append(old)
            best: tuple[tuple[float, float, float, float], ScheduleOption, dict[str, float], dict[tuple[int, int], tuple[float, float]]] | None = None
            for candidate in candidates:
                if candidate == old:
                    continue
                considered += 1
                feasible, delta, changes = move_delta(row, old, candidate, gpu, ai, context)
                if not feasible or delta["carbon"] >= -TOL:
                    continue
                if current_cost + delta["cost"] > active_cost_cap + TOL:
                    continue
                if current_renewable + delta["renewable"] < active_renewable_floor * denominator - TOL:
                    continue
                key = (delta["carbon"], delta["cost"], -delta["renewable"], candidate.latency_ms)
                if best is None or key < best[0]:
                    best = (key, candidate, delta, changes)
            if best is not None:
                _, candidate, delta, changes = best
                for (rid, hour), (d_gpu, d_ai) in changes.items():
                    gpu[rid, hour] += d_gpu
                    ai[rid, hour] += d_ai
                current_options[task_id] = candidate
                current_cost += delta["cost"]
                current_carbon += delta["carbon"]
                current_renewable += delta["renewable"]
                accepted += 1
        accepted_by_pass.append(accepted - accepted_before_pass)
        if accepted_by_pass[-1] == 0:
            break

    final = evaluate_energy(ai, context)
    capacity = capacity_audit(gpu, ai, context)
    schedule_rows: list[dict[str, object]] = []
    service_rows: list[pd.Series] = []
    service_options: list[ScheduleOption] = []
    for task_id, row in rows.sort_index().iterrows():
        option = current_options[int(task_id)]
        service_rows.append(row)
        service_options.append(option)
        schedule_rows.append({
            "TaskID": task_id, "TaskType": row["TaskType"], "DelaySensitivity": row["DelaySensitivity"],
            "SourceRegion": row["SourceRegion"], "ExecuteRegion": option.region,
            "ArrivalHour": row["ArrivalHour"], "StartHour": option.start,
            "FinishHour": option.start + float(row["EstimatedDuration_min"]) / 60.0,
            "LatestFinishHour": row["LatestFinishHour"], "Latency_ms": option.latency_ms,
            "MaxLatency_ms": row["MaxLatency_ms"], "WaitHour": option.start - float(row["ArrivalHour"]),
            "Migrated": option.region != str(row["SourceRegion"]),
            "ScheduleStage": output_label,
        })
    service = service_metrics(service_rows, service_options, context)
    summary = pd.DataFrame([{
        "Scenario": "Official_source-arrival_energy_reference", "Cost_CNY": reference["cost"],
        "Carbon_tCO2": reference["carbon"], "RenewableUtilization": reference["renewable_utilization"],
    }, {
        "Scenario": "Capacity_feasible_initial", "Cost_CNY": initial["cost"],
        "Carbon_tCO2": initial["carbon"], "RenewableUtilization": initial["renewable_utilization"],
    }, {
        "Scenario": "Carbon_aware_full_heuristic", "Cost_CNY": final["cost"],
        "Carbon_tCO2": final["carbon"], "RenewableUtilization": final["renewable_utilization"],
        "D_H": service["D_H"], "D_M": service["D_M"], "D_L": service["D_L"],
        "Wait_M_hour": service["Wait_M"], "Wait_L_hour": service["Wait_L"],
        "MigrationCount": service["MigrationCount"], "MaxGPUExcess": capacity["gpu_excess"],
        "MaxITExcess_MW": capacity["it_excess"], "MaxFacilityExcess_MW": capacity["facility_excess"],
        "MaxEnergyResidual_MW": float(np.max(np.abs(final["energy_residual"]))),
    }])
    pd.DataFrame(schedule_rows).to_csv(PROCESSED_DIR / "q2_full_heuristic_schedule.csv", index=False, encoding="utf-8-sig")
    summary.to_csv(TABLE_DIR / "q2_full_heuristic_summary.csv", index=False, encoding="utf-8-sig")
    audit = {
        "official_q2_input_files": validation["official_q2_input_files"],
        "scheduled_tasks": len(schedule_rows), "candidate_options_per_flexible_task_at_most": max_options,
        "considered_moves": considered, "accepted_carbon_improving_moves": accepted,
        "cost_epsilon": cost_epsilon, "renewable_loss_epsilon": renewable_loss_epsilon,
        "cost_cap_cny": active_cost_cap, "renewable_floor": active_renewable_floor,
        "initial_schedule": str(initial_schedule) if initial_schedule else "capacity_feasible_chronological_baseline",
        "local_passes_requested": local_passes, "accepted_moves_by_pass": accepted_by_pass,
        "cost_guard_pass": bool(final["cost"] <= active_cost_cap + TOL),
        "renewable_guard_pass": bool(final["renewable_utilization"] + TOL >= active_renewable_floor),
        "capacity_audit": capacity, "energy_nonnegative": final["nonnegative"],
        "max_energy_residual_mw": float(np.max(np.abs(final["energy_residual"]))),
        "scope_boundary": "全量结果为有限候选、双向局部改进的可复现近似方案；不宣称全局碳最优。",
    }
    with (AUDIT_DIR / "q2_full_heuristic_audit.json").open("w", encoding="utf-8") as handle:
        json.dump(audit, handle, ensure_ascii=False, indent=2)
    return audit


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="问题二全量碳感知近似调度")
    parser.add_argument("--data-dir", type=Path, default=DEFAULT_DATA_DIR)
    parser.add_argument("--max-options", type=int, default=4)
    parser.add_argument("--cost-epsilon", type=float, default=0.0)
    parser.add_argument("--renewable-loss-epsilon", type=float, default=0.0)
    parser.add_argument("--initial-schedule", type=Path, default=None)
    parser.add_argument("--cost-cap", type=float, default=None)
    parser.add_argument("--renewable-floor", type=float, default=None)
    parser.add_argument("--local-passes", type=int, default=1)
    args = parser.parse_args()
    print(json.dumps(run(
        args.data_dir, args.max_options, args.cost_epsilon, args.renewable_loss_epsilon,
        args.initial_schedule, args.cost_cap, args.renewable_floor, args.local_passes,
    ), ensure_ascii=False, indent=2))
