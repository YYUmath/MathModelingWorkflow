"""问题四：碳约束、电价机制与新能源波动情景的联合策略比较。

所有情景均由官方逐时数据变换得到，任务安排使用问题四自身的联合方案作热
启动；每个情景重新求能源 LP，并进行一轮受容量约束的任务候选重排。这里的热
启动仅为缩短全量求解，不读取或拼接问题二、三的调度/储能结果。
"""
from __future__ import annotations

import argparse
import copy
import json
import time
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.optimize import linprog
from scipy.sparse import block_diag, csr_matrix, lil_matrix, vstack

import run_q4_data_audit as inputs
import run_q4_joint_coordinator as q4


PROJECT_ROOT = Path(__file__).resolve().parents[1]
BASE_DIR = PROJECT_ROOT / "05_data_processed" / "q4_joint"
OUT_DIR = PROJECT_ROOT / "05_data_processed" / "q4_scenarios"
TABLE_DIR = PROJECT_ROOT / "07_tables" / "q4_scenarios"
AUDIT_DIR = PROJECT_ROOT / "09_audit"
TOL = 1e-6


def altered_context(base: q4.Context, price_mode: str = "official", renewable_factor: float = 1.0) -> q4.Context:
    """复制官方参数后构造情景，且保持购售电价的官方比例关系。"""
    c = copy.copy(base)
    c.price = base.price.copy(); c.sell_price = base.sell_price.copy()
    c.renewable = base.renewable.copy(); c.storage = base.storage.copy()
    if price_mode == "flat":
        c.price[:] = base.price.mean(axis=1, keepdims=True)
    elif price_mode == "widened":
        # 区域均价不变，只将偏离均价的峰谷差放大 1.5 倍；附件价格为非负，故无需截断。
        mean = base.price.mean(axis=1, keepdims=True)
        c.price = mean + 1.5 * (base.price - mean)
        if c.price.min() < -TOL:
            raise ValueError("峰谷价差放大后出现负电价，需调整机制参数")
    elif price_mode != "official":
        raise ValueError(f"未知电价机制：{price_mode}")
    # 附件中允许外送的区域满足 SellPrice / PurchasePrice 约为常数；电价
    # 情景必须同步调整两者，避免因只降低购电价而虚构“低价购电、高价售绿电”的套利。
    sell_ratio = np.divide(
        base.sell_price, base.price, out=np.zeros_like(base.sell_price), where=base.price > TOL
    )
    c.sell_price = sell_ratio * c.price
    if np.any(c.sell_price > c.price + TOL):
        raise ValueError("情景购售电价出现反向价差，可能诱发非业务套利")
    if renewable_factor <= 0:
        raise ValueError("新能源波动因子必须为正")
    if abs(renewable_factor - 1.0) > TOL:
        for r in range(len(c.regions)):
            original = base.renewable[r]
            shifted = np.maximum(0.0, original.mean() + renewable_factor * (original-original.mean()))
            c.renewable[r] = shifted * (original.sum() / shifted.sum())
    return c


def load_warm_start(data: dict[str, pd.DataFrame], c: q4.Context) -> tuple[pd.DataFrame, dict[int, q4.Option], np.ndarray, np.ndarray]:
    path = BASE_DIR / "q4_joint_schedule.csv"
    if not path.exists():
        raise FileNotFoundError("请先运行 run_q4_joint_coordinator.py 生成问题四联合热启动方案")
    workload = data["workload"].copy(); indexed = workload.set_index("TaskID", drop=False)
    schedule = pd.read_csv(path)
    if len(schedule) != len(workload) or schedule.TaskID.duplicated().any():
        raise ValueError("问题四热启动任务表不完整")
    options = {int(x.TaskID): q4.Option(str(x.ExecuteRegion), int(x.StartHour), float(x.Latency_ms)) for x in schedule.itertuples(index=False)}
    gpu = np.zeros((len(c.regions), q4.HOURS)); ai = np.zeros_like(gpu)
    for task_id, opt in options.items():
        for r, hour, dg, da in q4.option_load(indexed.loc[task_id], opt, c):
            gpu[r, hour] += dg; ai[r, hour] += da
    return workload, options, gpu, ai


def exact_cost_carbon(ledger: pd.DataFrame) -> tuple[float, float]:
    return q4.energy_metrics(ledger)["NetCost_CNY"], q4.energy_metrics(ledger)["Carbon_tCO2"]


def energy_with_system_carbon_cap(ai: np.ndarray, c: q4.Context, carbon_cap: float) -> pd.DataFrame | None:
    """在固定任务负荷下直接求解全系统 ``min cost, s.t. carbon <= cap`` 的 LP。

    碳约束跨区域耦合，因此不能把各区域先各自最优后再相加。本函数拼接六区
    储能—购售电变量并加入唯一的全系统购电碳排约束；随后以最小吞吐消除同优
    的无意义循环。它是碳情景的精确能源子问题，而非碳价格网格近似。
    """
    n = q4.HOURS; local_total = 8*n
    G, U, CR, CG, DIS, SELL, CURT, SOC = [slice(k*n, (k+1)*n) for k in range(8)]
    eq_blocks: list[csr_matrix] = []; ub_blocks: list[csr_matrix] = []
    beq_parts: list[np.ndarray] = []; bub_parts: list[np.ndarray] = []
    costs: list[np.ndarray] = []; throughputs: list[np.ndarray] = []; bounds: list[tuple[float | None, float | None]] = []
    facilities: list[np.ndarray] = []
    for r, region in enumerate(c.regions):
        s = c.storage.loc[region]; facility = c.pue[r]*(c.non_ai[r]+ai[r]); facilities.append(facility)
        obj = np.zeros(local_total); obj[G] = c.price[r]; obj[SELL] = -c.sell_price[r]; costs.append(obj)
        throughput = np.zeros(local_total); throughput[CR] = 1; throughput[CG] = 1; throughput[DIS] = 1; throughputs.append(throughput)
        eq = lil_matrix((3*n, local_total), dtype=float); rhs = np.zeros(3*n)
        eta_c, eta_d = float(s.ChargeEfficiency), float(s.DischargeEfficiency)
        for t in range(n):
            eq[t, G.start+t] = 1; eq[t, U.start+t] = 1; eq[t, DIS.start+t] = 1; eq[t, CG.start+t] = -1; rhs[t] = facility[t]
            eq[n+t, U.start+t] = 1; eq[n+t, CR.start+t] = 1; eq[n+t, SELL.start+t] = 1; eq[n+t, CURT.start+t] = 1; rhs[n+t] = c.renewable[r,t]
            eq[2*n+t, SOC.start+t] = 1
            if t: eq[2*n+t, SOC.start+t-1] = -1
            rhs[2*n+t] = 0 if t else float(s.InitialSOC_MWh)
            eq[2*n+t, CR.start+t] = -eta_c; eq[2*n+t, CG.start+t] = -eta_c; eq[2*n+t, DIS.start+t] = 1/eta_d
        ub = lil_matrix((2*n, local_total), dtype=float); urhs = np.zeros(2*n)
        for t in range(n):
            ub[t, CR.start+t] = 1; ub[t, CG.start+t] = 1; urhs[t] = float(s.MaxChargePower_MW)
            ub[n+t, CG.start+t] = 1; ub[n+t, G.start+t] = -1
        max_sell = min(float(s.SellLimit_MW), float(s.MaxGridExport_MW))
        local_bounds = ([(0, float(s.MaxGridImport_MW))]*n + [(0, None)]*n
                        + [(0, float(s.MaxChargePower_MW))]*n + [(0, float(s.MaxChargePower_MW))]*n
                        + [(0, float(s.MaxDischargePower_MW))]*n + [(0, max_sell)]*n + [(0, None)]*n
                        + [(float(s.MinSOC_MWh), float(s.StorageCapacity_MWh))]*n)
        local_bounds[SOC.start+n-1] = (max(float(s.MinSOC_MWh), float(s.InitialSOC_MWh)), float(s.StorageCapacity_MWh))
        eq_blocks.append(eq.tocsr()); ub_blocks.append(ub.tocsr()); beq_parts.append(rhs); bub_parts.append(urhs); bounds.extend(local_bounds)
    Aeq = block_diag(eq_blocks, format="csr"); Aub = block_diag(ub_blocks, format="csr")
    cost = np.concatenate(costs); throughput = np.concatenate(throughputs)
    carbon_row = np.zeros(len(cost))
    for r in range(len(c.regions)):
        carbon_row[r*local_total + G.start:r*local_total + G.stop] = c.carbon[r]
    first = linprog(cost, A_ub=vstack([Aub, csr_matrix(carbon_row.reshape(1, -1))], format="csr"), b_ub=np.r_[np.concatenate(bub_parts), carbon_cap], A_eq=Aeq, b_eq=np.concatenate(beq_parts), bounds=bounds, method="highs")
    if not first.success:
        return None
    tol = max(1e-5, abs(float(first.fun))*1e-9)
    second = linprog(throughput, A_ub=vstack([Aub, csr_matrix(carbon_row.reshape(1, -1)), csr_matrix(cost.reshape(1, -1))], format="csr"), b_ub=np.r_[np.concatenate(bub_parts), carbon_cap, float(first.fun)+tol], A_eq=Aeq, b_eq=np.concatenate(beq_parts), bounds=bounds, method="highs")
    if not second.success:
        raise RuntimeError(f"碳约束下的最小吞吐去退化失败：{second.message}")
    x = second.x; rows: list[pd.DataFrame] = []
    for r, region in enumerate(c.regions):
        z = x[r*local_total:(r+1)*local_total]
        rows.append(pd.DataFrame({"Region":region, "Hour":range(n), "AI_IT_Load_MW":ai[r], "NonAI_IT_Load_MW":c.non_ai[r], "Total_Load_MW":facilities[r], "AvailableRenewable_MW":c.renewable[r], "ElectricityPrice_CNY_per_MWh":c.price[r], "SellPrice_CNY_per_MWh":c.sell_price[r], "CarbonIntensity_tCO2_per_MWh":c.carbon[r], "GridPurchase_MW":z[G], "UsedRenewable_MW":z[U], "RenewableCharge_MW":z[CR], "GridCharge_MW":z[CG], "ChargePower_MW":z[CR]+z[CG], "DischargePower_MW":z[DIS], "GridSell_MW":z[SELL], "Curtailment_MW":z[CURT], "SOC_MWh":z[SOC]}))
    return pd.concat(rows, ignore_index=True)


def carbon_frontier(ai: np.ndarray, c: q4.Context) -> list[tuple[float, float, float, pd.DataFrame, np.ndarray]]:
    """计算同一任务负荷下的有限碳价格前沿，供多个预算共同使用。"""
    frontier: list[tuple[float, float, float, pd.DataFrame, np.ndarray]] = []
    # 该网格覆盖无碳价、预算开始起效、近似最低碳排三个区段；结果仍以实际碳排复核。
    for lam in (0.0, 50.0, 100.0, 100000.0):
        ledger, marginal = q4.energy_solution(ai, c, carbon_weight=lam)
        cost, carbon = exact_cost_carbon(ledger)
        frontier.append((cost, carbon, lam, ledger, marginal))
    return frontier


def choose_carbon_solution(ai: np.ndarray, c: q4.Context, budget: float, frontier: list[tuple[float, float, float, pd.DataFrame, np.ndarray]] | None = None) -> tuple[pd.DataFrame, np.ndarray, float] | None:
    """以拉格朗日乘子扫描逼近硬碳预算；最终逐项复核 E<=B，不把加权值当约束。"""
    best: tuple[float, pd.DataFrame, np.ndarray, float] | None = None
    for cost, carbon, lam, ledger, marginal in (frontier if frontier is not None else carbon_frontier(ai, c)):
        if carbon <= budget + TOL and (best is None or cost < best[0]):
            best = (cost, ledger, marginal, lam)
    return None if best is None else (best[1], best[2], best[3])


def scenario_run(name: str, dimension: str, c: q4.Context, workload: pd.DataFrame, options0: dict[int, q4.Option], gpu0: np.ndarray, ai0: np.ndarray, moves: int, carbon_budget: float | None = None, carbon_pool: list[tuple[float, float, float, pd.DataFrame, np.ndarray]] | None = None) -> dict[str, object]:
    """完整执行一个情景，并输出最终任务和能源账本。"""
    options, gpu, ai = dict(options0), gpu0.copy(), ai0.copy()
    if carbon_budget is None:
        ledger, marginal = q4.energy_solution(ai, c)
        lam = 0.0
    else:
        ledger = energy_with_system_carbon_cap(ai, c, carbon_budget)
        if ledger is None:
            return {"Scenario": name, "Dimension": dimension, "Status": "Infeasible_system_epsilon_LP", "CarbonBudget_tCO2": carbon_budget}
        marginal = np.zeros_like(ai); lam = np.nan
    base_cost, base_carbon = exact_cost_carbon(ledger)
    if moves > 0 and carbon_budget is None:
        proposal, gpu_p, ai_p, considered, accepted = q4.joint_rearrange(workload, options, gpu, ai, c, marginal, max_options=6, max_moves=moves)
    else:
        proposal, gpu_p, ai_p, considered, accepted = options, gpu, ai, 0, 0
    if accepted:
        candidate_ledger, _ = q4.energy_solution(ai_p, c, carbon_weight=lam)
        cand_cost, cand_carbon = exact_cost_carbon(candidate_ledger)
        old_composite, new_composite = base_cost + lam*base_carbon, cand_cost + lam*cand_carbon
        budget_ok = carbon_budget is None or cand_carbon <= carbon_budget + TOL
        if budget_ok and new_composite < old_composite - 1e-4:
            options, gpu, ai, ledger = proposal, gpu_p, ai_p, candidate_ledger
        else:
            accepted = 0
    metrics = {**q4.energy_metrics(ledger), **q4.service_metrics(workload, options)}
    schedule = q4.schedule_table(workload, options, name)
    ledger.to_csv(OUT_DIR / f"{name}_energy_ledger.csv", index=False, encoding="utf-8-sig")
    schedule.to_csv(OUT_DIR / f"{name}_task_schedule.csv", index=False, encoding="utf-8-sig")
    return {"Scenario": name, "Dimension": dimension, "Status": "Feasible", "CarbonBudget_tCO2": carbon_budget,
            "CarbonConstraintMethod": "System_epsilon_LP" if carbon_budget is not None else "None", "CarbonPriceMultiplier_CNY_per_tCO2": lam, "ConsideredMoves": considered, "AcceptedMoves": accepted, **metrics}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--data-dir", type=Path, default=inputs.DEFAULT_DATA_DIR)
    parser.add_argument("--moves-per-scenario", type=int, default=20)
    parser.add_argument("--reoptimize", type=str, default="price_widened_tou,renewable_high_variability", help="逗号分隔：需要额外执行任务重排复核的情景名；其余情景固定联合热启动，仅比较能源策略")
    args = parser.parse_args()
    for p in (OUT_DIR, TABLE_DIR, AUDIT_DIR): p.mkdir(parents=True, exist_ok=True)
    if args.moves_per_scenario < 0: raise ValueError("moves-per-scenario 不能为负")
    reoptimized = {x.strip() for x in args.reoptimize.split(",") if x.strip()}
    started = time.perf_counter(); data = inputs.read_inputs(args.data_dir); base = q4.build_context(data)
    workload, options, gpu, ai = load_warm_start(data, base)
    rows: list[dict[str, object]] = []
    # 电价机制与新能源波动均保持任务/能源的联合决策；价格之间成本不可直接横比，侧重策略差异。
    for name, dimension, price, renew in [
        ("official_reference", "Official", "official", 1.0),
        ("price_flat_region_mean", "Price", "flat", 1.0),
        ("price_widened_tou", "Price", "widened", 1.0),
        ("renewable_low_variability", "Renewable", "official", 0.5),
        ("renewable_high_variability", "Renewable", "official", 1.5),
    ]:
        moves = args.moves_per_scenario if name in reoptimized else 0
        rows.append(scenario_run(name, dimension, altered_context(base, price, renew), workload, options, gpu, ai, moves))
    # 官方基准碳排近零。故仅在新能源高波动受压情景下，以其实际联合参考排放定义碳预算。
    stressed = altered_context(base, "official", 1.5)
    stressed_ledger, _ = q4.energy_solution(ai, stressed)
    stressed_ref = q4.energy_metrics(stressed_ledger)["Carbon_tCO2"]
    for ratio in (1.0, 0.80, 0.60, 0.50):
        budget = ratio * stressed_ref
        name = f"carbon_budget_{int(ratio*100)}pct_stressed_renewable"
        moves = args.moves_per_scenario if name in reoptimized else 0
        rows.append(scenario_run(name, "Carbon", stressed, workload, options, gpu, ai, moves, budget))
    table = pd.DataFrame(rows)
    table.to_csv(TABLE_DIR / "q4_scenario_comparison.csv", index=False, encoding="utf-8-sig")
    audit = {"official_data_rule": "全部场景以附件实际任务、实际逐时参数为起点；仅对声明的价格/新能源机制作研究者设定变换", "price_scenario_rule": "平价和峰谷价差情景均按附件逐时售电价/购电价比例同步变换售电价，保持售电价不高于购电价，避免虚构购售电套利", "warm_start_rule": "仅用问题四自身联合方案加速，每情景重新求能量账本并复核任务移动", "task_reoptimization_scenarios": sorted(reoptimized), "carbon_design": {"official_reference_carbon_tCO2": q4.energy_metrics(q4.energy_solution(ai, base)[0])["Carbon_tCO2"], "stressed_renewable_factor": 1.5, "stressed_reference_carbon_tCO2": stressed_ref, "budget_ratios": [1.0, 0.8, 0.6, 0.5], "solver": "六区域能源变量拼接后的系统 epsilon 约束 LP", "infeasible_status_meaning": "全系统 epsilon LP 无可行解；不将其写成可行策略。"}, "runtime_s": time.perf_counter()-started, "scenario_rows": rows}
    (AUDIT_DIR / "q4_scenario_audit.json").write_text(json.dumps(audit, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(audit, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
