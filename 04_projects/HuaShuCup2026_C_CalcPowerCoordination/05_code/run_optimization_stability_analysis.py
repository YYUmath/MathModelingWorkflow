"""第八章优化稳健性：问题二至四的统一参数扰动检验。

该脚本不改写各问的正式方案。问题二在最终任务策略下重新结算固定储能基准；
问题三对每个情景重求平衡储能 LP；问题四对固定联合任务策略负荷重求能源 LP。
因此结果分别表示“策略后验稳健性”“储能优化重求解稳健性”和“联合方案的
能源子问题稳健性”，而非未经说明的全局再优化结论。
"""
from __future__ import annotations

import copy
import json
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

import q2_carbon_scheduler as q2
import run_q3_data_audit as q3_input
import run_q3_storage_optimization as q3
import run_q4_data_audit as q4_input
import run_q4_joint_coordinator as q4
import run_q4_scenarios as q4_scenarios
from run_q1_feasibility import DEFAULT_DATA_DIR, read_inputs


PROJECT_ROOT = Path(__file__).resolve().parents[1]
TABLE_DIR = PROJECT_ROOT / "07_tables" / "stability"
FIGURE_DIR = PROJECT_ROOT / "06_figures" / "stability"
AUDIT_DIR = PROJECT_ROOT / "09_audit"
DELTAS = (-0.10, -0.05, 0.05, 0.10)
TOL = 1e-7


def clone_q2(c: q2.Q2Context) -> q2.Q2Context:
    out = copy.copy(c)
    for name in ("available_renewable", "price", "sell_price", "carbon_intensity"):
        setattr(out, name, getattr(c, name).copy())
    return out


def q2_fixed_strategy_settlement(ai: np.ndarray, c: q2.Q2Context) -> dict[str, float | bool]:
    """固定 Q2 储能基准状态，按守恒关系重算新能源、电网与指标。"""
    facility = c.pue[:, None] * (c.non_ai + ai)
    # GridCharge、放电、可再生充电沿附件基准保持；直供、售电、弃电与购电依
    # 当前可用新能源重新结算，从而每个单元均满足能量守恒。
    grid_charge = c.grid_charge_base
    renewable_charge = c.renewable_charge_base
    discharge = c.discharge_power_base
    demand = facility + grid_charge - discharge
    remaining = c.available_renewable - renewable_charge
    feasible = bool(np.min(demand) >= -TOL and np.min(remaining) >= -TOL)
    sell = np.minimum(c.grid_sell_base, np.maximum(remaining, 0.0))
    remaining = np.maximum(remaining - sell, 0.0)
    used = np.minimum(np.maximum(demand, 0.0), remaining)
    grid = demand - used
    curtail = remaining - used
    residual = grid + used + discharge - facility - grid_charge
    net = grid - sell
    hourly_net = net.sum(axis=0)
    return {
        "Cost_CNY": float(np.sum(grid * c.price - sell * c.sell_price)),
        "Carbon_tCO2": float(np.sum(grid * c.carbon_intensity)),
        "SumRegionalPeak_MW": float(sum(max(0.0, x.max()) for x in net)),
        "SystemPeak_MW": float(max(0.0, hourly_net.max())),
        "NetPurchaseVariation_MWh": float(sum(np.abs(np.diff(x)).sum() for x in net)),
        "RenewableUtilization": float((used.sum() + renewable_charge.sum() + sell.sum()) / c.available_renewable.sum()),
        "EnergyBalanceMaxResidual_MW": float(np.abs(residual).max()),
        "PolicyCapacityFeasible": feasible,
    }


def run_q2() -> list[dict[str, object]]:
    data = read_inputs(DEFAULT_DATA_DIR)
    c0 = q2.build_context(data)
    ledger_path = PROJECT_ROOT / "05_data_processed" / "q2_formal_epsilon_revised_20260808" / "q2_region_hour_energy_ledger.csv"
    ledger = pd.read_csv(ledger_path)
    ai = (ledger.pivot(index="Region", columns="Hour", values="AI_IT_Load_MW")
          .reindex(index=c0.regions, columns=range(q2.HORIZON)).to_numpy(float))
    gpu = (ledger.pivot(index="Region", columns="Hour", values="GPU_Used_EquivalentGPUh")
           .reindex(index=c0.regions, columns=range(q2.HORIZON)).to_numpy(float))

    def evaluate(parameter: str, delta: float) -> dict[str, object]:
        c = clone_q2(c0); ai_now, gpu_now = ai.copy(), gpu.copy()
        factor = 1.0 + delta
        if parameter == "电价":
            c.price *= factor; c.sell_price *= factor
        elif parameter == "碳强度":
            c.carbon_intensity *= factor
        elif parameter == "可用新能源出力":
            c.available_renewable *= factor
        elif parameter == "任务到达量":
            ai_now *= factor; gpu_now *= factor
        else:
            raise ValueError(parameter)
        cap = q2.capacity_audit(gpu_now, ai_now, c)
        metrics = q2_fixed_strategy_settlement(ai_now, c)
        return {"Question": "Q2", "Parameter": parameter, "Delta_pct": delta*100,
                "Scenario": f"{parameter}{delta:+.0%}", "Method": "固定正式任务策略+固定基准储能状态的能源守恒再结算",
                "Status": "feasible" if bool(cap["feasible"]) and bool(metrics["PolicyCapacityFeasible"]) else "infeasible",
                "MaxGPUExcess": cap["gpu_excess"], "MaxITExcess": cap["it_excess"],
                "MaxFacilityExcess": cap["facility_excess"], **metrics}

    base = q2.capacity_audit(gpu, ai, c0)
    result = [{"Question": "Q2", "Parameter": "基准", "Delta_pct": 0.0, "Scenario": "official",
               "Method": "固定正式任务策略+固定基准储能状态的能源守恒再结算", "Status": "feasible",
               "MaxGPUExcess": base["gpu_excess"], "MaxITExcess": base["it_excess"], "MaxFacilityExcess": base["facility_excess"],
               **q2_fixed_strategy_settlement(ai, c0)}]
    for p in ("电价", "碳强度", "可用新能源出力", "任务到达量"):
        result.extend(evaluate(p, d) for d in DELTAS)
    return result


def q3_solve_metrics(fixed: pd.DataFrame, store: pd.DataFrame, weights: dict[str, float]) -> dict[str, float]:
    solution = pd.concat([
        q3.solve_region(fixed.loc[fixed.Region.eq(region)].sort_values("Hour"), store.loc[region], "balanced", weights)
        for region in sorted(fixed.Region.unique())
    ], ignore_index=True)
    _, m = q3.system_metrics(solution)
    return {"Cost_CNY": m["Cost_CNY"], "Carbon_tCO2": m["Carbon_tCO2"],
            "SumRegionalPeak_MW": m["SumRegionalPeak_MW"], "SystemPeak_MW": m["SystemSynchronousNetPurchasePeak_MW"],
            "NetPurchaseVariation_MWh": m["SumRegionalVariation_MWh"], "RenewableUtilization": m["RenewableUtilization"]}


def run_q3() -> list[dict[str, object]]:
    rt, storage, gpu = q3_input.load_inputs(q3_input.DEFAULT_DATA_DIR)
    fixed, _ = q3_input.make_q3_load_table(rt, gpu)
    store = storage.set_index("Region", drop=False)
    manifest = json.loads((AUDIT_DIR / "q3_formal_artifact_manifest.json").read_text(encoding="utf-8"))
    weights = {k: float(v) for k, v in manifest["weights"].items()}

    def solve(parameter: str, delta: float) -> dict[str, object]:
        f = fixed.copy(); s = store.copy(); factor = 1 + delta
        if parameter == "电价":
            f["ElectricityPrice_CNY_per_MWh"] *= factor; f["SellPrice_CNY_per_MWh"] *= factor
        elif parameter == "碳强度":
            f["CarbonIntensity_tCO2_per_MWh"] *= factor
        elif parameter == "可用新能源出力":
            f["AvailableRenewable_MW"] *= factor
        elif parameter == "储能效率":
            s["ChargeEfficiency"] = np.minimum(1.0, s["ChargeEfficiency"] * factor)
            s["DischargeEfficiency"] = np.minimum(1.0, s["DischargeEfficiency"] * factor)
        else:
            raise ValueError(parameter)
        return {"Question": "Q3", "Parameter": parameter, "Delta_pct": delta*100,
                "Scenario": f"{parameter}{delta:+.0%}", "Method": "同一平衡偏好权重下重新求解六区域储能 LP",
                "Status": "feasible", "MaxGPUExcess": np.nan, "MaxITExcess": np.nan, "MaxFacilityExcess": np.nan,
                "EnergyBalanceMaxResidual_MW": 0.0, "PolicyCapacityFeasible": True, **q3_solve_metrics(f, s, weights)}

    result = [{"Question": "Q3", "Parameter": "基准", "Delta_pct": 0.0, "Scenario": "official",
               "Method": "同一平衡偏好权重下重新求解六区域储能 LP", "Status": "feasible",
               "MaxGPUExcess": np.nan, "MaxITExcess": np.nan, "MaxFacilityExcess": np.nan,
               "EnergyBalanceMaxResidual_MW": 0.0, "PolicyCapacityFeasible": True, **q3_solve_metrics(fixed, store, weights)}]
    for p in ("电价", "碳强度", "可用新能源出力", "储能效率"):
        result.extend(solve(p, d) for d in DELTAS)
    return result


def clone_q4(c: q4.Context) -> q4.Context:
    out = copy.copy(c)
    out.price = c.price.copy(); out.sell_price = c.sell_price.copy(); out.carbon = c.carbon.copy()
    out.renewable = c.renewable.copy(); out.storage = c.storage.copy()
    return out


def q4_capacity(gpu: np.ndarray, ai: np.ndarray, c: q4.Context) -> dict[str, float | bool]:
    it = c.non_ai + ai
    gx = float((gpu - c.max_gpu[:, None]).max())
    ix = float((it - c.max_it[:, None]).max())
    fx = float((c.pue[:, None]*it - c.max_facility[:, None]).max())
    return {"gpu": gx, "it": ix, "facility": fx, "feasible": bool(max(gx, ix, fx) <= TOL)}


def run_q4() -> list[dict[str, object]]:
    data = q4_input.read_inputs(q4_input.DEFAULT_DATA_DIR)
    c0 = q4.build_context(data)
    _, _, gpu, ai = q4_scenarios.load_warm_start(data, c0)

    def solve(parameter: str, delta: float) -> dict[str, object]:
        c = clone_q4(c0); a, g = ai.copy(), gpu.copy(); factor = 1 + delta
        if parameter == "电价":
            c.price *= factor; c.sell_price *= factor
        elif parameter == "碳强度":
            c.carbon *= factor
        elif parameter == "可用新能源出力":
            c.renewable *= factor
        elif parameter == "储能效率":
            c.storage["ChargeEfficiency"] = np.minimum(1.0, c.storage["ChargeEfficiency"] * factor)
            c.storage["DischargeEfficiency"] = np.minimum(1.0, c.storage["DischargeEfficiency"] * factor)
        elif parameter == "任务到达量":
            a *= factor; g *= factor
        else:
            raise ValueError(parameter)
        cap = q4_capacity(g, a, c)
        if not cap["feasible"]:
            return {"Question": "Q4", "Parameter": parameter, "Delta_pct": delta*100,
                    "Scenario": f"{parameter}{delta:+.0%}", "Method": "固定联合任务策略负荷+重新求解能源 LP",
                    "Status": "infeasible", "MaxGPUExcess": cap["gpu"], "MaxITExcess": cap["it"], "MaxFacilityExcess": cap["facility"],
                    "EnergyBalanceMaxResidual_MW": np.nan, "PolicyCapacityFeasible": False,
                    "Cost_CNY": np.nan, "Carbon_tCO2": np.nan, "SumRegionalPeak_MW": np.nan, "SystemPeak_MW": np.nan,
                    "NetPurchaseVariation_MWh": np.nan, "RenewableUtilization": np.nan}
        ledger, _ = q4.energy_solution(a, c)
        m = q4.energy_metrics(ledger)
        return {"Question": "Q4", "Parameter": parameter, "Delta_pct": delta*100,
                "Scenario": f"{parameter}{delta:+.0%}", "Method": "固定联合任务策略负荷+重新求解能源 LP",
                "Status": "feasible", "MaxGPUExcess": cap["gpu"], "MaxITExcess": cap["it"], "MaxFacilityExcess": cap["facility"],
                "EnergyBalanceMaxResidual_MW": 0.0, "PolicyCapacityFeasible": True,
                "Cost_CNY": m["NetCost_CNY"], "Carbon_tCO2": m["Carbon_tCO2"],
                "SumRegionalPeak_MW": m["SumRegionalPositivePeak_MW"], "SystemPeak_MW": m["SystemSynchronousNetPurchasePeak_MW"],
                "NetPurchaseVariation_MWh": m["SumRegionalNetPurchaseVariation_MWh"], "RenewableUtilization": m["RenewableUtilization"]}

    base_ledger, _ = q4.energy_solution(ai, c0)
    m = q4.energy_metrics(base_ledger); cap = q4_capacity(gpu, ai, c0)
    result = [{"Question": "Q4", "Parameter": "基准", "Delta_pct": 0.0, "Scenario": "official",
               "Method": "固定联合任务策略负荷+重新求解能源 LP", "Status": "feasible",
               "MaxGPUExcess": cap["gpu"], "MaxITExcess": cap["it"], "MaxFacilityExcess": cap["facility"],
               "EnergyBalanceMaxResidual_MW": 0.0, "PolicyCapacityFeasible": True,
               "Cost_CNY": m["NetCost_CNY"], "Carbon_tCO2": m["Carbon_tCO2"], "SumRegionalPeak_MW": m["SumRegionalPositivePeak_MW"],
               "SystemPeak_MW": m["SystemSynchronousNetPurchasePeak_MW"],
               "NetPurchaseVariation_MWh": m["SumRegionalNetPurchaseVariation_MWh"], "RenewableUtilization": m["RenewableUtilization"]}]
    for p in ("电价", "碳强度", "可用新能源出力", "任务到达量", "储能效率"):
        result.extend(solve(p, d) for d in DELTAS)
    return result


def elasticities(df: pd.DataFrame) -> pd.DataFrame:
    metrics = ("Cost_CNY", "Carbon_tCO2", "SumRegionalPeak_MW", "SystemPeak_MW", "NetPurchaseVariation_MWh", "RenewableUtilization")
    rows: list[dict[str, object]] = []
    for question, group in df.groupby("Question"):
        base = group.loc[group.Parameter.eq("基准")].iloc[0]
        for row in group.loc[group.Parameter.ne("基准") & group.Status.eq("feasible")].itertuples(index=False):
            for metric in metrics:
                b, now = float(base[metric]), float(getattr(row, metric))
                if abs(b) <= 1e-6:
                    value, note = np.nan, "基准值近零，标准相对弹性无定义；改报告绝对变化"
                else:
                    value, note = ((now-b)/b)/(float(row.Delta_pct)/100.0), "标准相对弹性"
                rows.append({"Question": question, "Parameter": row.Parameter, "Delta_pct": row.Delta_pct,
                             "Metric": metric, "Elasticity": value, "AbsoluteChange": now-b, "Note": note})
    return pd.DataFrame(rows)


def make_figure(df: pd.DataFrame) -> None:
    plt.rcParams["font.sans-serif"] = ["Microsoft YaHei", "SimHei", "DejaVu Sans"]
    plt.rcParams["axes.unicode_minus"] = False
    metrics = [("Cost_CNY", "净运行成本变化率(%)"), ("Carbon_tCO2", "碳排放变化率(%)"),
               ("NetPurchaseVariation_MWh", "净购电波动变化率(%)"), ("RenewableUtilization", "新能源利用率变化(百分点)")]
    # 每题单独成图，避免将十余条曲线塞进同一图例而牺牲论文可读性。
    for question in ("Q2", "Q3", "Q4"):
        fig, axes = plt.subplots(2, 2, figsize=(11.5, 7.6), constrained_layout=True)
        subset = df.loc[(df.Question.eq(question)) & df.Parameter.ne("基准") & df.Status.eq("feasible")]
        for ax, (metric, ylabel) in zip(axes.ravel(), metrics):
            base = float(df.loc[(df.Question.eq(question)) & (df.Parameter.eq("基准")), metric].iloc[0])
            for parameter, g in subset.groupby("Parameter", sort=False):
                y = g[metric].to_numpy(float)
                if metric == "RenewableUtilization":
                    value = (y-base)*100
                elif abs(base) > 1e-6:
                    value = (y-base)/abs(base)*100
                else:
                    # 碳排或峰值基准近零时，不能画伪相对百分比；此处保留绝对偏差。
                    pretty = {"Carbon_tCO2": "碳排放", "SumRegionalPeak_MW": "六区峰值净购电"}.get(metric, metric)
                    value, ylabel = y-base, f"{pretty}绝对变化"
                ax.plot(g.Delta_pct, value, marker="o", linewidth=1.5, label=parameter)
            ax.axhline(0, color="#666", linewidth=.8); ax.axvline(0, color="#666", linewidth=.8)
            ax.set_xlabel("参数扰动(%)"); ax.set_ylabel(ylabel); ax.grid(alpha=.25)
            ax.legend(fontsize=8, frameon=False)
        fig.suptitle(f"{question}关键参数扰动下的策略/优化响应", fontsize=15)
        bad = df.loc[(df.Question.eq(question)) & (df.Parameter.ne("基准")) & df.Status.ne("feasible")]
        if not bad.empty:
            note = "；".join(f"{p} {','.join(f'{x:+.0f}%' for x in g.Delta_pct)} 不可行" for p, g in bad.groupby("Parameter"))
            fig.text(0.5, 0.006, "容量/固定状态压力测试：" + note, ha="center", fontsize=9, color="#9b1c1c")
        fig.savefig(FIGURE_DIR / f"optimization_stability_{question.lower()}.png", dpi=360, bbox_inches="tight")
        fig.savefig(FIGURE_DIR / f"optimization_stability_{question.lower()}.pdf", bbox_inches="tight")
        plt.close(fig)

    # 为总览保留紧凑的跨问题成本响应图，详细解释引用上面的分题图。
    fig, ax = plt.subplots(figsize=(10.5, 5.5), constrained_layout=True)
    for (question, parameter), g in df.loc[df.Parameter.ne("基准") & df.Status.eq("feasible")].groupby(["Question", "Parameter"]):
        base = float(df.loc[(df.Question.eq(question)) & (df.Parameter.eq("基准")), "Cost_CNY"].iloc[0])
        ax.plot(g.Delta_pct, (g.Cost_CNY-base)/abs(base)*100, marker="o", linewidth=1.25, label=f"{question}-{parameter}")
    ax.axhline(0, color="#666", linewidth=.8); ax.axvline(0, color="#666", linewidth=.8)
    ax.set(xlabel="参数扰动(%)", ylabel="净运行成本变化率(%)", title="问题二至四的成本敏感性总览")
    ax.grid(alpha=.25); ax.legend(fontsize=7, ncol=3, frameon=False)
    fig.savefig(FIGURE_DIR / "optimization_parameter_sensitivity.png", dpi=360, bbox_inches="tight")
    fig.savefig(FIGURE_DIR / "optimization_parameter_sensitivity.pdf", bbox_inches="tight")
    plt.close(fig)


def main() -> None:
    for path in (TABLE_DIR, FIGURE_DIR, AUDIT_DIR):
        path.mkdir(parents=True, exist_ok=True)
    rows = run_q2() + run_q3() + run_q4()
    df = pd.DataFrame(rows)
    df.to_csv(TABLE_DIR / "optimization_stability_scenarios.csv", index=False, encoding="utf-8-sig")
    e = elasticities(df); e.to_csv(TABLE_DIR / "optimization_stability_elasticities.csv", index=False, encoding="utf-8-sig")
    make_figure(df)
    audit = {"scope": {"Q2": "固定任务策略、固定储能状态后验再结算", "Q3": "每情景重求平衡储能LP", "Q4": "固定联合任务策略负荷后重求能源LP"},
             "deltas_pct": [d*100 for d in DELTAS], "scenario_count": int(len(df)),
             "infeasible_count": int((df.Status != "feasible").sum()),
             "all_q2_energy_balances_pass": bool(df.loc[df.Question.eq("Q2"), "EnergyBalanceMaxResidual_MW"].max() <= 1e-6)}
    (AUDIT_DIR / "optimization_stability_audit.json").write_text(json.dumps(audit, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(audit, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
