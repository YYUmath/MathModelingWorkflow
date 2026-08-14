"""问题二 epsilon 前沿的随机化大邻域搜索（LNS）。

与单任务贪心不同，本脚本每次暂时移除一组 Medium/Low 任务，再以随机化
低碳候选重建；仅当完整方案满足该 epsilon 情景的成本、新能源、容量、SLA
和完成时限约束时，才将其纳入非支配档案。它用于寻找近似前沿，不声称全局最优。
"""

from __future__ import annotations

import argparse
import json
import math
from collections import defaultdict
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.font_manager as fm
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from q2_carbon_scheduler import (
    Q2Context, ScheduleOption, add_option_load, build_context, candidate_options,
    capacity_audit, evaluate_energy, task_overlaps,
)
from run_q1_feasibility import DEFAULT_DATA_DIR, PROJECT_ROOT, read_inputs
from run_q2_data_audit import validate_q2_inputs
from run_q2_full_carbon_heuristic import TOL, cell_settlement, load_schedule_state


HEURISTIC_DIR = PROJECT_ROOT / "05_data_processed" / "q2_full_heuristic"
HEURISTIC_TABLE_DIR = PROJECT_ROOT / "07_tables" / "q2_full_heuristic"
SCHEDULE = HEURISTIC_DIR / "q2_full_heuristic_schedule.csv"
SUMMARY = HEURISTIC_TABLE_DIR / "q2_full_heuristic_summary.csv"
TABLE_DIR = PROJECT_ROOT / "07_tables" / "q2_formal"
FIGURE_DIR = PROJECT_ROOT / "06_figures" / "q2"
AUDIT_DIR = PROJECT_ROOT / "09_audit"

# 上限由严格方案与官方守护边界的间距决定：最后一个成本情景接近 C0，
# 最后一个新能源情景接近 eta0，而非只在过窄的人为区间内扫描。
COST_EPS = [0.0, 0.030, 0.080, 0.120]
RENEWABLE_LOSS = [0.0, 0.010, 0.025, 0.038]


def configure_plotting() -> None:
    font_path = Path(r"C:\Windows\Fonts\msyh.ttc")
    if font_path.exists():
        fm.fontManager.addfont(str(font_path))
        plt.rcParams["font.sans-serif"] = [fm.FontProperties(fname=str(font_path)).get_name(), "DejaVu Sans"]
    plt.rcParams.update({"axes.unicode_minus": False, "figure.dpi": 130, "savefig.dpi": 300})


def insertion_delta(
    row: pd.Series, option: ScheduleOption, gpu: np.ndarray, ai: np.ndarray, context: Q2Context,
) -> tuple[bool, dict[str, float], dict[tuple[int, int], tuple[float, float]]]:
    """在任务已被移除的状态中，评估一次重新插入。"""
    rid = context.region_index[option.region]
    task_gpu = float(row["GPU_Demand"])
    task_power = context.power_by_type[str(row["TaskType"])]
    changes: dict[tuple[int, int], tuple[float, float]] = {}
    d_cost = d_carbon = d_renewable = 0.0
    for hour, overlap in task_overlaps(row, option.start):
        d_gpu, d_ai = task_gpu * overlap, task_gpu * task_power * overlap
        new_gpu, new_ai = gpu[rid, hour] + d_gpu, ai[rid, hour] + d_ai
        if (
            new_gpu > context.max_gpu[rid] + TOL
            or context.non_ai[rid, hour] + new_ai > context.max_it[rid] + TOL
            or context.pue[rid] * (context.non_ai[rid, hour] + new_ai) > context.max_facility[rid] + TOL
        ):
            return False, {}, {}
        _, old_used, old_cost, old_carbon = cell_settlement(ai[rid, hour], rid, hour, context)
        new_grid, new_used, new_cost, new_carbon = cell_settlement(new_ai, rid, hour, context)
        if new_grid < -TOL or new_used < -TOL:
            return False, {}, {}
        d_cost += new_cost - old_cost
        d_carbon += new_carbon - old_carbon
        d_renewable += new_used - old_used
        changes[(rid, hour)] = (d_gpu, d_ai)
    return True, {"cost": d_cost, "carbon": d_carbon, "renewable": d_renewable}, changes


def apply_changes(gpu: np.ndarray, ai: np.ndarray, changes: dict[tuple[int, int], tuple[float, float]]) -> None:
    for (rid, hour), (d_gpu, d_ai) in changes.items():
        gpu[rid, hour] += d_gpu
        ai[rid, hour] += d_ai


def dominates(a: dict[str, float], b: dict[str, float]) -> bool:
    """成本、碳排越小越好，新能源利用率越大越好。"""
    no_worse = a["cost"] <= b["cost"] + TOL and a["carbon"] <= b["carbon"] + TOL and a["eta"] >= b["eta"] - TOL
    strictly_better = a["cost"] < b["cost"] - TOL or a["carbon"] < b["carbon"] - TOL or a["eta"] > b["eta"] + TOL
    return bool(no_worse and strictly_better)


def update_archive(archive: list[dict[str, float]], candidate: dict[str, float]) -> list[dict[str, float]]:
    if any(dominates(item, candidate) or (
        abs(item["cost"] - candidate["cost"]) <= TOL and abs(item["carbon"] - candidate["carbon"]) <= TOL
        and abs(item["eta"] - candidate["eta"]) <= TOL
    ) for item in archive):
        return archive
    return [item for item in archive if not dominates(candidate, item)] + [candidate]


def candidate_pool(row: pd.Series, context: Q2Context, old: ScheduleOption, pool_size: int) -> list[ScheduleOption]:
    """构造碳、成本、新能源三类均覆盖的多目标候选池，避免低碳预筛选锁死搜索。"""
    source = str(row["SourceRegion"])
    max_latency = float(row["MaxLatency_ms"])
    duration = float(row["EstimatedDuration_min"]) / 60.0
    lower = int(math.ceil(max(float(row["ArrivalHour"]), float(row["EarliestStartHour"])) - TOL))
    upper = int(math.floor(min(float(row["LatestFinishHour"]), 2406.0) - duration + TOL))
    starts = sorted(set(np.linspace(lower, upper, num=min(11, upper - lower + 1), dtype=int).tolist() + [lower, upper, old.start]))
    power = context.power_by_type[str(row["TaskType"])] * float(row["GPU_Demand"])
    scored: list[tuple[float, float, float, int, str, ScheduleOption]] = []
    for region in context.regions:
        latency = context.latency[(source, region)]
        if latency > max_latency + TOL:
            continue
        rid = context.region_index[region]
        for start in starts:
            option = ScheduleOption(region, int(start), latency)
            carbon = cost = renewable_potential = 0.0
            for hour, overlap in task_overlaps(row, option.start):
                facility_power = context.pue[rid] * power * overlap
                grid_share = max(0.0, 1.0 - context.curtailment_base[rid, hour] / max(facility_power, TOL))
                carbon += facility_power * context.carbon_intensity[rid, hour] * grid_share
                cost += facility_power * context.price[rid, hour] * grid_share
                renewable_potential += min(facility_power, context.curtailment_base[rid, hour])
            scored.append((carbon, cost, renewable_potential, int(start), region, option))
    selected: list[ScheduleOption] = [old]
    per_view = max(1, pool_size // 4)
    for ordered in (
        sorted(scored, key=lambda item: (item[0], item[1])),
        sorted(scored, key=lambda item: (item[1], item[0])),
        sorted(scored, key=lambda item: (-item[2], item[0])),
        sorted(scored, key=lambda item: (item[3], item[0])),
    ):
        for *_, option in ordered[:per_view]:
            if option not in selected:
                selected.append(option)
            if len(selected) >= pool_size:
                return selected
    for *_, option in sorted(scored, key=lambda item: item[0]):
        if option not in selected:
            selected.append(option)
        if len(selected) >= pool_size:
            break
    return selected


def destroy_and_repair(
    task_ids: np.ndarray, rows: pd.DataFrame, options: dict[int, ScheduleOption], gpu: np.ndarray, ai: np.ndarray,
    context: Q2Context, pools: dict[int, list[ScheduleOption]], rng: np.random.Generator, exploration_width: int,
    repair_mode: str,
) -> tuple[dict[int, ScheduleOption], np.ndarray, np.ndarray] | None:
    """成组移除，再以随机化低碳候选逐一重建；失败时返回 None。"""
    trial_gpu, trial_ai, trial_options = gpu.copy(), ai.copy(), options.copy()
    chosen_rows = [rows.loc[int(task_id)] for task_id in task_ids]
    for row in chosen_rows:
        add_option_load(trial_gpu, trial_ai, row, trial_options[int(row["TaskID"])], context, sign=-1.0)

    # 先安排需求大、持续时间长的任务，减少后续容量卡死。
    chosen_rows.sort(key=lambda row: float(row["GPU_Demand"]) * float(row["EstimatedDuration_min"]), reverse=True)
    for row in chosen_rows:
        task_id = int(row["TaskID"])
        ranked: list[tuple[float, ScheduleOption, dict[tuple[int, int], tuple[float, float]]]] = []
        for option in pools[task_id]:
            feasible, delta, changes = insertion_delta(row, option, trial_gpu, trial_ai, context)
            if feasible:
                if repair_mode == "carbon":
                    score = delta["carbon"]
                elif repair_mode == "cost":
                    score = delta["cost"]
                elif repair_mode == "renewable":
                    score = -delta["renewable"]
                else:
                    score = float(rng.random())
                ranked.append((score, option, changes))
        if not ranked:
            return None
        ranked.sort(key=lambda item: item[0])
        width = min(exploration_width, len(ranked))
        # 前 width 个相应目标的可行候选中随机取一个，避免固定贪心轨迹。
        _, option, changes = ranked[int(rng.integers(width))]
        apply_changes(trial_gpu, trial_ai, changes)
        trial_options[task_id] = option
    return trial_options, trial_gpu, trial_ai


def solve_scenario(
    label: str, family: str, epsilon: float, cost_cap: float, renewable_floor: float,
    rows: pd.DataFrame, flexible_ids: np.ndarray, start_options: dict[int, ScheduleOption],
    start_gpu: np.ndarray, start_ai: np.ndarray, context: Q2Context, pools: dict[int, list[ScheduleOption]],
    denominator: float, iterations: int, batch_size: int, exploration_width: int, seed: int,
) -> tuple[dict[str, object], list[dict[str, float]], list[dict[str, object]]]:
    rng = np.random.default_rng(seed)
    options, gpu, ai = start_options.copy(), start_gpu.copy(), start_ai.copy()
    initial = evaluate_energy(ai, context)
    current = {"cost": float(initial["cost"]), "carbon": float(initial["carbon"]), "eta": float(initial["renewable_utilization"])}
    if current["cost"] > cost_cap + TOL or current["eta"] < renewable_floor - TOL:
        raise ValueError(f"{label} 的初始严格方案不满足 epsilon 约束")
    best = current.copy()
    archive: list[dict[str, float]] = [current.copy()]
    feasible_samples: list[dict[str, object]] = []
    accepted = feasible_proposals = 0
    temperature0 = max(1.0, 0.001 * current["carbon"])

    for step in range(iterations):
        chosen = rng.choice(flexible_ids, size=min(batch_size, len(flexible_ids)), replace=False)
        repair_mode = str(rng.choice(["carbon", "cost", "renewable", "diverse"]))
        rebuilt = destroy_and_repair(chosen, rows, options, gpu, ai, context, pools, rng, exploration_width, repair_mode)
        if rebuilt is None:
            continue
        trial_options, trial_gpu, trial_ai = rebuilt
        energy = evaluate_energy(trial_ai, context)
        trial = {"cost": float(energy["cost"]), "carbon": float(energy["carbon"]), "eta": float(energy["renewable_utilization"])}
        if (
            not bool(energy["nonnegative"])
            or trial["cost"] > cost_cap + TOL
            or trial["eta"] < renewable_floor - TOL
            or not bool(capacity_audit(trial_gpu, trial_ai, context)["feasible"])
        ):
            continue
        feasible_proposals += 1
        feasible_samples.append({
            "FrontierFamily": family, "Scenario": label, "Epsilon": epsilon, "Iteration": step + 1,
            "RepairMode": repair_mode, "Cost_CNY": trial["cost"], "Carbon_tCO2": trial["carbon"],
            "RenewableUtilization": trial["eta"], "CostCap_CNY": cost_cap, "RenewableFloor": renewable_floor,
            "CarbonChangeFromStrict_tCO2": trial["carbon"] - best["carbon"],
        })
        archive = update_archive(archive, trial)
        temperature = temperature0 * (1.0 - step / max(iterations, 1)) ** 2 + 1.0
        delta_carbon = trial["carbon"] - current["carbon"]
        if delta_carbon <= -TOL or rng.random() < np.exp(-max(delta_carbon, 0.0) / temperature):
            options, gpu, ai, current = trial_options, trial_gpu, trial_ai, trial
            accepted += 1
        if trial["carbon"] < best["carbon"] - TOL:
            best = trial.copy()
            best_options, best_gpu, best_ai = trial_options.copy(), trial_gpu.copy(), trial_ai.copy()

    # 严格主方案可能仍是最优观察值，故用其状态初始化回退变量。
    if "best_options" not in locals():
        best_options, best_gpu, best_ai = start_options, start_gpu, start_ai
    final_energy = evaluate_energy(best_ai, context)
    final_capacity = capacity_audit(best_gpu, best_ai, context)
    result = {
        "FrontierFamily": family, "Scenario": label, "Epsilon": epsilon,
        "Cost_CNY": float(final_energy["cost"]), "Carbon_tCO2": float(final_energy["carbon"]),
        "RenewableUtilization": float(final_energy["renewable_utilization"]),
        "CostCap_CNY": cost_cap, "RenewableFloor": renewable_floor,
        "FeasibleProposals": feasible_proposals, "AcceptedProposals": accepted,
        "ArchiveSize": len(archive), "CapacityPass": bool(final_capacity["feasible"]),
        "EnergyPass": bool(final_energy["nonnegative"]),
    }
    return result, archive, feasible_samples


def make_figure(frontier: pd.DataFrame, cloud: pd.DataFrame, figure: Path) -> None:
    configure_plotting()
    fig, axes = plt.subplots(1, 2, figsize=(10.0, 4.0))
    cost = frontier[frontier.FrontierFamily.isin(["strict_anchor", "cost_carbon"])]
    renew = frontier[frontier.FrontierFamily.isin(["strict_anchor", "renewable_carbon"])]
    cloud_cost = cloud[cloud.FrontierFamily == "cost_carbon"]
    cloud_renew = cloud[cloud.FrontierFamily == "renewable_carbon"]
    if not cloud_cost.empty:
        axes[0].scatter(cloud_cost.Cost_CNY / 1e8, cloud_cost.Carbon_tCO2 / 1e4, color="#AAB2BD", alpha=0.6, s=18, label="可行重建方案")
    axes[0].plot(cost.Cost_CNY / 1e8, cost.Carbon_tCO2 / 1e4, marker="o", color="#276FBF")
    axes[0].set(xlabel="运行成本（亿元）", ylabel="碳排放（万 tCO2）", title="LNS 成本--碳前沿")
    if not cloud_renew.empty:
        axes[1].scatter(cloud_renew.RenewableUtilization * 100, cloud_renew.Carbon_tCO2 / 1e4, color="#AAB2BD", alpha=0.6, s=18, label="可行重建方案")
    axes[1].plot(renew.RenewableUtilization * 100, renew.Carbon_tCO2 / 1e4, marker="o", color="#2A9D8F")
    axes[1].set(xlabel="新能源利用率（%）", ylabel="碳排放（万 tCO2）", title="LNS 新能源--碳前沿")
    for ax in axes:
        ax.grid(alpha=0.2)
        if ax.get_legend_handles_labels()[0]:
            ax.legend(frameon=False, fontsize=8)
    if cost[["Cost_CNY", "Carbon_tCO2"]].drop_duplicates().shape[0] == 1:
        axes[0].annotate("30轮 LNS 后同解", (cost.Cost_CNY.iloc[0] / 1e8, cost.Carbon_tCO2.iloc[0] / 1e4),
                         xytext=(7, 7), textcoords="offset points")
    if renew[["RenewableUtilization", "Carbon_tCO2"]].drop_duplicates().shape[0] == 1:
        axes[1].annotate("30轮 LNS 后同解", (renew.RenewableUtilization.iloc[0] * 100, renew.Carbon_tCO2.iloc[0] / 1e4),
                         xytext=(7, 7), textcoords="offset points")
    fig.tight_layout()
    fig.savefig(figure, bbox_inches="tight")
    plt.close(fig)


def run(data_dir: Path, iterations: int = 30, batch_size: int = 80, pool_size: int = 20, exploration_width: int = 4, seed: int = 20260808) -> dict[str, object]:
    if min(iterations, batch_size, pool_size, exploration_width) < 1:
        raise ValueError("ALNS 参数必须为正")
    if not (SCHEDULE.exists() and SUMMARY.exists()):
        raise FileNotFoundError("请先生成严格主方案 q2_full_heuristic_schedule.csv")
    for directory in (TABLE_DIR, FIGURE_DIR, AUDIT_DIR):
        directory.mkdir(parents=True, exist_ok=True)
    data = read_inputs(data_dir)
    validation = validate_q2_inputs(data)
    context = build_context(data)
    rows = data["workload"].set_index("TaskID", drop=False)
    start_gpu, start_ai, start_options = load_schedule_state(SCHEDULE, data, context)
    summary = pd.read_csv(SUMMARY)
    strict = summary.query("Scenario == 'Carbon_aware_full_heuristic'").iloc[0]
    official = summary.query("Scenario == 'Official_source-arrival_energy_reference'").iloc[0]
    c_star, eta_star = float(strict.Cost_CNY), float(strict.RenewableUtilization)
    c0, eta0 = float(official.Cost_CNY), float(official.RenewableUtilization)
    flexible_ids = rows.loc[rows.DelaySensitivity.isin(["Medium", "Low"])].index.to_numpy(dtype=int)
    pools = {task_id: candidate_pool(rows.loc[task_id], context, start_options[task_id], pool_size) for task_id in flexible_ids}
    denominator = float(np.sum(context.available_renewable))
    records = [{
        "FrontierFamily": "strict_anchor", "Scenario": "A0_strict_anchor", "Epsilon": 0.0,
        "Cost_CNY": c_star, "Carbon_tCO2": float(strict.Carbon_tCO2), "RenewableUtilization": eta_star,
        "CostCap_CNY": c_star, "RenewableFloor": eta_star, "FeasibleProposals": 0, "AcceptedProposals": 0,
        "ArchiveSize": 1, "CapacityPass": True, "EnergyPass": True,
    }]
    archives: dict[str, list[dict[str, float]]] = {}
    cloud_rows: list[dict[str, object]] = []
    case_index = 1
    for epsilon in COST_EPS[1:]:
        result, archive, samples = solve_scenario(
            f"C{epsilon:.3f}", "cost_carbon", epsilon, (1.0 + epsilon) * c_star, eta0,
            rows, flexible_ids, start_options, start_gpu, start_ai, context, pools, denominator,
            iterations, batch_size, exploration_width, seed + case_index,
        )
        records.append(result); archives[result["Scenario"]] = archive; cloud_rows.extend(samples); case_index += 1
    for epsilon in RENEWABLE_LOSS[1:]:
        result, archive, samples = solve_scenario(
            f"R{epsilon:.3f}", "renewable_carbon", epsilon, c0, eta_star - epsilon,
            rows, flexible_ids, start_options, start_gpu, start_ai, context, pools, denominator,
            iterations, batch_size, exploration_width, seed + case_index,
        )
        records.append(result); archives[result["Scenario"]] = archive; cloud_rows.extend(samples); case_index += 1
    frontier = pd.DataFrame(records)
    frontier["CostChangeFromStrict_CNY"] = frontier.Cost_CNY - c_star
    frontier["CarbonChangeFromStrict_tCO2"] = frontier.Carbon_tCO2 - float(strict.Carbon_tCO2)
    frontier["RenewableChangeFromStrict"] = frontier.RenewableUtilization - eta_star
    table = TABLE_DIR / "q2_alns_epsilon_frontiers.csv"
    frontier.to_csv(table, index=False, encoding="utf-8-sig")
    archive_rows = []
    for scenario, items in archives.items():
        archive_rows.extend({"Scenario": scenario, **item} for item in items)
    archive_table = TABLE_DIR / "q2_alns_nondominated_archive.csv"
    pd.DataFrame(archive_rows).to_csv(archive_table, index=False, encoding="utf-8-sig")
    cloud = pd.DataFrame(cloud_rows)
    cloud_table = TABLE_DIR / "q2_lns_feasible_solution_cloud.csv"
    cloud.to_csv(cloud_table, index=False, encoding="utf-8-sig")
    figure = FIGURE_DIR / "q2_alns_epsilon_frontiers.png"
    make_figure(frontier, cloud, figure)
    audit = {
        "official_q2_input_files": validation["official_q2_input_files"],
        "algorithm": "randomized LNS destroy-repair with nondominated archive",
        "strict_anchor": {"cost_cny": c_star, "carbon_tco2": float(strict.Carbon_tCO2), "renewable_utilization": eta_star},
        "official_guard": {"cost_cny": c0, "renewable_utilization": eta0},
        "cost_epsilons": COST_EPS, "renewable_loss_epsilons": RENEWABLE_LOSS,
        "iterations": iterations, "batch_size": batch_size, "candidate_pool_size": pool_size,
        "exploration_width": exploration_width, "seed": seed,
        "outputs": {"frontier": str(table), "archive": str(archive_table), "feasible_solution_cloud": str(cloud_table), "figure": str(figure)},
        "scenario_definition": "成本--碳组取 C≤(1+epsilon_C)C* 且 eta≥eta0；新能源--碳组取 eta≥eta*−epsilon_eta 且 C≤C0。严格方案用于比较锚点，官方 C0、eta0 是未扫描指标的主方案守护阈值。",
        "scope_boundary": "各 epsilon 情景独立运行成组破坏--重建搜索；前沿为有限候选、有限迭代的启发式近似，不构成全局 Pareto 最优证明。",
    }
    audit_path = AUDIT_DIR / "q2_alns_epsilon_frontier_audit.json"
    with audit_path.open("w", encoding="utf-8") as handle:
        json.dump(audit, handle, ensure_ascii=False, indent=2)
    return {"audit": str(audit_path), "frontier": str(table), "figure": str(figure), "scenarios": len(frontier)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="问题二 epsilon 前沿随机化 LNS 求解")
    parser.add_argument("--data-dir", type=Path, default=DEFAULT_DATA_DIR)
    parser.add_argument("--iterations", type=int, default=30)
    parser.add_argument("--batch-size", type=int, default=80)
    parser.add_argument("--pool-size", type=int, default=20)
    parser.add_argument("--exploration-width", type=int, default=4)
    parser.add_argument("--seed", type=int, default=20260808)
    args = parser.parse_args()
    print(json.dumps(run(args.data_dir, args.iterations, args.batch_size, args.pool_size, args.exploration_width, args.seed), ensure_ascii=False, indent=2))
