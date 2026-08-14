"""问题三：固定负荷下的多区域储能协同优化。

本脚本不读取问题二调度结果，也不改变任务迁移或开工时段。固定设施负荷
由附件一规定的 Baseline_AI_IT_Load_MW、NonAI_IT_Load_MW 和官方区域 PUE 给出。
在每个区域内，决策为电网购电、可再生能源直供/充电/售电/弃电及储能充放电。
"""

from __future__ import annotations

import argparse
import json
from dataclasses import dataclass
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.optimize import linprog
from scipy.sparse import csr_matrix, lil_matrix, vstack

import run_q3_data_audit as input_audit


PROJECT_ROOT = Path(__file__).resolve().parents[1]
TABLE_DIR = PROJECT_ROOT / "07_tables" / "q3_formal"
PROCESSED_DIR = PROJECT_ROOT / "05_data_processed" / "q3_formal"
AUDIT_DIR = PROJECT_ROOT / "09_audit"
POLICIES = ("cost", "carbon", "peak", "volatility", "balanced")
METRIC_COLUMNS = ("Cost_CNY", "Carbon_tCO2", "SumRegionalPeak_MW", "SumRegionalVariation_MWh")
ANCHOR_TIEBREAK_ORDER = ("cost", "carbon", "peak", "volatility")


@dataclass(frozen=True)
class Index:
    n: int
    grid: slice
    ren_load: slice
    ren_charge: slice
    grid_charge: slice
    discharge: slice
    sell: slice
    curtail: slice
    soc: slice
    variation: slice
    peak: int
    total: int


def build_index(n: int) -> Index:
    start = 0
    pieces: list[slice] = []
    for _ in range(8):
        pieces.append(slice(start, start + n))
        start += n
    variation = slice(start, start + n - 1)
    start += n - 1
    return Index(n, *pieces, variation, start, start + 1)


def metric_vector(df: pd.DataFrame) -> dict[str, float]:
    net = df["NetGridImport_MW"].to_numpy(float)
    return {
        "Cost_CNY": float((df["GridPurchase_MW"] * df["ElectricityPrice_CNY_per_MWh"]
                           - df["GridSell_MW"] * df["SellPrice_CNY_per_MWh"]).sum()),
        "Carbon_tCO2": float((df["GridPurchase_MW"] * df["CarbonIntensity_tCO2_per_MWh"]).sum()),
        # “峰值净购电”只统计向电网净取电；净售电不应把峰值写成负数。
        "SumRegionalPeak_MW": float(max(0.0, net.max())),
        "SumRegionalVariation_MWh": float(np.abs(np.diff(net)).sum()),
        "RegionalPositivePeak_MW": float(max(0.0, net.max())),
    }


def objective_coefficients(
    idx: Index, df: pd.DataFrame, objective: str, weights: dict[str, float] | None = None,
) -> np.ndarray:
    """返回一个目标的线性系数；不含吞吐惩罚，便于词典序二阶段锁定。"""
    p = df["ElectricityPrice_CNY_per_MWh"].to_numpy(float)
    sell_p = df["SellPrice_CNY_per_MWh"].to_numpy(float)
    carbon = df["CarbonIntensity_tCO2_per_MWh"].to_numpy(float)
    c = np.zeros(idx.total)
    if objective == "cost":
        c[idx.grid] = p
        c[idx.sell] = -sell_p
    elif objective == "carbon":
        c[idx.grid] = carbon
    elif objective == "peak":
        c[idx.peak] = 1.0
    elif objective == "volatility":
        c[idx.variation] = 1.0
    elif objective == "balanced":
        assert weights is not None
        c[idx.grid] += weights["Cost_CNY"] * p + weights["Carbon_tCO2"] * carbon
        c[idx.sell] += -weights["Cost_CNY"] * sell_p
        c[idx.peak] += weights["SumRegionalPeak_MW"]
        c[idx.variation] += weights["SumRegionalVariation_MWh"]
    else:
        raise ValueError(f"未知策略 {objective}")
    return c


def make_problem(df: pd.DataFrame, storage: pd.Series, objective: str, weights: dict[str, float] | None = None):
    """构造单区域 LP。以微小吞吐项消除退化解，随后审计无同时充放电。"""
    n = len(df)
    idx = build_index(n)
    renewable = df["AvailableRenewable_MW"].to_numpy(float)
    load = df["Q3_Facility_Load_MW"].to_numpy(float)
    c = objective_coefficients(idx, df, objective, weights)

    # 设施供需平衡和可再生能源来源分配，均为每小时一条等式。
    aeq = lil_matrix((3 * n, idx.total), dtype=float)
    beq = np.zeros(3 * n)
    eta_c = float(storage["ChargeEfficiency"])
    eta_d = float(storage["DischargeEfficiency"])
    initial = float(storage["InitialSOC_MWh"])
    for t in range(n):
        # GridPurchase + renewable direct use + discharge = fixed load + grid charge
        aeq[t, idx.grid.start + t] = 1
        aeq[t, idx.ren_load.start + t] = 1
        aeq[t, idx.discharge.start + t] = 1
        aeq[t, idx.grid_charge.start + t] = -1
        beq[t] = load[t]
        # renewable = direct use + renewable charge + sell + curtail
        row = n + t
        aeq[row, idx.ren_load.start + t] = 1
        aeq[row, idx.ren_charge.start + t] = 1
        aeq[row, idx.sell.start + t] = 1
        aeq[row, idx.curtail.start + t] = 1
        beq[row] = renewable[t]
        # SOC is end-of-hour state; InitialSOC is state before hour 0.
        row = 2 * n + t
        aeq[row, idx.soc.start + t] = 1
        if t > 0:
            aeq[row, idx.soc.start + t - 1] = -1
        aeq[row, idx.ren_charge.start + t] = -eta_c
        aeq[row, idx.grid_charge.start + t] = -eta_c
        aeq[row, idx.discharge.start + t] = 1.0 / eta_d
        beq[row] = initial if t == 0 else 0.0

    # Peak-net-purchase epigraph and total-variation linearization.
    aub = lil_matrix((1 + 2 * (n - 1), idx.total), dtype=float)
    bub = np.zeros(1 + 2 * (n - 1))
    for t in range(n):
        # grid purchase - renewable-origin grid sale <= regional peak.
        if t == 0:
            continue
    # Peak inequality for every t is appended separately below for clarity.
    aub = lil_matrix((3 * n + 2 * (n - 1), idx.total), dtype=float)
    bub = np.zeros(3 * n + 2 * (n - 1))
    for t in range(n):
        aub[t, idx.grid.start + t] = 1
        aub[t, idx.sell.start + t] = -1
        aub[t, idx.peak] = -1
        # Both grid and renewable charging occupy the same physical charging converter.
        row = n + t
        aub[row, idx.ren_charge.start + t] = 1
        aub[row, idx.grid_charge.start + t] = 1
        bub[row] = float(storage["MaxChargePower_MW"])
        # GridCharge is a component of total grid purchase, so grid-to-load cannot be negative.
        row = 2 * n + t
        aub[row, idx.grid_charge.start + t] = 1
        aub[row, idx.grid.start + t] = -1
    for t in range(1, n):
        row = 3 * n + 2 * (t - 1)
        # (net_t-net_{t-1}) <= variation_t
        aub[row, idx.grid.start + t] = 1
        aub[row, idx.sell.start + t] = -1
        aub[row, idx.grid.start + t - 1] = -1
        aub[row, idx.sell.start + t - 1] = 1
        aub[row, idx.variation.start + t - 1] = -1
        # (net_{t-1}-net_t) <= variation_t
        aub[row + 1, idx.grid.start + t] = -1
        aub[row + 1, idx.sell.start + t] = 1
        aub[row + 1, idx.grid.start + t - 1] = 1
        aub[row + 1, idx.sell.start + t - 1] = -1
        aub[row + 1, idx.variation.start + t - 1] = -1

    cap = float(storage["StorageCapacity_MWh"])
    min_soc = float(storage["MinSOC_MWh"])
    bounds: list[tuple[float | None, float | None]] = []
    bounds += [(0, float(storage["MaxGridImport_MW"]))] * n
    bounds += [(0, None)] * n  # renewable direct use
    bounds += [(0, float(storage["MaxChargePower_MW"]))] * n
    bounds += [(0, float(storage["MaxChargePower_MW"]))] * n
    bounds += [(0, float(storage["MaxDischargePower_MW"]))] * n
    bounds += [(0, min(float(storage["SellLimit_MW"]), float(storage["MaxGridExport_MW"])))] * n
    bounds += [(0, None)] * n
    bounds += [(min_soc, cap)] * n
    bounds += [(0, None)] * (n - 1)
    bounds += [(0, float(storage["MaxGridImport_MW"]))]
    # At the terminal state the store must be replenished, not merely remain above MinSOC.
    bounds[idx.soc.start + n - 1] = (max(min_soc, initial), cap)
    return c, aeq.tocsr(), beq, aub.tocsr(), bub, bounds, idx


def solve_region(df: pd.DataFrame, storage: pd.Series, objective: str, weights: dict[str, float] | None = None) -> pd.DataFrame:
    c, aeq, beq, aub, bub, bounds, idx = make_problem(df, storage, objective, weights)
    # 四个锚点采用同一词典序去退化规则：先固定主目标，再依次改善其余指标。
    # 否则锚点的非主目标值可能只是众多同优解中的任意代表，扭曲收益矩阵的跨度。
    stage_objectives = (
        (objective,) + tuple(name for name in ANCHOR_TIEBREAK_ORDER if name != objective)
        if objective in ANCHOR_TIEBREAK_ORDER else (objective,)
    )
    cut_rows: list[csr_matrix] = []
    cut_bounds: list[float] = []
    for stage in stage_objectives:
        c_stage = c if stage == objective else objective_coefficients(idx, df, stage)
        result = linprog(
            c_stage,
            A_ub=vstack([aub, *cut_rows], format="csr") if cut_rows else aub,
            b_ub=np.r_[bub, cut_bounds] if cut_bounds else bub,
            A_eq=aeq, b_eq=beq, bounds=bounds, method="highs",
        )
        if not result.success:
            raise RuntimeError(f"{storage['Region']} / {objective} / {stage} 求解失败：{result.message}")
        # 采用统一相对/绝对 ε，避免理论最优值为零时把 HiGHS 的浮点残差误判为不可行。
        tolerance = max(1e-6, abs(float(result.fun)) * 1e-8)
        cut_rows.append(csr_matrix(c_stage.reshape(1, -1)))
        cut_bounds.append(float(result.fun) + tolerance)
    # 最后才以最小总吞吐选择同优解，消除无意义的充放电循环。
    throughput = np.zeros(idx.total)
    throughput[idx.ren_charge] = 1.0
    throughput[idx.grid_charge] = 1.0
    throughput[idx.discharge] = 1.0
    result_2 = linprog(
        throughput,
        A_ub=vstack([aub, *cut_rows], format="csr"), b_ub=np.r_[bub, cut_bounds],
        A_eq=aeq, b_eq=beq, bounds=bounds, method="highs",
    )
    if not result_2.success:
        raise RuntimeError(f"{storage['Region']} / {objective} 的最少吞吐二阶段求解失败：{result_2.message}")
    x = result_2.x
    out = df[["Hour", "Region", "ElectricityPrice_CNY_per_MWh", "SellPrice_CNY_per_MWh",
              "CarbonIntensity_tCO2_per_MWh", "AvailableRenewable_MW", "Q3_Facility_Load_MW"]].copy()
    out["GridPurchase_MW"] = x[idx.grid]
    out["UsedRenewable_MW"] = x[idx.ren_load]
    out["RenewableCharge_MW"] = x[idx.ren_charge]
    out["GridCharge_MW"] = x[idx.grid_charge]
    out["ChargePower_MW"] = x[idx.ren_charge] + x[idx.grid_charge]
    out["DischargePower_MW"] = x[idx.discharge]
    out["GridSell_MW"] = x[idx.sell]
    out["Curtailment_MW"] = x[idx.curtail]
    out["SOC_MWh"] = x[idx.soc]
    out["NetGridImport_MW"] = x[idx.grid] - x[idx.sell]
    out["Policy"] = objective
    return out


def system_metrics(solution: pd.DataFrame) -> tuple[pd.DataFrame, dict[str, float]]:
    regional = []
    for region, g in solution.groupby("Region", sort=True):
        row = metric_vector(g.sort_values("Hour"))
        row["Region"] = region
        row["TerminalSOC_MWh"] = float(g.loc[g.Hour.eq(2406), "SOC_MWh"].iloc[0])
        regional.append(row)
    regional_df = pd.DataFrame(regional)
    hourly = solution.groupby("Hour", as_index=False)["NetGridImport_MW"].sum().sort_values("Hour")
    result = {
        "Cost_CNY": float(regional_df["Cost_CNY"].sum()),
        "Carbon_tCO2": float(regional_df["Carbon_tCO2"].sum()),
        "SumRegionalPeak_MW": float(regional_df["SumRegionalPeak_MW"].sum()),
        "SumRegionalVariation_MWh": float(regional_df["SumRegionalVariation_MWh"].sum()),
        "MaxRegionalPositivePeak_MW": float(regional_df["SumRegionalPeak_MW"].max()),
        "SystemSynchronousNetPurchasePeak_MW": float(max(0.0, hourly["NetGridImport_MW"].max())),
        "SystemVariation_MWh": float(np.abs(np.diff(hourly["NetGridImport_MW"].to_numpy(float))).sum()),
        "RenewableUtilization": float(
            (solution["UsedRenewable_MW"].sum() + solution["RenewableCharge_MW"].sum()
             + solution["GridSell_MW"].sum()) / solution["AvailableRenewable_MW"].sum()
        ),
    }
    return regional_df, result


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--data-dir", type=Path, default=input_audit.DEFAULT_DATA_DIR)
    args = parser.parse_args()
    for path in (TABLE_DIR, PROCESSED_DIR, AUDIT_DIR):
        path.mkdir(parents=True, exist_ok=True)

    region_time, storage, gpu = input_audit.load_inputs(args.data_dir)
    fixed, _ = input_audit.make_q3_load_table(region_time, gpu)
    store = storage.set_index("Region", drop=False)
    regions = sorted(fixed.Region.unique())

    solutions: dict[str, pd.DataFrame] = {}
    payoff_rows: list[dict[str, float | str]] = []
    for policy in POLICIES[:-1]:
        solution = pd.concat([
            solve_region(fixed.loc[fixed.Region.eq(region)].sort_values("Hour"), store.loc[region], policy)
            for region in regions
        ], ignore_index=True)
        solutions[policy] = solution
        _, metrics = system_metrics(solution)
        payoff_rows.append({"Policy": policy, **metrics})
    payoff = pd.DataFrame(payoff_rows)
    ideal = {metric: float(payoff[metric].min()) for metric in METRIC_COLUMNS}
    raw_span = {metric: float(payoff[metric].max()) - ideal[metric] for metric in METRIC_COLUMNS}
    # 若某指标在所有单目标锚点中均为同一值，它不能区分折中方案；保留为评价指标，
    # 但不人为赋予放大的权重。
    scale = {metric: raw_span[metric] for metric in METRIC_COLUMNS}
    weights = {metric: (1.0 / raw_span[metric] if raw_span[metric] > 1e-7 else 0.0) for metric in METRIC_COLUMNS}
    balanced = pd.concat([
        solve_region(fixed.loc[fixed.Region.eq(region)].sort_values("Hour"), store.loc[region], "balanced", weights)
        for region in regions
    ], ignore_index=True)
    solutions["balanced"] = balanced
    _, balanced_metrics = system_metrics(balanced)
    payoff = pd.concat([payoff, pd.DataFrame([{"Policy": "balanced", **balanced_metrics}])], ignore_index=True)
    payoff.to_csv(TABLE_DIR / "q3_policy_payoff_table.csv", index=False, encoding="utf-8-sig")

    # Official existing operation is a comparison baseline only; it fails the terminal SOC rule in three regions.
    baseline = fixed.copy()
    baseline["NetGridImport_MW"] = baseline["NetGridImport_MW"]
    baseline_metrics = {
        "Policy": "official_existing_baseline_infeasible_terminal_soc",
        "Cost_CNY": float((baseline.GridPurchase_MW * baseline.ElectricityPrice_CNY_per_MWh
                           - baseline.GridSell_MW * baseline.SellPrice_CNY_per_MWh).sum()),
        "Carbon_tCO2": float((baseline.GridPurchase_MW * baseline.CarbonIntensity_tCO2_per_MWh).sum()),
        "SumRegionalPeak_MW": float(sum(max(0.0, g["NetGridImport_MW"].max()) for _, g in baseline.groupby("Region"))),
        "SumRegionalVariation_MWh": float(sum(
            np.abs(np.diff(g.sort_values("Hour")["NetGridImport_MW"].to_numpy(float))).sum()
            for _, g in baseline.groupby("Region")
        )),
        "MaxRegionalPositivePeak_MW": float(max(max(0.0, g["NetGridImport_MW"].max()) for _, g in baseline.groupby("Region"))),
        "SystemSynchronousNetPurchasePeak_MW": float(max(0.0, baseline.groupby("Hour")["NetGridImport_MW"].sum().max())),
        "SystemVariation_MWh": float(np.abs(np.diff(baseline.groupby("Hour")["NetGridImport_MW"].sum().to_numpy(float))).sum()),
        "RenewableUtilization": float((baseline.UsedRenewable_MW.sum() + baseline.RenewableCharge_MW.sum()
                                        + baseline.GridSell_MW.sum()) / baseline.AvailableRenewable_MW.sum()),
    }
    comparison = pd.concat([pd.DataFrame([baseline_metrics]), payoff], ignore_index=True)
    for metric in METRIC_COLUMNS + ("MaxRegionalPositivePeak_MW", "SystemSynchronousNetPurchasePeak_MW", "SystemVariation_MWh"):
        base = float(baseline_metrics[metric])
        comparison[f"Delta_vs_Official_{metric}"] = comparison[metric] - base
        comparison[f"Change_vs_Official_pct_{metric}"] = np.where(abs(base) > 1e-9, (comparison[metric] - base) / base * 100, np.nan)
    comparison.to_csv(TABLE_DIR / "q3_scheme_comparison.csv", index=False, encoding="utf-8-sig")

    # 附件原始基线不能通过终端 SOC 约束，但题面要求仍需给出优化前后的重算对照。
    # 故单列五项指标，并显式标记其仅为运行状态对照而非可行竞争方案。
    five_metrics = [
        ("NetOperatingCost_CNY", "净运行成本（CNY）", "Cost_CNY"),
        ("PurchaseCarbon_tCO2", "购电碳排（tCO2）", "Carbon_tCO2"),
        ("SumRegionalPositivePeak_MW", "六区域峰值净购电功率之和（MW）", "SumRegionalPeak_MW"),
        ("MaxRegionalPositivePeak_MW", "六区域最大单区峰值净购电功率（MW）", "MaxRegionalPositivePeak_MW"),
        ("SystemSynchronousNetPurchasePeak_MW", "系统同时净购电峰值（MW）", "SystemSynchronousNetPurchasePeak_MW"),
        ("SumRegionalNetPurchaseVariation_MWh", "六区域净购电总波动（MWh）", "SumRegionalVariation_MWh"),
        ("RenewableUtilization", "新能源利用率", "RenewableUtilization"),
    ]
    balanced_row = comparison.loc[comparison.Policy.eq("balanced")].iloc[0]
    rows = []
    for key, label, source in five_metrics:
        base_value = float(baseline_metrics[source])
        opt_value = float(balanced_row[source])
        rows.append({
            "MetricKey": key,
            "Metric": label,
            "AttachmentBaseline": base_value,
            "BalancedPlan": opt_value,
            "AbsoluteChange": opt_value - base_value,
            "RelativeChange_pct": (opt_value - base_value) / abs(base_value) * 100 if abs(base_value) > 1e-9 else np.nan,
            "BaselineFeasibilityNote": "原始运行对照；RegionD--F终端SOC低于InitialSOC，不属于本问统一约束下的可行解",
        })
    pd.DataFrame(rows).to_csv(TABLE_DIR / "q3_attachment_baseline_vs_balanced.csv", index=False, encoding="utf-8-sig")

    # Formal strategy is the dimensionless balanced compromise derived from the four exact payoff anchors.
    solution = solutions["balanced"]
    regional_metrics, _ = system_metrics(solution)
    regional_metrics.to_csv(TABLE_DIR / "q3_balanced_regional_metrics.csv", index=False, encoding="utf-8-sig")
    solution.to_csv(PROCESSED_DIR / "q3_balanced_dispatch.csv", index=False, encoding="utf-8-sig")

    audit_rows = []
    for region, g in solution.groupby("Region", sort=True):
        s = store.loc[region]
        load_res = g.GridPurchase_MW + g.UsedRenewable_MW + g.DischargePower_MW - g.Q3_Facility_Load_MW - g.GridCharge_MW
        renewable_res = g.AvailableRenewable_MW - g.UsedRenewable_MW - g.RenewableCharge_MW - g.GridSell_MW - g.Curtailment_MW
        audit_rows.append({
            "Region": region,
            "MaxAbsLoadBalanceResidual_MW": float(np.abs(load_res).max()),
            "MaxAbsRenewableBalanceResidual_MW": float(np.abs(renewable_res).max()),
            "MinSOC_MWh": float(g.SOC_MWh.min()),
            "RequiredMinSOC_MWh": float(s.MinSOC_MWh),
            "TerminalSOC_MWh": float(g.loc[g.Hour.eq(2406), "SOC_MWh"].iloc[0]),
            "InitialSOC_MWh": float(s.InitialSOC_MWh),
            "TerminalSOC_OK": bool(g.loc[g.Hour.eq(2406), "SOC_MWh"].iloc[0] + 1e-7 >= s.InitialSOC_MWh),
            "MaxCharge_MW": float(g.ChargePower_MW.max()),
            "ChargeLimit_MW": float(s.MaxChargePower_MW),
            "MaxDischarge_MW": float(g.DischargePower_MW.max()),
            "DischargeLimit_MW": float(s.MaxDischargePower_MW),
            "MaxGridPurchase_MW": float(g.GridPurchase_MW.max()),
            "GridImportLimit_MW": float(s.MaxGridImport_MW),
            "MaxGridChargeMinusPurchase_MW": float((g.GridCharge_MW - g.GridPurchase_MW).max()),
            "MaxGridSell_MW": float(g.GridSell_MW.max()),
            "GridExportLimit_MW": float(min(s.SellLimit_MW, s.MaxGridExport_MW)),
            "MaxSimultaneousChargeDischarge_MW": float(np.minimum(g.ChargePower_MW, g.DischargePower_MW).max()),
        })
    audit_df = pd.DataFrame(audit_rows)
    if float(audit_df["MaxSimultaneousChargeDischarge_MW"].max()) > 1e-5:
        raise RuntimeError("二阶段最少吞吐后仍存在同时充放电，正式方案不得输出")
    audit_df.to_csv(TABLE_DIR / "q3_balanced_constraint_audit.csv", index=False, encoding="utf-8-sig")
    manifest = {
        "question": "Q3_storage_coordination",
        "formal_policy": "balanced_payoff_normalized_weighted_sum",
        "fixed_load": "(Baseline_AI_IT_Load_MW+NonAI_IT_Load_MW)*official PUE",
        "decision_variables": ["GridPurchase", "UsedRenewable", "RenewableCharge", "GridCharge", "Discharge", "GridSell", "Curtailment", "SOC"],
        "objectives": list(METRIC_COLUMNS),
        "payoff_anchors": list(POLICIES[:-1]),
        "anchor_tie_break_rule": "在主目标最优容差内，按 cost->carbon->peak->volatility 的固定词典序优化其余指标，最后最小化总充放电吞吐",
        "balanced_tie_break_rule": "在归一化平衡目标最优容差内最小化总充放电吞吐",
        "normalization_scale": scale,
        "weights": weights,
        "terminal_soc_all_pass": bool(audit_df.TerminalSOC_OK.all()),
        "max_simultaneous_charge_discharge_MW": float(audit_df.MaxSimultaneousChargeDischarge_MW.max()),
        "official_baseline_terminal_soc_status": "comparison_only_infeasible_for_D_E_F",
    }
    (AUDIT_DIR / "q3_formal_artifact_manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(manifest, ensure_ascii=False, indent=2))
    print("\n平衡方案汇总：")
    print(comparison.loc[comparison.Policy.eq("balanced")].to_string(index=False))


if __name__ == "__main__":
    main()
