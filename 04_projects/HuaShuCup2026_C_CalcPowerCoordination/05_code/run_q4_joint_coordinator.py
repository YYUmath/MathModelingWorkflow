"""问题四全量算—储—电联合协调求解。

本脚本只读取附件的实际任务和逐时电力参数。它以一个容量可行的任务安排为
起点；每轮均用当前任务方案生成 ``P_AI -> Total_Load``，再逐区求解完整的
储能—购售电 LP，并将该 LP 的负荷边际价值回传给任务候选重排。故任务迁移/移
时与储能、购售电不是沿用问题二、三的结果，而是在同一迭代闭环内共同决定。

全量问题的 0--1 候选数过大，正式结果是确定性的分解近似解，不声称全局最优；
``run_q4_small_exact_validation.py`` 则保留为其小规模完整 MILP 校验。
"""
from __future__ import annotations

import argparse
import json
import math
import time
from dataclasses import dataclass
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.optimize import linprog
from scipy.sparse import csr_matrix, lil_matrix, vstack

import run_q4_data_audit as inputs
from q1_delay_sensitive_dispatch import DelaySensitiveReplayScheduler, Placement, task_overlaps


PROJECT_ROOT = Path(__file__).resolve().parents[1]
PROCESSED_DIR = PROJECT_ROOT / "05_data_processed" / "q4_joint"
TABLE_DIR = PROJECT_ROOT / "07_tables" / "q4_joint"
AUDIT_DIR = PROJECT_ROOT / "09_audit"
HOURS = 2407  # 0--2406；2406 为无任务的 SOC 终端时段。
TASK_HOURS = 2406
TOL = 1e-7


@dataclass(frozen=True)
class Option:
    region: str
    start: int
    latency_ms: float


@dataclass
class Context:
    regions: list[str]
    rid: dict[str, int]
    pue: np.ndarray
    max_gpu: np.ndarray
    max_it: np.ndarray
    max_facility: np.ndarray
    non_ai: np.ndarray
    renewable: np.ndarray
    price: np.ndarray
    sell_price: np.ndarray
    carbon: np.ndarray
    power_by_type: dict[str, float]
    latency: dict[tuple[str, str], float]
    storage: pd.DataFrame


def build_context(data: dict[str, pd.DataFrame]) -> Context:
    gpu = data["gpu"].copy().assign(Region=lambda x: x.Region.astype(str))
    regions = sorted(gpu.Region.unique())
    rid = {r: i for i, r in enumerate(regions)}
    rt = data["region_time"].copy()
    if len(rt) != len(regions) * HOURS:
        raise ValueError("问题四要求完整的六区 0--2406 小时数据")

    def matrix(column: str) -> np.ndarray:
        out = rt.pivot(index="Region", columns="Hour", values=column).reindex(index=regions, columns=range(HOURS))
        if out.isna().any().any():
            raise ValueError(f"逐时字段 {column} 有缺失")
        return out.to_numpy(float)

    g = gpu.set_index("Region").reindex(regions)
    storage = data["storage"].copy().assign(Region=lambda x: x.Region.astype(str)).set_index("Region").reindex(regions)
    if storage.isna().any().any():
        raise ValueError("储能区域信息不完整")
    return Context(
        regions=regions, rid=rid, pue=g.PUE.to_numpy(float), max_gpu=g.Available_GPU.to_numpy(float),
        max_it=g.Max_IT_Power_MW.to_numpy(float), max_facility=g.Max_Facility_Power_MW.to_numpy(float),
        non_ai=matrix("NonAI_IT_Load_MW"), renewable=matrix("AvailableRenewable_MW"),
        price=matrix("ElectricityPrice_CNY_per_MWh"), sell_price=matrix("SellPrice_CNY_per_MWh"),
        carbon=matrix("CarbonIntensity_tCO2_per_MWh"),
        power_by_type=data["power"].set_index("TaskType").GPU_Power_MW_per_EquivalentGPU.astype(float).to_dict(),
        latency={(str(x.FromRegion), str(x.ToRegion)): float(x.NetworkLatency_ms) for x in data["latency"].itertuples(index=False)},
        storage=storage,
    )


def option_load(row: pd.Series, option: Option, context: Context) -> list[tuple[int, int, float, float]]:
    """返回任务在各区域小时的 GPU、AI IT 负荷贡献；2406 不允许出现任务负荷。"""
    r = context.rid[option.region]
    out: list[tuple[int, int, float, float]] = []
    for hour, overlap in task_overlaps(option.start, float(row.EstimatedDuration_min) / 60.0):
        if hour >= TASK_HOURS:
            raise ValueError(f"任务 {row.TaskID} 超出 2406 任务边界")
        gpu = float(row.GPU_Demand) * overlap
        out.append((r, hour, gpu, gpu * context.power_by_type[str(row.TaskType)]))
    return out


def feasible_after_move(row: pd.Series, old: Option, new: Option, gpu: np.ndarray, ai: np.ndarray, c: Context) -> tuple[bool, list[tuple[int, int, float, float]]]:
    changes: dict[tuple[int, int], list[float]] = {}
    for opt, sign in ((old, -1.0), (new, 1.0)):
        for r, hour, dg, da in option_load(row, opt, c):
            item = changes.setdefault((r, hour), [0.0, 0.0])
            item[0] += sign * dg; item[1] += sign * da
    result: list[tuple[int, int, float, float]] = []
    for (r, hour), (dg, da) in changes.items():
        ng, na = gpu[r, hour] + dg, ai[r, hour] + da
        if (ng < -TOL or na < -TOL or ng > c.max_gpu[r] + TOL
                or c.non_ai[r, hour] + na > c.max_it[r] + TOL
                or c.pue[r] * (c.non_ai[r, hour] + na) > c.max_facility[r] + TOL):
            return False, []
        result.append((r, hour, dg, da))
    return True, result


def apply_changes(gpu: np.ndarray, ai: np.ndarray, changes: list[tuple[int, int, float, float]]) -> None:
    for r, hour, dg, da in changes:
        gpu[r, hour] += dg; ai[r, hour] += da


def energy_solution(ai: np.ndarray, c: Context, carbon_weight: float = 0.0) -> tuple[pd.DataFrame, np.ndarray]:
    """固定当前 AI 负荷后，逐区求严格 SOC/购售电能源 LP，并返回负荷边际价值。"""
    rows: list[pd.DataFrame] = []
    marginal = np.zeros((len(c.regions), HOURS))
    for r, region in enumerate(c.regions):
        s = c.storage.loc[region]
        n = HOURS
        # G, U, CR, CG, DIS, SELL, CURT, SOC
        slices = [slice(k*n, (k+1)*n) for k in range(8)]
        G, U, CR, CG, DIS, SELL, CURT, SOC = slices
        total = 8*n
        facility = c.pue[r] * (c.non_ai[r] + ai[r])
        obj = np.zeros(total)
        obj[G] = c.price[r] + carbon_weight * c.carbon[r]
        obj[SELL] = -c.sell_price[r]
        aeq = lil_matrix((3*n, total), dtype=float); beq = np.zeros(3*n)
        eta_c, eta_d = float(s.ChargeEfficiency), float(s.DischargeEfficiency)
        for t in range(n):
            # 购电 + 直供新能源 + 放电 = 设施负荷 + 电网充电
            aeq[t, G.start+t] = 1; aeq[t, U.start+t] = 1; aeq[t, DIS.start+t] = 1; aeq[t, CG.start+t] = -1
            beq[t] = facility[t]
            # 可用新能源全部进入直供、充电、外送或弃电之一。
            aeq[n+t, U.start+t] = 1; aeq[n+t, CR.start+t] = 1; aeq[n+t, SELL.start+t] = 1; aeq[n+t, CURT.start+t] = 1
            beq[n+t] = c.renewable[r, t]
            aeq[2*n+t, SOC.start+t] = 1
            if t:
                aeq[2*n+t, SOC.start+t-1] = -1
                beq[2*n+t] = 0.0
            else:
                beq[2*n+t] = float(s.InitialSOC_MWh)
            aeq[2*n+t, CR.start+t] = -eta_c; aeq[2*n+t, CG.start+t] = -eta_c; aeq[2*n+t, DIS.start+t] = 1/eta_d
        aub = lil_matrix((2*n, total), dtype=float); bub = np.zeros(2*n)
        for t in range(n):
            # 充电变流器共享，且 GridCharge 是 GridPurchase 的组成部分。
            aub[t, CR.start+t] = 1; aub[t, CG.start+t] = 1; bub[t] = float(s.MaxChargePower_MW)
            aub[n+t, CG.start+t] = 1; aub[n+t, G.start+t] = -1
        max_sell = min(float(s.SellLimit_MW), float(s.MaxGridExport_MW))
        bounds = ([(0, float(s.MaxGridImport_MW))] * n + [(0, None)] * n
                  + [(0, float(s.MaxChargePower_MW))] * n + [(0, float(s.MaxChargePower_MW))] * n
                  + [(0, float(s.MaxDischargePower_MW))] * n + [(0, max_sell)] * n + [(0, None)] * n
                  + [(float(s.MinSOC_MWh), float(s.StorageCapacity_MWh))] * n)
        # 终端回补为附件明确要求；先最小化成本/碳，再最小吞吐消除无意义循环。
        bounds[SOC.start+n-1] = (max(float(s.MinSOC_MWh), float(s.InitialSOC_MWh)), float(s.StorageCapacity_MWh))
        first = linprog(obj, A_ub=aub.tocsr(), b_ub=bub, A_eq=aeq.tocsr(), b_eq=beq, bounds=bounds, method="highs")
        if not first.success:
            raise RuntimeError(f"{region} 能源子问题不可行：{first.message}")
        lock_tol = max(1e-5, abs(float(first.fun))*1e-9)
        throughput = np.zeros(total); throughput[CR] = 1; throughput[CG] = 1; throughput[DIS] = 1
        locked = vstack([aub.tocsr(), csr_matrix(obj.reshape(1, -1))], format="csr")
        second = linprog(throughput, A_ub=locked, b_ub=np.r_[bub, float(first.fun)+lock_tol], A_eq=aeq.tocsr(), b_eq=beq, bounds=bounds, method="highs")
        if not second.success:
            raise RuntimeError(f"{region} 能源二阶段去退化失败：{second.message}")
        x = second.x
        # 等式右端的最优对偶即负荷增加 1MW 的成本/碳组合边际值；不使用负值补贴来诱导无限迁移。
        marginal[r] = np.maximum(np.asarray(first.eqlin.marginals[:n], dtype=float), 0.0)
        rows.append(pd.DataFrame({
            "Region": region, "Hour": range(n), "AI_IT_Load_MW": ai[r], "NonAI_IT_Load_MW": c.non_ai[r],
            "Total_Load_MW": facility, "AvailableRenewable_MW": c.renewable[r],
            "ElectricityPrice_CNY_per_MWh": c.price[r], "SellPrice_CNY_per_MWh": c.sell_price[r],
            "CarbonIntensity_tCO2_per_MWh": c.carbon[r], "GridPurchase_MW": x[G], "UsedRenewable_MW": x[U],
            "RenewableCharge_MW": x[CR], "GridCharge_MW": x[CG], "ChargePower_MW": x[CR]+x[CG],
            "DischargePower_MW": x[DIS], "GridSell_MW": x[SELL], "Curtailment_MW": x[CURT], "SOC_MWh": x[SOC],
            "LoadMarginalValue_CNY_per_MWh": marginal[r],
        }))
    return pd.concat(rows, ignore_index=True), marginal


def energy_metrics(ledger: pd.DataFrame) -> dict[str, float]:
    ledger = ledger.sort_values(["Region", "Hour"])
    net = ledger.GridPurchase_MW - ledger.GridSell_MW
    by_region = ledger.assign(Net=net).groupby("Region", sort=True)
    return {
        "NetCost_CNY": float((ledger.GridPurchase_MW*ledger.ElectricityPrice_CNY_per_MWh - ledger.GridSell_MW*ledger.SellPrice_CNY_per_MWh).sum()),
        "Carbon_tCO2": float((ledger.GridPurchase_MW*ledger.CarbonIntensity_tCO2_per_MWh).sum()),
        "RenewableUtilization": float((ledger.UsedRenewable_MW.sum()+ledger.RenewableCharge_MW.sum()+ledger.GridSell_MW.sum()) / ledger.AvailableRenewable_MW.sum()),
        "SumRegionalPositivePeak_MW": float(sum(max(0.0, g.Net.max()) for _, g in by_region)),
        "SystemSynchronousNetPurchasePeak_MW": float(max(0.0, ledger.assign(Net=net).groupby("Hour").Net.sum().max())),
        "SumRegionalNetPurchaseVariation_MWh": float(sum(np.abs(np.diff(g.Net.to_numpy(float))).sum() for _, g in by_region)),
    }


def service_metrics(workload: pd.DataFrame, options: dict[int, Option]) -> dict[str, float]:
    records = workload.copy()
    records["StartHour"] = records.TaskID.map(lambda x: options[int(x)].start)
    records["ExecuteRegion"] = records.TaskID.map(lambda x: options[int(x)].region)
    records["Latency_ms"] = records.TaskID.map(lambda x: options[int(x)].latency_ms)
    records["FinishHour"] = records.StartHour + records.EstimatedDuration_min / 60.0
    records["WaitHour"] = records.StartHour - records.ArrivalHour
    out: dict[str, float] = {"ScheduledTaskCount": float(len(records)), "MigrationCount": float((records.ExecuteRegion != records.SourceRegion).sum())}
    for sens, tag in [("High", "H"), ("Medium", "M"), ("Low", "L")]:
        g = records[records.DelaySensitivity.eq(sens)]
        out[f"MeanWait_{tag}_hour"] = float(g.WaitHour.mean())
        out[f"MeanLatencyRatio_{tag}"] = float((g.Latency_ms/g.MaxLatency_ms).mean())
    out["MaxLatencyViolation_ms"] = float((records.Latency_ms-records.MaxLatency_ms).max())
    out["MaxFinishDeadlineViolation_hour"] = float((records.FinishHour-records.LatestFinishHour).max())
    out["RealTimeArrivalStartViolation_hour"] = float((records.loc[records.TaskType.eq("RealTimeInference"), "StartHour"] - records.loc[records.TaskType.eq("RealTimeInference"), "ArrivalHour"]).max())
    return out


def schedule_table(workload: pd.DataFrame, options: dict[int, Option], label: str) -> pd.DataFrame:
    out = workload.copy()
    out["ExecuteRegion"] = out.TaskID.map(lambda x: options[int(x)].region)
    out["StartHour"] = out.TaskID.map(lambda x: options[int(x)].start)
    out["FinishHour"] = out.StartHour + out.EstimatedDuration_min / 60.0
    out["Latency_ms"] = out.TaskID.map(lambda x: options[int(x)].latency_ms)
    out["WaitHour"] = out.StartHour - out.ArrivalHour
    out["Migrated"] = out.ExecuteRegion.ne(out.SourceRegion)
    out["Solution"] = label
    return out


def candidate_options(row: pd.Series, old: Option, c: Context, marginal: np.ndarray, max_options: int) -> list[Option]:
    """有限、可审计候选集：实时固定；弹性任务从完整时窗中选边际价值最低的时段/区域。"""
    if str(row.TaskType) == "RealTimeInference":
        return [old]
    duration = float(row.EstimatedDuration_min) / 60.0
    lower = int(math.ceil(max(float(row.ArrivalHour), float(row.EarliestStartHour))))
    upper = int(math.floor(float(row.LatestFinishHour)-duration+TOL))
    source = str(row.SourceRegion)
    starts = sorted(set([old.start, lower, upper, int((lower+upper)//2)]))
    # 对完整合法时窗等距抽样，并以当前能源对偶筛出少量低边际窗口。
    grid = np.linspace(lower, upper, num=min(17, upper-lower+1), dtype=int).tolist()
    starts = sorted(set(starts + grid))
    scored: list[tuple[float, int, float, str, Option]] = []
    for region in c.regions:
        latency = c.latency[(source, region)]
        if latency > float(row.MaxLatency_ms) + TOL:
            continue
        rid = c.rid[region]
        for start in starts:
            energy = sum(overlap*c.pue[rid]*float(row.GPU_Demand)*c.power_by_type[str(row.TaskType)]*marginal[rid, hour]
                         for hour, overlap in task_overlaps(start, duration))
            # 主排序为联合能源边际值；服务质量只在能耗近似相同的候选间去退化。
            scored.append((energy, start-int(row.ArrivalHour), latency, region, Option(region, int(start), latency)))
    scored.sort(key=lambda x: x[:4])
    result = [old]
    for *_, option in scored:
        if option not in result:
            result.append(option)
        if len(result) >= max_options:
            break
    return result


def marginal_task_value(row: pd.Series, option: Option, c: Context, marginal: np.ndarray) -> float:
    """给定一项候选，按当前能源 LP 的负荷对偶计算其全持续期边际值。"""
    duration = float(row.EstimatedDuration_min) / 60.0
    r = c.rid[option.region]
    unit_facility_power = c.pue[r] * float(row.GPU_Demand) * c.power_by_type[str(row.TaskType)]
    return float(sum(overlap * unit_facility_power * marginal[r, hour]
                     for hour, overlap in task_overlaps(option.start, duration)))


def joint_rearrange(workload: pd.DataFrame, options: dict[int, Option], gpu: np.ndarray, ai: np.ndarray, c: Context, marginal: np.ndarray, max_options: int, max_moves: int) -> tuple[dict[int, Option], np.ndarray, np.ndarray, int, int]:
    """给定能源边际值完成一次容量可行的小批次主问题更新。

    能源 LP 的对偶只在当前负荷的局部有效。限制每批移动数并用下一步的完整
    能源 LP 复核，可避免大量任务同时迁移而耗尽弃电/储能空间后的线性化失真。
    """
    updated = dict(options); gpu_new, ai_new = gpu.copy(), ai.copy()
    considered = moved = 0
    flex = workload[~workload.TaskType.eq("RealTimeInference")].copy()
    # 最小松弛优先，防止低敏任务提前占满紧迫任务的容量。
    flex["Slack"] = flex.LatestFinishHour - flex[["ArrivalHour", "EarliestStartHour"]].max(axis=1) - flex.EstimatedDuration_min/60.0
    flex = flex.sort_values(["DelaySensitivity", "Slack", "GPU_Demand", "TaskID"], kind="stable")
    for _, row in flex.iterrows():
        task_id = int(row.TaskID); old = updated[task_id]
        best: tuple[tuple[float, int, float, str], Option, list[tuple[int, int, float, float]]] | None = None
        for option in candidate_options(row, old, c, marginal, max_options):
            if option == old:
                continue
            considered += 1
            feasible, changes = feasible_after_move(row, old, option, gpu_new, ai_new, c)
            if not feasible:
                continue
            # 直接对各时段能源对偶求差，后面的等待和时延只在能量差并列时处理。
            old_value = marginal_task_value(row, old, c, marginal)
            new_value = marginal_task_value(row, option, c, marginal)
            key = (new_value-old_value, option.start-int(row.ArrivalHour), option.latency_ms, option.region)
            if key[0] < -TOL and (best is None or key < best[0]):
                best = (key, option, changes)
        if best is not None:
            _, option, changes = best
            apply_changes(gpu_new, ai_new, changes); updated[task_id] = option; moved += 1
            if moved >= max_moves:
                break
    return updated, gpu_new, ai_new, considered, moved


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--data-dir", type=Path, default=inputs.DEFAULT_DATA_DIR)
    parser.add_argument("--rounds", type=int, default=3)
    parser.add_argument("--max-options", type=int, default=6)
    parser.add_argument("--moves-per-round", type=int, default=200)
    args = parser.parse_args()
    if args.rounds < 1 or args.max_options < 2 or args.moves_per_round < 1:
        raise ValueError("rounds 至少为 1，max-options 至少为 2，moves-per-round 至少为 1")
    for path in (PROCESSED_DIR, TABLE_DIR, AUDIT_DIR):
        path.mkdir(parents=True, exist_ok=True)
    started = time.perf_counter()
    data = inputs.read_inputs(args.data_dir); c = build_context(data); workload = data["workload"].copy()
    # 这里重跑附件任务的可行初排，不读取 Q1/Q2 的任何调度输出。
    dispatcher = DelaySensitiveReplayScheduler(data, workload, load_shift_low=False, solution_phase="Q4JointInitialFeasible")
    placements, failures = dispatcher.run()
    if not failures.empty:
        raise RuntimeError(f"问题四初始可行安排失败任务数={len(failures)}")
    options = {int(task_id): Option(p.region, int(p.start), float(p.latency)) for task_id, p in placements.items()}
    gpu = np.zeros((len(c.regions), HOURS)); ai = np.zeros_like(gpu)
    for _, row in workload.iterrows():
        opt = options[int(row.TaskID)]
        for r, hour, dg, da in option_load(row, opt, c):
            gpu[r, hour] += dg; ai[r, hour] += da
    initial_options, initial_ai = dict(options), ai.copy()
    initial_ledger, marginal = energy_solution(ai, c)
    initial_metrics = {**energy_metrics(initial_ledger), **service_metrics(workload, options)}
    history = [{"Round": 0, "Stage": "Initial_capacity_feasible", "ConsideredMoves": 0, "AcceptedMoves": 0, **initial_metrics}]
    # 每轮均先对当前联合负荷求能源 LP，再用该轮对偶组织下一轮任务主问题。
    for rd in range(1, args.rounds+1):
        proposal, gpu_p, ai_p, considered, moved = joint_rearrange(workload, options, gpu, ai, c, marginal, args.max_options, args.moves_per_round)
        if moved == 0:
            history.append({"Round": rd, "Stage": "No_improving_candidate", "ConsideredMoves": considered, "AcceptedMoves": 0, **energy_metrics(initial_ledger), **service_metrics(workload, options)})
            break
        proposal_ledger, proposal_marginal = energy_solution(ai_p, c)
        old_cost = energy_metrics(initial_ledger)["NetCost_CNY"]
        new_cost = energy_metrics(proposal_ledger)["NetCost_CNY"]
        # 只接受全量能源 LP 实际净成本改善的整轮方案；未通过时停止，避免用近似边际值伪造改进。
        if new_cost < old_cost - 1e-4:
            options, gpu, ai, initial_ledger, marginal = proposal, gpu_p, ai_p, proposal_ledger, proposal_marginal
            history.append({"Round": rd, "Stage": "Accepted_joint_round", "ConsideredMoves": considered, "AcceptedMoves": moved, **energy_metrics(initial_ledger), **service_metrics(workload, options)})
        else:
            history.append({"Round": rd, "Stage": "Rejected_after_exact_energy_resolve", "ConsideredMoves": considered, "AcceptedMoves": 0, **energy_metrics(proposal_ledger), **service_metrics(workload, proposal)})
            break
    final_ledger = initial_ledger; final_metrics = {**energy_metrics(final_ledger), **service_metrics(workload, options)}
    init_schedule = schedule_table(workload, initial_options, "Q4_initial_capacity_feasible")
    final_schedule = schedule_table(workload, options, "Q4_joint_price_coordination")
    init_schedule.to_csv(PROCESSED_DIR / "q4_initial_capacity_feasible_schedule.csv", index=False, encoding="utf-8-sig")
    final_schedule.to_csv(PROCESSED_DIR / "q4_joint_schedule.csv", index=False, encoding="utf-8-sig")
    final_ledger.to_csv(PROCESSED_DIR / "q4_joint_energy_ledger.csv", index=False, encoding="utf-8-sig")
    pd.DataFrame(history).to_csv(TABLE_DIR / "q4_joint_iteration_history.csv", index=False, encoding="utf-8-sig")
    comparison = pd.DataFrame([{"Scheme": "Initial_capacity_feasible", **initial_metrics}, {"Scheme": "Joint_price_coordination", **final_metrics}])
    comparison.to_csv(TABLE_DIR / "q4_joint_reference_comparison.csv", index=False, encoding="utf-8-sig")
    capacity = {"MaxGPUExcess": float(np.max(gpu-c.max_gpu[:,None])), "MaxITExcess_MW": float(np.max(c.non_ai+ai-c.max_it[:,None])), "MaxFacilityExcess_MW": float(np.max(c.pue[:,None]*(c.non_ai+ai)-c.max_facility[:,None]))}
    load_residual = final_ledger.GridPurchase_MW + final_ledger.UsedRenewable_MW + final_ledger.DischargePower_MW - final_ledger.Total_Load_MW - final_ledger.GridCharge_MW
    renewable_residual = final_ledger.AvailableRenewable_MW - final_ledger.UsedRenewable_MW - final_ledger.RenewableCharge_MW - final_ledger.GridSell_MW - final_ledger.Curtailment_MW
    audit = {"method": "全量任务主问题 + 每轮逐区严格能源LP的价格协调分解", "task_count": int(len(workload)), "rounds_requested": args.rounds, "max_options": args.max_options, "moves_per_round": args.moves_per_round, "runtime_s": time.perf_counter()-started, "initial_metrics": initial_metrics, "final_metrics": final_metrics, "capacity_audit": capacity, "max_abs_energy_balance_residual_MW": float(np.abs(load_residual).max()), "max_abs_renewable_balance_residual_MW": float(np.abs(renewable_residual).max()), "max_simultaneous_charge_discharge_MW": float(np.minimum(final_ledger.ChargePower_MW, final_ledger.DischargePower_MW).max()), "terminal_soc": {r: float(final_ledger[(final_ledger.Region==r)&(final_ledger.Hour==2406)].SOC_MWh.iloc[0]) for r in c.regions}, "scope_boundary": "正式全量结果为可复现的分解近似解；小规模完整 MILP 已另行校验，不宣称全局最优。"}
    (AUDIT_DIR / "q4_joint_reference_audit.json").write_text(json.dumps(audit, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(audit, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
