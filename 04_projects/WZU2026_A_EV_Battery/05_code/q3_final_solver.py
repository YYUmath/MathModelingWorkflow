"""第三问最终版：参数敏感性、鲁棒性与技术容量增益分析。

本脚本把第一问、第二问已经建立的容量优化模型视为基准求解器。
第三问只负责三件事：

1. 量化不同等效轻量化技术组合带来的容量下界收益；
2. 分析电池能量密度变化对代表性最优容量的影响；
3. 对关键参数进行单参数敏感性和 Monte Carlo 情景鲁棒性分析。

题面未给 CTP、CTB、CTC、全铝车身的单项真实减重，因此本文使用等效
技术组合情景，不把数值解释为企业实测数据。
"""

from __future__ import annotations

from dataclasses import dataclass, replace

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.colors import LinearSegmentedColormap

import q1_clean_solver as q1
import q2_clean_solver as q2


RANDOM_SEED = 20260510
ROBUSTNESS_SAMPLES = 160
AGG_WEIGHTS = {"capacity": 1 / 3, "cost": 1 / 3, "floor": 1 / 3}


@dataclass(frozen=True)
class Q3Params:
    """第三问扰动参数。"""

    density_lambda: float = 1.0
    lightweight_lambda: float = 1.0
    battery_cost_yuan_per_kwh: float = q1.BATTERY_COST_YUAN_PER_KWH
    lightweight_cost_yuan_per_kg: float = q1.LIGHTWEIGHT_COST_YUAN_PER_KG
    ecl_tau: float = 1.0


@dataclass(frozen=True)
class TechPackage:
    """等效轻量化技术组合。"""

    name: str
    label: str
    short_label: str
    reduction_kg: float
    order: int


TECH_PACKAGES = (
    TechPackage("P0", "无轻量化对照", "无轻量化", 0.0, 0),
    TechPackage("P_CTP", "CTP 包体集成等效减重", "CTP", 100.0, 1),
    TechPackage("P_CTB", "CTB 车身电池集成等效减重", "CTB", 125.0, 2),
    TechPackage("P_CTC", "CTC 底盘电池集成等效减重", "CTC", 150.0, 3),
    TechPackage("P_CTC_AL", "CTC+全铝车身深度轻量化", "CTC+全铝", 200.0, 4),
)

PARAM_SPECS = {
    "density_lambda": ("能量密度技术水平", 1.0, 0.95, 1.05),
    "lightweight_lambda": ("轻量化减重幅度", 1.0, 0.90, 1.10),
    "battery_cost_yuan_per_kwh": (
        "电池单价",
        q1.BATTERY_COST_YUAN_PER_KWH,
        0.80 * q1.BATTERY_COST_YUAN_PER_KWH,
        1.20 * q1.BATTERY_COST_YUAN_PER_KWH,
    ),
    "lightweight_cost_yuan_per_kg": (
        "轻量化成本系数",
        q1.LIGHTWEIGHT_COST_YUAN_PER_KG,
        0.80 * q1.LIGHTWEIGHT_COST_YUAN_PER_KG,
        1.20 * q1.LIGHTWEIGHT_COST_YUAN_PER_KG,
    ),
    "ecl_tau": ("电耗限值标准系数", 1.0, 0.95, 1.05),
}


@dataclass(frozen=True)
class SolveBundle:
    """一次参数情景求解结果。"""

    policy: pd.DataFrame
    scenario_all: pd.DataFrame
    optima: pd.DataFrame
    global_intervals: pd.DataFrame
    package_intervals: pd.DataFrame


@dataclass(frozen=True)
class Q3FinalResult:
    """第三问最终输出。"""

    base: SolveBundle
    technology_gain: pd.DataFrame
    density_effect: pd.DataFrame
    sensitivity: pd.DataFrame
    robustness_samples: pd.DataFrame
    robustness_summary: pd.DataFrame
    decision_mapping: pd.DataFrame


def cost_yuan(capacity_kwh: float, lightweight_kg: float, params: Q3Params) -> float:
    """扰动参数下的成本代理。"""

    return params.battery_cost_yuan_per_kwh * capacity_kwh + params.lightweight_cost_yuan_per_kg * lightweight_kg


def enumerate_candidates(params: Q3Params) -> pd.DataFrame:
    """枚举参数情景下的政策合规候选集。"""

    records: list[dict[str, float | str | int]] = []
    densities = np.linspace(
        q1.ENERGY_DENSITY_MIN * params.density_lambda,
        q1.ENERGY_DENSITY_MAX * params.density_lambda,
        q1.ENERGY_DENSITY_POINTS,
    )
    masses = np.arange(
        q1.BATTERY_MASS_MIN_KG,
        q1.BATTERY_MASS_MAX_KG + 0.5 * q1.BATTERY_MASS_STEP_KG,
        q1.BATTERY_MASS_STEP_KG,
    )

    base_eta = q1.usable_energy_fraction(q1.BASE_CAPACITY_KWH, q1.BASE_DENSITY_WH_PER_KG)
    base_range = q1.reference_range_km(q1.BASE_CAPACITY_KWH, base_eta, q1.BASE_CERT_CONSUMPTION)
    base_usable = base_eta * q1.BASE_CAPACITY_KWH

    for density in densities:
        for battery_mass in masses:
            capacity = q1.capacity_from_decision(density, battery_mass)
            if capacity < q1.CAPACITY_MIN_KWH:
                continue

            for pkg in TECH_PACKAGES:
                lightweight = params.lightweight_lambda * pkg.reduction_kg
                curb_mass = q1.curb_mass_from_decision(battery_mass, lightweight)
                if curb_mass >= q1.VEHICLE_MASS_LIMIT_KG:
                    continue
                e_cert = q1.certified_consumption(curb_mass)
                e_lim = params.ecl_tau * q1.gb_limit(curb_mass)
                if e_lim - e_cert < -1e-12:
                    continue

                eta = q1.usable_energy_fraction(capacity, density)
                records.append(
                    {
                        "density_wh_per_kg": density,
                        "battery_mass_kg": battery_mass,
                        "capacity_kwh": capacity,
                        "lightweight_level": pkg.name,
                        "lightweight_label": pkg.label,
                        "lightweight_short_label": pkg.short_label,
                        "nominal_lightweight_kg": pkg.reduction_kg,
                        "lightweight_kg": lightweight,
                        "package_order": pkg.order,
                        "curb_mass_kg": curb_mass,
                        "E_cert": e_cert,
                        "E_lim": e_lim,
                        "m_E": e_lim - e_cert,
                        "eta": eta,
                        "usable_kwh": eta * capacity,
                        "thermal_pressure": q1.thermal_pressure_index(battery_mass, density),
                        "R_ref_km": q1.reference_range_km(capacity, eta, e_cert),
                        "R_base_km": base_range,
                        "BASE_USABLE_KWH": base_usable,
                        "cost_yuan": cost_yuan(capacity, lightweight, params),
                    }
                )

    df = pd.DataFrame.from_records(records)
    if df.empty:
        return df
    return q1.composite_margin(df)


def add_q3_scores(policy: pd.DataFrame, scenario: q1.Scenario) -> pd.DataFrame:
    """在第一问三目标基础上加入第二问三个新增目标得分。"""

    df = q1.add_scenario_metrics(policy, scenario)
    if df.empty:
        return df

    df["range_need_score"] = q2.range_need_score(df["scenario_range_km"], scenario.demand_km, scenario.name)
    df["policy_score"] = q1.normalize_positive(df["g_E"])
    df["lightweight_score"] = np.clip(df["lightweight_kg"] / 200.0, 0.0, 1.0)
    df["cost_score"] = q1.normalize_negative(df["cost_yuan"])
    df["range_score"] = q1.normalize_positive(df["scenario_range_km"])
    df["composite_score"] = q1.normalize_positive(df["H"])
    df["q3_score"] = (
        q2.Q2_SCORE_WEIGHTS["cost"] * df["cost_score"]
        + q2.Q2_SCORE_WEIGHTS["range"] * df["range_score"]
        + q2.Q2_SCORE_WEIGHTS["composite"] * df["composite_score"]
        + q2.Q2_SCORE_WEIGHTS["range_need"] * df["range_need_score"]
        + q2.Q2_SCORE_WEIGHTS["policy"] * df["policy_score"]
        + q2.Q2_SCORE_WEIGHTS["lightweight"] * df["lightweight_score"]
    )
    return df


def choose_optimum(feasible: pd.DataFrame) -> pd.Series:
    """从场景可行集中选取代表性最优方案。"""

    return feasible.sort_values(
        [
            "q3_score",
            "composite_score",
            "range_score",
            "range_need_score",
            "policy_score",
            "lightweight_score",
            "cost_yuan",
            "capacity_kwh",
        ],
        ascending=[False, False, False, False, False, False, True, True],
    ).iloc[0]


def interval_row(scenario: q1.Scenario, df: pd.DataFrame, pkg: TechPackage | None = None) -> dict[str, float | str | int]:
    """生成容量区间汇总行。"""

    prefix = {
        "scenario": scenario.name,
        "scenario_label": scenario.label,
    }
    if pkg is not None:
        prefix.update(
            {
                "lightweight_level": pkg.name,
                "lightweight_short_label": pkg.short_label,
                "nominal_lightweight_kg": pkg.reduction_kg,
                "package_order": pkg.order,
            }
        )

    if df.empty:
        return {
            **prefix,
            "n_feasible": 0,
            "capacity_min_kwh": np.nan,
            "capacity_max_kwh": np.nan,
            "capacity_width_kwh": np.nan,
            "min_cost_yuan": np.nan,
            "max_policy_margin": np.nan,
        }

    return {
        **prefix,
        "n_feasible": int(len(df)),
        "capacity_min_kwh": float(df["capacity_kwh"].min()),
        "capacity_max_kwh": float(df["capacity_kwh"].max()),
        "capacity_width_kwh": float(df["capacity_kwh"].max() - df["capacity_kwh"].min()),
        "min_cost_yuan": float(df["cost_yuan"].min()),
        "max_policy_margin": float(df["m_E"].max()),
    }


def solve_params(params: Q3Params) -> SolveBundle:
    """全局求解器 M_s(theta)：枚举所有技术组合并输出最优解与容量区间。"""

    policy = enumerate_candidates(params)
    scenario_frames: list[pd.DataFrame] = []
    optima: list[pd.Series] = []
    global_rows: list[dict[str, float | str | int]] = []
    package_rows: list[dict[str, float | str | int]] = []

    for scenario in q1.SCENARIOS:
        feasible = add_q3_scores(policy, scenario)
        scenario_frames.append(feasible)
        global_rows.append(interval_row(scenario, feasible))

        if not feasible.empty:
            best = choose_optimum(feasible).copy()
            best["scenario"] = scenario.name
            best["scenario_label"] = scenario.label
            best["scenario_demand_km"] = scenario.demand_km
            optima.append(best)

        for pkg in TECH_PACKAGES:
            sub = feasible[feasible["lightweight_level"] == pkg.name]
            package_rows.append(interval_row(scenario, sub, pkg))

    return SolveBundle(
        policy=policy,
        scenario_all=pd.concat(scenario_frames, ignore_index=True),
        optima=pd.DataFrame(optima).reset_index(drop=True),
        global_intervals=pd.DataFrame(global_rows),
        package_intervals=pd.DataFrame(package_rows),
    )


def build_technology_gain(package_intervals: pd.DataFrame) -> pd.DataFrame:
    """计算不同等效轻量化组合的容量增益。"""

    rows: list[dict[str, float | str | int]] = []
    for scenario in q1.SCENARIOS:
        sub = package_intervals[package_intervals["scenario"] == scenario.name].sort_values("package_order")
        base = sub[sub["lightweight_level"] == "P0"].iloc[0]
        for _, row in sub.iterrows():
            lightweight_cost = q1.LIGHTWEIGHT_COST_YUAN_PER_KG * row["nominal_lightweight_kg"]
            lower_gain = base["capacity_min_kwh"] - row["capacity_min_kwh"]
            width_gain = row["capacity_width_kwh"] - base["capacity_width_kwh"]
            rows.append(
                {
                    "scenario": scenario.name,
                    "scenario_label": scenario.label,
                    "lightweight_level": row["lightweight_level"],
                    "lightweight_short_label": row["lightweight_short_label"],
                    "nominal_lightweight_kg": row["nominal_lightweight_kg"],
                    "package_order": row["package_order"],
                    "capacity_min_kwh": row["capacity_min_kwh"],
                    "capacity_max_kwh": row["capacity_max_kwh"],
                    "capacity_width_kwh": row["capacity_width_kwh"],
                    "lower_bound_gain_kwh": lower_gain,
                    "width_gain_kwh": width_gain,
                    "lightweight_cost_yuan": lightweight_cost,
                    "gain_per_10k_yuan": lower_gain / (lightweight_cost / 10000.0) if lightweight_cost > 0 else np.nan,
                }
            )
    return pd.DataFrame(rows)


def build_density_effect() -> pd.DataFrame:
    """计算能量密度技术水平变化对最优容量的影响。"""

    rows: list[pd.Series] = []
    for lam in np.linspace(0.90, 1.10, 9):
        bundle = solve_params(Q3Params(density_lambda=float(lam)))
        for _, opt in bundle.optima.iterrows():
            out = opt.copy()
            out["density_lambda"] = lam
            rows.append(out)
    return pd.DataFrame(rows).reset_index(drop=True)


def build_sensitivity(base: SolveBundle) -> pd.DataFrame:
    """计算单参数敏感性和技术路线切换。"""

    rows: list[dict[str, float | str | bool]] = []
    for param, (label, p0, p_low, p_high) in PARAM_SPECS.items():
        low = solve_params(replace(Q3Params(), **{param: float(p_low)}))
        high = solve_params(replace(Q3Params(), **{param: float(p_high)}))

        for scenario in q1.SCENARIOS:
            base_opt = base.optima[base.optima["scenario"] == scenario.name].iloc[0]
            low_opt = low.optima[low.optima["scenario"] == scenario.name].iloc[0]
            high_opt = high.optima[high.optima["scenario"] == scenario.name].iloc[0]
            base_int = base.global_intervals[base.global_intervals["scenario"] == scenario.name].iloc[0]
            low_int = low.global_intervals[low.global_intervals["scenario"] == scenario.name].iloc[0]
            high_int = high.global_intervals[high.global_intervals["scenario"] == scenario.name].iloc[0]

            denom = (p_high - p_low) / p0
            sx = ((high_opt["capacity_kwh"] - low_opt["capacity_kwh"]) / base_opt["capacity_kwh"]) / denom
            sc = ((high_opt["cost_yuan"] - low_opt["cost_yuan"]) / base_opt["cost_yuan"]) / denom
            sa = ((high_int["capacity_min_kwh"] - low_int["capacity_min_kwh"]) / base_int["capacity_min_kwh"]) / denom
            aggregate = (
                AGG_WEIGHTS["capacity"] * abs(sx)
                + AGG_WEIGHTS["cost"] * abs(sc)
                + AGG_WEIGHTS["floor"] * abs(sa)
            )
            rows.append(
                {
                    "parameter": param,
                    "parameter_label": label,
                    "scenario": scenario.name,
                    "scenario_label": scenario.label,
                    "low_value": p_low,
                    "base_value": p0,
                    "high_value": p_high,
                    "capacity_sensitivity": sx,
                    "cost_sensitivity": sc,
                    "floor_sensitivity": sa,
                    "aggregate_sensitivity": aggregate,
                    "low_capacity_kwh": low_opt["capacity_kwh"],
                    "base_capacity_kwh": base_opt["capacity_kwh"],
                    "high_capacity_kwh": high_opt["capacity_kwh"],
                    "low_package": low_opt["lightweight_short_label"],
                    "base_package": base_opt["lightweight_short_label"],
                    "high_package": high_opt["lightweight_short_label"],
                    "switch_flag": bool(
                        (low_opt["lightweight_level"] != base_opt["lightweight_level"])
                        or (high_opt["lightweight_level"] != base_opt["lightweight_level"])
                    ),
                }
            )
    return pd.DataFrame(rows)


def build_robustness(n_samples: int = ROBUSTNESS_SAMPLES) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Monte Carlo 情景鲁棒性分析。"""

    rng = np.random.default_rng(RANDOM_SEED)
    rows: list[dict[str, float | str | int | bool]] = []
    for sample_id in range(1, n_samples + 1):
        params = Q3Params(
            density_lambda=float(rng.uniform(0.95, 1.05)),
            lightweight_lambda=float(rng.uniform(0.90, 1.10)),
            battery_cost_yuan_per_kwh=float(rng.uniform(0.80, 1.20) * q1.BATTERY_COST_YUAN_PER_KWH),
            lightweight_cost_yuan_per_kg=float(rng.uniform(0.80, 1.20) * q1.LIGHTWEIGHT_COST_YUAN_PER_KG),
            ecl_tau=float(rng.uniform(0.95, 1.05)),
        )
        bundle = solve_params(params)
        for scenario in q1.SCENARIOS:
            opt = bundle.optima[bundle.optima["scenario"] == scenario.name]
            base_row = {
                "sample_id": sample_id,
                "scenario": scenario.name,
                "scenario_label": scenario.label,
                "density_lambda": params.density_lambda,
                "lightweight_lambda": params.lightweight_lambda,
                "battery_cost_yuan_per_kwh": params.battery_cost_yuan_per_kwh,
                "lightweight_cost_yuan_per_kg": params.lightweight_cost_yuan_per_kg,
                "ecl_tau": params.ecl_tau,
                "feasible": not opt.empty,
            }
            if opt.empty:
                rows.append({**base_row, "capacity_kwh": np.nan, "cost_yuan": np.nan, "package": ""})
            else:
                item = opt.iloc[0]
                rows.append(
                    {
                        **base_row,
                        "capacity_kwh": item["capacity_kwh"],
                        "cost_yuan": item["cost_yuan"],
                        "package": item["lightweight_short_label"],
                    }
                )

    samples = pd.DataFrame(rows)
    summary_rows = []
    for scenario in q1.SCENARIOS:
        sub = samples[samples["scenario"] == scenario.name]
        feasible = sub[sub["feasible"]]
        freq = feasible["package"].value_counts(normalize=True)
        summary_rows.append(
            {
                "scenario": scenario.name,
                "scenario_label": scenario.label,
                "n_samples": len(sub),
                "feasible_rate": sub["feasible"].mean(),
                "capacity_mean_kwh": feasible["capacity_kwh"].mean(),
                "capacity_q05_kwh": feasible["capacity_kwh"].quantile(0.05),
                "capacity_q50_kwh": feasible["capacity_kwh"].quantile(0.50),
                "capacity_q95_kwh": feasible["capacity_kwh"].quantile(0.95),
                "cost_mean_yuan": feasible["cost_yuan"].mean(),
                "modal_package": freq.index[0] if not freq.empty else "",
                "modal_package_frequency": freq.iloc[0] if not freq.empty else np.nan,
            }
        )
    return samples, pd.DataFrame(summary_rows)


def build_decision_mapping(sensitivity: pd.DataFrame, technology_gain: pd.DataFrame) -> pd.DataFrame:
    """将模型结果转化为车企决策依据。"""

    long_sens = sensitivity[sensitivity["scenario"] == "long"].copy()
    top = long_sens.sort_values("aggregate_sensitivity", ascending=False).iloc[0]
    top_cost = long_sens.assign(abs_cost=long_sens["cost_sensitivity"].abs()).sort_values("abs_cost", ascending=False).iloc[0]
    long_gain = technology_gain[(technology_gain["scenario"] == "long") & (technology_gain["lightweight_level"] != "P0")]
    best_gain = long_gain.sort_values("lower_bound_gain_kwh", ascending=False).iloc[0]
    best_eff = long_gain.sort_values("gain_per_10k_yuan", ascending=False).iloc[0]

    return pd.DataFrame(
        [
            {
                "evidence": "综合敏感性最高参数",
                "key_result": f"{top['parameter_label']}，A={top['aggregate_sensitivity']:.3f}",
                "decision_implication": "优先监测该参数变化，容量设计应保留区间而非单点。",
            },
            {
                "evidence": "成本敏感性最高参数",
                "key_result": f"{top_cost['parameter_label']}，SC={top_cost['cost_sensitivity']:.3f}",
                "decision_implication": "成本控制应优先围绕该参数进行供应链议价和平台复用。",
            },
            {
                "evidence": "容量下界改善最大组合",
                "key_result": f"{best_gain['lightweight_short_label']}，下降 {best_gain['lower_bound_gain_kwh']:.2f} kWh",
                "decision_implication": "该组合更适合长续航或高端车型。",
            },
            {
                "evidence": "单位成本容量收益最高组合",
                "key_result": f"{best_eff['lightweight_short_label']}，{best_eff['gain_per_10k_yuan']:.2f} kWh/万元",
                "decision_implication": "该组合更适合成本敏感车型平台。",
            },
        ]
    )


def plot_capacity_floor_gain(technology_gain: pd.DataFrame) -> None:
    """图1：不同技术组合对容量下界的影响。"""

    q1.set_chinese_style()
    fig, axes = plt.subplots(1, 2, figsize=(7.0, 3.5), sharey=True)
    colors = {"city": "#2f6f9f", "long": "#b45f3c"}
    for ax, scenario in zip(axes, q1.SCENARIOS):
        sub = technology_gain[technology_gain["scenario"] == scenario.name].sort_values("package_order")
        ax.plot(sub["capacity_min_kwh"], sub["lightweight_short_label"], marker="o", color=colors[scenario.name], linewidth=1.8)
        for _, row in sub.iterrows():
            if row["lightweight_level"] != "P0":
                ax.text(row["capacity_min_kwh"], row["lightweight_short_label"], f"  降{row['lower_bound_gain_kwh']:.1f}", va="center", fontsize=8)
        ax.set_title(scenario.label, fontsize=10)
        ax.set_xlabel("容量下界 (kWh)")
        ax.grid(axis="x", linestyle="--", alpha=0.55)
        ax.spines[["top", "right"]].set_visible(False)
    axes[0].set_ylabel("等效技术组合")
    fig.tight_layout()
    q1.save_figure(fig, "q3_final_fig1_capacity_floor_gain")
    plt.close(fig)


def plot_gain_efficiency(technology_gain: pd.DataFrame) -> None:
    """图2：容量收益与单位成本效率。"""

    fig, axes = plt.subplots(1, 2, figsize=(7.2, 3.5), sharey=False)
    data = technology_gain[technology_gain["lightweight_level"] != "P0"].copy()
    colors = {"city": "#2f6f9f", "long": "#b45f3c"}
    for ax, metric, ylabel in [
        (axes[0], "lower_bound_gain_kwh", "容量下界下降量 (kWh)"),
        (axes[1], "gain_per_10k_yuan", "单位成本容量收益 (kWh/万元)"),
    ]:
        x = np.arange(len(data["lightweight_short_label"].unique()))
        width = 0.36
        for offset, scenario in [(-width / 2, q1.SCENARIOS[0]), (width / 2, q1.SCENARIOS[1])]:
            sub = data[data["scenario"] == scenario.name].sort_values("package_order")
            ax.bar(x + offset, sub[metric], width=width, label=scenario.label, color=colors[scenario.name], alpha=0.82)
        ax.set_xticks(x)
        ax.set_xticklabels(data[data["scenario"] == "city"].sort_values("package_order")["lightweight_short_label"], rotation=0)
        ax.set_ylabel(ylabel)
        ax.grid(axis="y", linestyle="--", alpha=0.55)
        ax.spines[["top", "right"]].set_visible(False)
    axes[1].legend(loc="best")
    fig.tight_layout()
    q1.save_figure(fig, "q3_final_fig2_gain_efficiency")
    plt.close(fig)


def plot_sensitivity_heatmap(sensitivity: pd.DataFrame) -> None:
    """图3：参数敏感性矩阵。"""

    metrics = [
        ("capacity_sensitivity", "容量"),
        ("cost_sensitivity", "成本"),
        ("floor_sensitivity", "下界"),
        ("aggregate_sensitivity", "综合"),
    ]
    params = sensitivity[["parameter", "parameter_label"]].drop_duplicates()
    cmap = LinearSegmentedColormap.from_list("paper_blue", ["#f7fbff", "#6baed6", "#08306b"])
    fig, axes = plt.subplots(1, 2, figsize=(7.4, 3.8), sharey=True)
    for ax, scenario in zip(axes, q1.SCENARIOS):
        sub = sensitivity[sensitivity["scenario"] == scenario.name].set_index("parameter")
        matrix = np.array([[abs(sub.loc[p, m]) for m, _ in metrics] for p in params["parameter"]])
        im = ax.imshow(matrix, cmap=cmap, aspect="auto")
        for i in range(matrix.shape[0]):
            for j in range(matrix.shape[1]):
                ax.text(j, i, f"{matrix[i, j]:.2f}", ha="center", va="center", fontsize=7.5, color="#111111")
        ax.set_xticks(np.arange(len(metrics)))
        ax.set_xticklabels([name for _, name in metrics])
        ax.set_yticks(np.arange(len(params)))
        ax.set_yticklabels(params["parameter_label"])
        ax.set_title(scenario.label, fontsize=10)
        ax.tick_params(length=0)
    fig.text(0.5, 0.01, "单元格数值为归一化敏感性绝对值", ha="center", fontsize=8.5, color="#444444")
    fig.tight_layout(rect=(0, 0.04, 1, 1))
    q1.save_figure(fig, "q3_final_fig3_sensitivity_heatmap")
    plt.close(fig)


def plot_density_response(density_effect: pd.DataFrame) -> None:
    """图4：能量密度变化下的最优容量响应。"""

    fig, ax = plt.subplots(figsize=(6.0, 3.6))
    colors = {"city": "#2f6f9f", "long": "#b45f3c"}
    for scenario in q1.SCENARIOS:
        sub = density_effect[density_effect["scenario"] == scenario.name].sort_values("density_lambda")
        ax.plot(sub["density_lambda"], sub["capacity_kwh"], marker="o", linewidth=1.8, color=colors[scenario.name], label=scenario.label)
        ax.text(sub.iloc[-1]["density_lambda"], sub.iloc[-1]["capacity_kwh"], f" {sub.iloc[-1]['lightweight_short_label']}", color=colors[scenario.name], va="center", fontsize=8)
    ax.set_xlabel("能量密度技术水平系数")
    ax.set_ylabel("代表性最优容量 (kWh)")
    ax.grid(True, linestyle="--", alpha=0.55)
    ax.legend(loc="best")
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    q1.save_figure(fig, "q3_final_fig4_density_response")
    plt.close(fig)


def plot_robustness(samples: pd.DataFrame) -> None:
    """图5：鲁棒性抽样容量分布和技术组合频率。"""

    feasible = samples[samples["feasible"]].copy()
    fig, axes = plt.subplots(1, 2, figsize=(7.2, 3.6))
    axes[0].boxplot(
        [feasible[feasible["scenario"] == s.name]["capacity_kwh"] for s in q1.SCENARIOS],
        tick_labels=[s.label for s in q1.SCENARIOS],
        patch_artist=True,
        boxprops={"facecolor": "#d9e8f2", "edgecolor": "#355c7d"},
        medianprops={"color": "#8c3b2e", "linewidth": 1.3},
    )
    axes[0].set_ylabel("最优容量 (kWh)")
    axes[0].grid(axis="y", linestyle="--", alpha=0.55)
    axes[0].spines[["top", "right"]].set_visible(False)

    counts = feasible.groupby(["scenario_label", "package"]).size().reset_index(name="count")
    counts["freq"] = counts["count"] / counts.groupby("scenario_label")["count"].transform("sum")
    pivot = counts.pivot(index="scenario_label", columns="package", values="freq").fillna(0)
    pivot = pivot.reindex([s.label for s in q1.SCENARIOS])
    palette = {"CTC+全铝": "#b66b5d", "CTC": "#d2a45f", "CTB": "#6f9e8f", "CTP": "#8bb6d6", "无轻量化": "#c9c9c9"}
    bottom = np.zeros(len(pivot))
    for package in pivot.columns:
        values = pivot[package].to_numpy()
        axes[1].bar(pivot.index, values, bottom=bottom, color=palette.get(package, "#999999"), label=package, edgecolor="#ffffff")
        for i, val in enumerate(values):
            if val > 0.08:
                axes[1].text(i, bottom[i] + val / 2, f"{package}\n{val:.0%}", ha="center", va="center", color="#ffffff", fontsize=8)
        bottom += values
    axes[1].set_ylim(0, 1)
    axes[1].set_ylabel("技术组合选择频率")
    axes[1].grid(axis="y", linestyle="--", alpha=0.55)
    axes[1].spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    q1.save_figure(fig, "q3_final_fig5_robustness")
    plt.close(fig)


def export_tables(result: Q3FinalResult) -> None:
    """保存所有第三问最终版表格。"""

    q1.TABLE_DIR.mkdir(parents=True, exist_ok=True)
    result.base.optima.to_csv(q1.TABLE_DIR / "q3_final_base_optima.csv", index=False, encoding="utf-8-sig")
    result.base.global_intervals.to_csv(q1.TABLE_DIR / "q3_final_global_intervals.csv", index=False, encoding="utf-8-sig")
    result.base.package_intervals.to_csv(q1.TABLE_DIR / "q3_final_package_intervals.csv", index=False, encoding="utf-8-sig")
    result.technology_gain.to_csv(q1.TABLE_DIR / "q3_final_technology_gain.csv", index=False, encoding="utf-8-sig")
    result.density_effect.to_csv(q1.TABLE_DIR / "q3_final_density_effect.csv", index=False, encoding="utf-8-sig")
    result.sensitivity.to_csv(q1.TABLE_DIR / "q3_final_sensitivity.csv", index=False, encoding="utf-8-sig")
    result.robustness_samples.to_csv(q1.TABLE_DIR / "q3_final_robustness_samples.csv", index=False, encoding="utf-8-sig")
    result.robustness_summary.to_csv(q1.TABLE_DIR / "q3_final_robustness_summary.csv", index=False, encoding="utf-8-sig")
    result.decision_mapping.to_csv(q1.TABLE_DIR / "q3_final_decision_mapping.csv", index=False, encoding="utf-8-sig")


def export_report(result: Q3FinalResult) -> None:
    """保存运行报告。"""

    opt_view = result.base.optima[
        ["scenario_label", "capacity_kwh", "density_wh_per_kg", "battery_mass_kg", "lightweight_short_label", "scenario_range_km", "cost_yuan", "q3_score"]
    ]
    report = f"""# 第三问最终版代码运行报告

## 基准最优方案

{q1.markdown_table(opt_view, float_digits=3)}

## 技术减重--容量增益

{q1.markdown_table(result.technology_gain[['scenario_label','lightweight_short_label','nominal_lightweight_kg','capacity_min_kwh','lower_bound_gain_kwh','gain_per_10k_yuan']], float_digits=3)}

## 参数敏感性

{q1.markdown_table(result.sensitivity[['scenario_label','parameter_label','capacity_sensitivity','cost_sensitivity','floor_sensitivity','aggregate_sensitivity','switch_flag']], float_digits=3)}

## 鲁棒性摘要

{q1.markdown_table(result.robustness_summary, float_digits=3)}

## 图件

- `q3_final_fig1_capacity_floor_gain.png/.svg`
- `q3_final_fig2_gain_efficiency.png/.svg`
- `q3_final_fig3_sensitivity_heatmap.png/.svg`
- `q3_final_fig4_density_response.png/.svg`
- `q3_final_fig5_robustness.png/.svg`
"""
    q1.AUDIT_DIR.mkdir(parents=True, exist_ok=True)
    (q1.AUDIT_DIR / "q3_final_run_report.md").write_text(report, encoding="utf-8")


def solve_q3_final() -> Q3FinalResult:
    """运行第三问最终版完整流程。"""

    q1.ensure_dirs()
    q1.set_chinese_style()
    base = solve_params(Q3Params())
    technology_gain = build_technology_gain(base.package_intervals)
    density_effect = build_density_effect()
    sensitivity = build_sensitivity(base)
    robustness_samples, robustness_summary = build_robustness()
    decision_mapping = build_decision_mapping(sensitivity, technology_gain)
    return Q3FinalResult(
        base=base,
        technology_gain=technology_gain,
        density_effect=density_effect,
        sensitivity=sensitivity,
        robustness_samples=robustness_samples,
        robustness_summary=robustness_summary,
        decision_mapping=decision_mapping,
    )


def main() -> None:
    result = solve_q3_final()
    export_tables(result)
    plot_capacity_floor_gain(result.technology_gain)
    plot_gain_efficiency(result.technology_gain)
    plot_sensitivity_heatmap(result.sensitivity)
    plot_density_response(result.density_effect)
    plot_robustness(result.robustness_samples)
    export_report(result)
    print("第三问最终版求解完成。")
    print(result.base.optima[["scenario_label", "capacity_kwh", "lightweight_short_label", "q3_score"]])


if __name__ == "__main__":
    main()
