"""问题三独立求解脚本。

本脚本在问题一政策合规判定模型和问题二分场景容量优化模型基础上，
构建第三问所需的技术减重--容量增益模型、参数敏感性模型和情景鲁棒性模型。

注意：
1. 题面只给出轻量化技术综合减重 100--200 kg，未给出 CTP、CTB、CTC、
   全铝车身的单项实测减重。因此，本文使用“等效技术组合情景”，不把
   情景减重解释为真实企业测试数据。
2. 所有候选方案仍通过 GB 36980.1-2025 电耗限值合规筛选，并沿用
   第二问城市通勤、长途出行两类场景需求。
3. 输出均使用 `q3_clean_*` 前缀，避免覆盖前两问结果。
"""

from __future__ import annotations

from dataclasses import dataclass, replace

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.lines import Line2D

import q1_clean_solver as q1
import q2_clean_solver as q2


# =============================================================================
# 第三问参数与技术组合情景
# =============================================================================

RANDOM_SEED = 20260510


@dataclass(frozen=True)
class Q3Params:
    """第三问连续扰动参数。"""

    density_lambda: float = 1.0
    lightweight_lambda: float = 1.0
    battery_cost_yuan_per_kwh: float = q1.BATTERY_COST_YUAN_PER_KWH
    lightweight_cost_yuan_per_kg: float = q1.LIGHTWEIGHT_COST_YUAN_PER_KG
    ecl_tau: float = 1.0


@dataclass(frozen=True)
class TechPackage:
    """轻量化技术组合情景。

    reduction_kg 是用于模型计算的等效综合减重，不代表单项技术真实实测值。
    """

    name: str
    label: str
    short_label: str
    techs: str
    reduction_kg: float
    order: int


TECH_PACKAGES = (
    TechPackage("P0", "无轻量化对照", "无轻量化", "无", 0.0, 0),
    TechPackage("P_CTP", "CTP 包体集成等效减重", "CTP", "CTP", 100.0, 1),
    TechPackage("P_CTB", "CTB 车身电池集成等效减重", "CTB", "CTB", 125.0, 2),
    TechPackage("P_CTC", "CTC 底盘电池集成等效减重", "CTC", "CTC", 150.0, 3),
    TechPackage("P_CTC_AL", "CTC+全铝车身深度轻量化", "CTC+全铝", "CTC+AL", 200.0, 4),
)

PARAM_SPECS = {
    "density_lambda": ("能量密度技术水平", 1.0, 0.95, 1.05),
    "lightweight_lambda": ("轻量化减重幅度", 1.0, 0.90, 1.10),
    "battery_cost_yuan_per_kwh": ("电池单价", q1.BATTERY_COST_YUAN_PER_KWH, 0.80 * q1.BATTERY_COST_YUAN_PER_KWH, 1.20 * q1.BATTERY_COST_YUAN_PER_KWH),
    "lightweight_cost_yuan_per_kg": ("轻量化成本系数", q1.LIGHTWEIGHT_COST_YUAN_PER_KG, 0.80 * q1.LIGHTWEIGHT_COST_YUAN_PER_KG, 1.20 * q1.LIGHTWEIGHT_COST_YUAN_PER_KG),
    "ecl_tau": ("电耗限值标准系数", 1.0, 0.95, 1.05),
}


@dataclass(frozen=True)
class Q3Result:
    """第三问结果容器。"""

    base_policy: pd.DataFrame
    base_scenario_all: pd.DataFrame
    base_optima: pd.DataFrame
    base_intervals: pd.DataFrame
    technology_gain: pd.DataFrame
    density_effect: pd.DataFrame
    sensitivity: pd.DataFrame
    robustness_samples: pd.DataFrame
    robustness_summary: pd.DataFrame
    decision_mapping: pd.DataFrame


# =============================================================================
# 基础求解函数
# =============================================================================


def total_cost_q3(capacity_kwh: float, lightweight_kg: float, params: Q3Params) -> float:
    """第三问扰动参数下的直接成本代理。"""

    return params.battery_cost_yuan_per_kwh * capacity_kwh + params.lightweight_cost_yuan_per_kg * lightweight_kg


def enumerate_policy_candidates_q3(params: Q3Params) -> pd.DataFrame:
    """生成第三问扰动参数和技术组合下的政策合规候选集。"""

    records: list[dict[str, float | str | int]] = []
    densities = np.linspace(
        q1.ENERGY_DENSITY_MIN * params.density_lambda,
        q1.ENERGY_DENSITY_MAX * params.density_lambda,
        q1.ENERGY_DENSITY_POINTS,
    )
    battery_masses = np.arange(
        q1.BATTERY_MASS_MIN_KG,
        q1.BATTERY_MASS_MAX_KG + 0.5 * q1.BATTERY_MASS_STEP_KG,
        q1.BATTERY_MASS_STEP_KG,
    )

    base_eta = q1.usable_energy_fraction(q1.BASE_CAPACITY_KWH, q1.BASE_DENSITY_WH_PER_KG)
    base_range = q1.reference_range_km(q1.BASE_CAPACITY_KWH, base_eta, q1.BASE_CERT_CONSUMPTION)
    base_usable = base_eta * q1.BASE_CAPACITY_KWH

    for density in densities:
        for battery_mass in battery_masses:
            capacity = q1.capacity_from_decision(density, battery_mass)
            if capacity < q1.CAPACITY_MIN_KWH or capacity > q1.CAPACITY_MAX_KWH:
                continue

            for package in TECH_PACKAGES:
                lightweight_kg = params.lightweight_lambda * package.reduction_kg
                cm = q1.curb_mass_from_decision(battery_mass, lightweight_kg)
                e_cert = q1.certified_consumption(cm)
                e_lim = params.ecl_tau * q1.gb_limit(cm)
                compliance_margin = e_lim - e_cert
                if compliance_margin < -1e-12:
                    continue

                eta = q1.usable_energy_fraction(capacity, density)
                r_ref = q1.reference_range_km(capacity, eta, e_cert)
                records.append(
                    {
                        "density_wh_per_kg": density,
                        "battery_mass_kg": battery_mass,
                        "lightweight_level": package.name,
                        "lightweight_label": package.label,
                        "lightweight_short_label": package.short_label,
                        "technology_combination": package.techs,
                        "package_order": package.order,
                        "nominal_lightweight_kg": package.reduction_kg,
                        "lightweight_kg": lightweight_kg,
                        "capacity_kwh": capacity,
                        "curb_mass_kg": cm,
                        "E_cert": e_cert,
                        "E_lim": e_lim,
                        "m_E": compliance_margin,
                        "eta": eta,
                        "usable_kwh": eta * capacity,
                        "thermal_pressure": q1.thermal_pressure_index(battery_mass, density),
                        "R_ref_km": r_ref,
                        "R_base_km": base_range,
                        "BASE_USABLE_KWH": base_usable,
                        "cost_yuan": total_cost_q3(capacity, lightweight_kg, params),
                    }
                )

    candidates = pd.DataFrame.from_records(records)
    if candidates.empty:
        return candidates
    return q1.composite_margin(candidates)


def add_q3_objectives(policy_df: pd.DataFrame, scenario: q1.Scenario) -> pd.DataFrame:
    """加入第三问调用第二问时使用的分场景目标函数。"""

    df = q1.add_scenario_metrics(policy_df, scenario)
    if df.empty:
        return df

    df["range_need_score"] = q2.range_need_score(
        df["scenario_range_km"],
        scenario.demand_km,
        scenario.name,
    )
    df["policy_score"] = q1.normalize_positive(df["g_E"])
    df["lightweight_score"] = np.clip(df["lightweight_kg"] / 200.0, 0.0, 1.0)
    df["cost_score"] = q1.normalize_negative(df["cost_yuan"])
    df["q2_score"] = (
        q2.Q2_SCORE_WEIGHTS["range_need"] * df["range_need_score"]
        + q2.Q2_SCORE_WEIGHTS["policy"] * df["policy_score"]
        + q2.Q2_SCORE_WEIGHTS["lightweight"] * df["lightweight_score"]
        + q2.Q2_SCORE_WEIGHTS["cost"] * df["cost_score"]
    )
    return df


def choose_q3_optimum(feasible_df: pd.DataFrame) -> pd.Series:
    """快速选择代表性最优方案。

    第三问需要大量参数扰动和随机抽样。这里直接在场景可行集中按第二问综合得分
    排序选择代表方案；该规则与第二问代表解选择口径一致，并保留成本和容量作为
    平分时的保守排序条件。
    """

    if feasible_df.empty:
        raise RuntimeError("场景可行集为空，无法选择第三问代表方案。")
    return feasible_df.sort_values(
        by=[
            "q2_score",
            "range_need_score",
            "policy_score",
            "lightweight_score",
            "cost_yuan",
            "capacity_kwh",
        ],
        ascending=[False, False, False, False, True, True],
    ).iloc[0]


def solve_for_params(params: Q3Params) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """在给定扰动参数下重新调用前两问模型接口。"""

    policy = enumerate_policy_candidates_q3(params)
    scenario_frames: list[pd.DataFrame] = []
    optima: list[pd.Series] = []
    interval_rows: list[dict[str, float | str | int]] = []

    for scenario in q1.SCENARIOS:
        feasible = add_q3_objectives(policy, scenario)
        scenario_frames.append(feasible)

        if feasible.empty:
            continue

        best = choose_q3_optimum(feasible).copy()
        best["scenario"] = scenario.name
        best["scenario_label"] = scenario.label
        best["scenario_demand_km"] = scenario.demand_km
        optima.append(best)

        for package in TECH_PACKAGES:
            sub = feasible[feasible["lightweight_level"] == package.name]
            interval_rows.append(build_interval_row(scenario, package, sub))

    scenario_all = pd.concat(scenario_frames, ignore_index=True) if scenario_frames else pd.DataFrame()
    optima_df = pd.DataFrame(optima).reset_index(drop=True) if optima else pd.DataFrame()
    intervals = pd.DataFrame(interval_rows)
    return policy, scenario_all, optima_df, intervals


def build_interval_row(
    scenario: q1.Scenario,
    package: TechPackage,
    df: pd.DataFrame,
) -> dict[str, float | str | int]:
    """汇总某场景、某技术组合下的容量配置区间。"""

    if df.empty:
        return {
            "scenario": scenario.name,
            "scenario_label": scenario.label,
            "lightweight_level": package.name,
            "lightweight_label": package.label,
            "lightweight_short_label": package.short_label,
            "technology_combination": package.techs,
            "package_order": package.order,
            "nominal_lightweight_kg": package.reduction_kg,
            "n_feasible": 0,
            "capacity_min_kwh": np.nan,
            "capacity_max_kwh": np.nan,
            "capacity_width_kwh": np.nan,
            "min_cost_yuan": np.nan,
            "max_policy_margin": np.nan,
        }

    return {
        "scenario": scenario.name,
        "scenario_label": scenario.label,
        "lightweight_level": package.name,
        "lightweight_label": package.label,
        "lightweight_short_label": package.short_label,
        "technology_combination": package.techs,
        "package_order": package.order,
        "nominal_lightweight_kg": package.reduction_kg,
        "n_feasible": int(len(df)),
        "capacity_min_kwh": float(df["capacity_kwh"].min()),
        "capacity_max_kwh": float(df["capacity_kwh"].max()),
        "capacity_width_kwh": float(df["capacity_kwh"].max() - df["capacity_kwh"].min()),
        "min_cost_yuan": float(df["cost_yuan"].min()),
        "max_policy_margin": float(df["m_E"].max()),
    }


# =============================================================================
# 第三问核心指标
# =============================================================================


def build_technology_gain(intervals: pd.DataFrame, optima: pd.DataFrame) -> pd.DataFrame:
    """计算技术减重--容量增益指标。"""

    rows: list[dict[str, float | str | int]] = []
    for scenario in q1.SCENARIOS:
        scenario_intervals = intervals[intervals["scenario"] == scenario.name].copy()
        base_interval = scenario_intervals[scenario_intervals["lightweight_level"] == "P0"].iloc[0]
        base_opt = optima[
            (optima["scenario"] == scenario.name)
            & (optima["lightweight_level"] == "P0")
        ]
        scenario_optima = optima[optima["scenario"] == scenario.name]
        if base_opt.empty:
            # 代表性最优方案未必选择无轻量化组合；容量增益仍以区间基准计算。
            base_opt_capacity = np.nan
        else:
            base_opt_capacity = float(base_opt.iloc[0]["capacity_kwh"])

        for _, row in scenario_intervals.iterrows():
            opt_row = scenario_optima[scenario_optima["lightweight_level"] == row["lightweight_level"]]
            opt_capacity = float(opt_row.iloc[0]["capacity_kwh"]) if not opt_row.empty else np.nan
            lower_gain = float(base_interval["capacity_min_kwh"] - row["capacity_min_kwh"])
            upper_gain = float(row["capacity_max_kwh"] - base_interval["capacity_max_kwh"])
            width_gain = float(row["capacity_width_kwh"] - base_interval["capacity_width_kwh"])
            lightweight_cost = q1.LIGHTWEIGHT_COST_YUAN_PER_KG * float(row["nominal_lightweight_kg"])
            efficiency = np.nan
            if lightweight_cost > 0:
                efficiency = lower_gain / (lightweight_cost / 10000.0)
            rows.append(
                {
                    "scenario": scenario.name,
                    "scenario_label": scenario.label,
                    "lightweight_level": row["lightweight_level"],
                    "lightweight_label": row["lightweight_label"],
                    "lightweight_short_label": row["lightweight_short_label"],
                    "technology_combination": row["technology_combination"],
                    "package_order": row["package_order"],
                    "nominal_lightweight_kg": row["nominal_lightweight_kg"],
                    "n_feasible": row["n_feasible"],
                    "capacity_min_kwh": row["capacity_min_kwh"],
                    "capacity_max_kwh": row["capacity_max_kwh"],
                    "capacity_width_kwh": row["capacity_width_kwh"],
                    "lower_bound_gain_kwh": lower_gain,
                    "upper_bound_gain_kwh": upper_gain,
                    "configuration_width_gain_kwh": width_gain,
                    "optimum_capacity_kwh": opt_capacity,
                    "optimum_capacity_change_kwh": opt_capacity - base_opt_capacity if not np.isnan(base_opt_capacity) else np.nan,
                    "lightweight_cost_yuan": lightweight_cost,
                    "gain_per_10k_yuan": efficiency,
                }
            )
    return pd.DataFrame(rows).sort_values(["scenario", "package_order"]).reset_index(drop=True)


def build_density_effect() -> pd.DataFrame:
    """分析能量密度技术水平变化对最优容量和技术组合的影响。"""

    rows: list[pd.Series] = []
    for lam in np.linspace(0.90, 1.10, 9):
        params = Q3Params(density_lambda=float(lam))
        _, _, optima, intervals = solve_for_params(params)
        for _, opt in optima.iterrows():
            scenario_interval = intervals[
                (intervals["scenario"] == opt["scenario"])
                & (intervals["lightweight_level"] == opt["lightweight_level"])
            ].iloc[0]
            out = opt.copy()
            out["density_lambda"] = lam
            out["selected_capacity_min_kwh"] = scenario_interval["capacity_min_kwh"]
            out["selected_capacity_max_kwh"] = scenario_interval["capacity_max_kwh"]
            rows.append(out)
    return pd.DataFrame(rows).reset_index(drop=True)


def build_parameter_sensitivity(base_optima: pd.DataFrame, base_intervals: pd.DataFrame) -> pd.DataFrame:
    """计算关键参数的归一化敏感性和方案切换。"""

    rows: list[dict[str, float | str | bool]] = []
    for param_name, (label, p0, low, high) in PARAM_SPECS.items():
        low_params = replace(Q3Params(), **{param_name: float(low)})
        high_params = replace(Q3Params(), **{param_name: float(high)})
        _, _, low_optima, low_intervals = solve_for_params(low_params)
        _, _, high_optima, high_intervals = solve_for_params(high_params)

        for scenario in q1.SCENARIOS:
            base = base_optima[base_optima["scenario"] == scenario.name].iloc[0]
            low_row = low_optima[low_optima["scenario"] == scenario.name].iloc[0]
            high_row = high_optima[high_optima["scenario"] == scenario.name].iloc[0]

            base_min = base_intervals[
                (base_intervals["scenario"] == scenario.name)
                & (base_intervals["lightweight_level"] == base["lightweight_level"])
            ].iloc[0]["capacity_min_kwh"]
            low_min = low_intervals[
                (low_intervals["scenario"] == scenario.name)
                & (low_intervals["lightweight_level"] == low_row["lightweight_level"])
            ].iloc[0]["capacity_min_kwh"]
            high_min = high_intervals[
                (high_intervals["scenario"] == scenario.name)
                & (high_intervals["lightweight_level"] == high_row["lightweight_level"])
            ].iloc[0]["capacity_min_kwh"]

            denom = (high - low) / p0
            sx = ((high_row["capacity_kwh"] - low_row["capacity_kwh"]) / base["capacity_kwh"]) / denom
            sc = ((high_row["cost_yuan"] - low_row["cost_yuan"]) / base["cost_yuan"]) / denom
            sa = ((high_min - low_min) / base_min) / denom
            rows.append(
                {
                    "parameter": param_name,
                    "parameter_label": label,
                    "scenario": scenario.name,
                    "scenario_label": scenario.label,
                    "low_value": low,
                    "base_value": p0,
                    "high_value": high,
                    "capacity_sensitivity": sx,
                    "cost_sensitivity": sc,
                    "lower_bound_sensitivity": sa,
                    "base_capacity_kwh": base["capacity_kwh"],
                    "low_capacity_kwh": low_row["capacity_kwh"],
                    "high_capacity_kwh": high_row["capacity_kwh"],
                    "base_package": base["lightweight_short_label"],
                    "low_package": low_row["lightweight_short_label"],
                    "high_package": high_row["lightweight_short_label"],
                    "switch_flag": bool(
                        (low_row["lightweight_level"] != base["lightweight_level"])
                        or (high_row["lightweight_level"] != base["lightweight_level"])
                    ),
                }
            )
    return pd.DataFrame(rows)


def build_robustness_samples(n_samples: int = 160) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Monte Carlo 情景鲁棒性分析。"""

    rng = np.random.default_rng(RANDOM_SEED)
    sample_rows: list[dict[str, float | str | int | bool]] = []
    for sample_id in range(1, n_samples + 1):
        params = Q3Params(
            density_lambda=float(rng.uniform(0.95, 1.05)),
            lightweight_lambda=float(rng.uniform(0.90, 1.10)),
            battery_cost_yuan_per_kwh=float(rng.uniform(0.80, 1.20) * q1.BATTERY_COST_YUAN_PER_KWH),
            lightweight_cost_yuan_per_kg=float(rng.uniform(0.80, 1.20) * q1.LIGHTWEIGHT_COST_YUAN_PER_KG),
            ecl_tau=float(rng.uniform(0.95, 1.05)),
        )
        try:
            _, _, optima, _ = solve_for_params(params)
        except RuntimeError:
            optima = pd.DataFrame()

        for scenario in q1.SCENARIOS:
            row = {
                "sample_id": sample_id,
                "scenario": scenario.name,
                "scenario_label": scenario.label,
                "density_lambda": params.density_lambda,
                "lightweight_lambda": params.lightweight_lambda,
                "battery_cost_yuan_per_kwh": params.battery_cost_yuan_per_kwh,
                "lightweight_cost_yuan_per_kg": params.lightweight_cost_yuan_per_kg,
                "ecl_tau": params.ecl_tau,
                "feasible": False,
                "capacity_kwh": np.nan,
                "cost_yuan": np.nan,
                "lightweight_level": "",
                "lightweight_short_label": "",
            }
            if not optima.empty and scenario.name in set(optima["scenario"]):
                opt = optima[optima["scenario"] == scenario.name].iloc[0]
                row.update(
                    {
                        "feasible": True,
                        "capacity_kwh": opt["capacity_kwh"],
                        "cost_yuan": opt["cost_yuan"],
                        "lightweight_level": opt["lightweight_level"],
                        "lightweight_short_label": opt["lightweight_short_label"],
                    }
                )
            sample_rows.append(row)

    samples = pd.DataFrame(sample_rows)
    summary_rows = []
    for scenario in q1.SCENARIOS:
        sub = samples[samples["scenario"] == scenario.name]
        feasible = sub[sub["feasible"]]
        package_freq = feasible["lightweight_short_label"].value_counts(normalize=True)
        modal_package = package_freq.index[0] if not package_freq.empty else ""
        summary_rows.append(
            {
                "scenario": scenario.name,
                "scenario_label": scenario.label,
                "n_samples": len(sub),
                "feasible_rate": float(sub["feasible"].mean()),
                "capacity_mean_kwh": float(feasible["capacity_kwh"].mean()),
                "capacity_q05_kwh": float(feasible["capacity_kwh"].quantile(0.05)),
                "capacity_q50_kwh": float(feasible["capacity_kwh"].quantile(0.50)),
                "capacity_q95_kwh": float(feasible["capacity_kwh"].quantile(0.95)),
                "cost_mean_yuan": float(feasible["cost_yuan"].mean()),
                "modal_package": modal_package,
                "modal_package_frequency": float(package_freq.iloc[0]) if not package_freq.empty else np.nan,
            }
        )
    return samples, pd.DataFrame(summary_rows)


def build_decision_mapping(sensitivity: pd.DataFrame, technology_gain: pd.DataFrame) -> pd.DataFrame:
    """把第三问数值指标转化为企业研发和成本控制含义。"""

    long_sens = sensitivity[sensitivity["scenario"] == "long"].copy()
    long_sens["capacity_abs"] = long_sens["capacity_sensitivity"].abs()
    top_capacity = long_sens.sort_values("capacity_abs", ascending=False).iloc[0]
    top_cost = long_sens.assign(cost_abs=long_sens["cost_sensitivity"].abs()).sort_values("cost_abs", ascending=False).iloc[0]

    long_gain = technology_gain[
        (technology_gain["scenario"] == "long")
        & (technology_gain["lightweight_level"] != "P0")
    ].copy()
    best_eff = long_gain.sort_values("gain_per_10k_yuan", ascending=False).iloc[0]
    best_gain = long_gain.sort_values("lower_bound_gain_kwh", ascending=False).iloc[0]

    rows = [
        {
            "evidence": "最优容量敏感性最大参数",
            "key_result": f"{top_capacity['parameter_label']}，Sx={top_capacity['capacity_sensitivity']:.3f}",
            "decision_implication": "优先跟踪会改变容量选择边界的技术或政策参数，避免把容量推荐写成唯一固定值。",
        },
        {
            "evidence": "最优成本敏感性最大参数",
            "key_result": f"{top_cost['parameter_label']}，SC={top_cost['cost_sensitivity']:.3f}",
            "decision_implication": "成本控制应优先围绕该参数制定供应链议价或平台复用策略。",
        },
        {
            "evidence": "单位成本容量收益最高组合",
            "key_result": f"{best_eff['lightweight_short_label']}，{best_eff['gain_per_10k_yuan']:.2f} kWh/万元",
            "decision_implication": "该组合更适合成本敏感车型，用较少轻量化投入换取容量需求下界下降。",
        },
        {
            "evidence": "容量需求下界改善最大组合",
            "key_result": f"{best_gain['lightweight_short_label']}，下降 {best_gain['lower_bound_gain_kwh']:.2f} kWh",
            "decision_implication": "该组合更适合长续航或高端车型，用更深度集成换取容量配置空间。",
        },
    ]
    return pd.DataFrame(rows)


# =============================================================================
# 可视化
# =============================================================================


def plot_technology_capacity_space(technology_gain: pd.DataFrame, optima: pd.DataFrame) -> None:
    """图1：不同轻量化技术组合下的容量配置空间。"""

    fig, axes = plt.subplots(1, 2, figsize=(7.0, 3.4), sharex=True)
    colors = {"city": "#2f6f9f", "long": "#b45f3c"}
    for ax, scenario in zip(axes, q1.SCENARIOS):
        sub = technology_gain[technology_gain["scenario"] == scenario.name].sort_values("package_order")
        y = np.arange(len(sub))
        ax.hlines(
            y,
            sub["capacity_min_kwh"],
            sub["capacity_max_kwh"],
            color=colors[scenario.name],
            linewidth=4.0,
            alpha=0.75,
        )
        ax.scatter(sub["capacity_min_kwh"], y, s=22, color="#ffffff", edgecolor=colors[scenario.name], zorder=3)
        ax.scatter(sub["capacity_max_kwh"], y, s=22, color=colors[scenario.name], edgecolor="#ffffff", zorder=3)
        opt_sub = optima[optima["scenario"] == scenario.name]
        for _, opt in opt_sub.iterrows():
            idx = int(sub[sub["lightweight_level"] == opt["lightweight_level"]].index[0] - sub.index.min())
            ax.scatter(opt["capacity_kwh"], idx, marker="D", s=28, color="#222222", zorder=4)
        ax.set_yticks(y)
        ax.set_yticklabels(sub["lightweight_short_label"])
        ax.set_xlabel("容量配置区间 (kWh)")
        ax.set_title(scenario.label, fontsize=10, pad=4)
        ax.grid(axis="x", linestyle="--", alpha=0.55)
        ax.spines[["top", "right"]].set_visible(False)
    axes[0].set_ylabel("等效技术组合")
    legend_items = [
        Line2D([0], [0], marker="o", color="none", markerfacecolor="#ffffff", markeredgecolor="#555555", label="容量下界"),
        Line2D([0], [0], marker="o", color="none", markerfacecolor="#555555", markeredgecolor="#ffffff", label="容量上界"),
        Line2D([0], [0], marker="D", color="none", markerfacecolor="#222222", markeredgecolor="#222222", label="代表性方案"),
    ]
    fig.legend(handles=legend_items, loc="lower center", ncol=3, bbox_to_anchor=(0.5, -0.02), frameon=False)
    fig.tight_layout()
    fig.subplots_adjust(bottom=0.18)
    q1.save_figure(fig, "q3_clean_fig1_technology_capacity_space")
    plt.close(fig)


def plot_capacity_gain_cost_efficiency(technology_gain: pd.DataFrame) -> None:
    """图2：容量收益与轻量化成本权衡。"""

    fig, ax = plt.subplots(figsize=(5.8, 3.8))
    colors = {"city": "#2f6f9f", "long": "#b45f3c"}
    markers = {"city": "o", "long": "^"}
    data = technology_gain[technology_gain["lightweight_level"] != "P0"].copy()
    data["lightweight_cost_10k"] = data["lightweight_cost_yuan"] / 10000.0
    size = 48 + 8 * data["configuration_width_gain_kwh"].clip(lower=0)
    for scenario in q1.SCENARIOS:
        sub = data[data["scenario"] == scenario.name]
        ax.scatter(
            sub["lightweight_cost_10k"],
            sub["lower_bound_gain_kwh"],
            s=size.loc[sub.index],
            color=colors[scenario.name],
            marker=markers[scenario.name],
            alpha=0.80,
            edgecolor="#ffffff",
            linewidth=0.7,
            label=scenario.label,
        )
        for _, row in sub.iterrows():
            ax.annotate(
                row["lightweight_short_label"],
                (row["lightweight_cost_10k"], row["lower_bound_gain_kwh"]),
                xytext=(3, 4),
                textcoords="offset points",
                fontsize=7.5,
            )
    ax.set_xlabel("轻量化投入代理成本 (万元)")
    ax.set_ylabel("需求容量下界下降量 (kWh)")
    ax.grid(True, linestyle="--", alpha=0.55)
    ax.legend(loc="best")
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    q1.save_figure(fig, "q3_clean_fig2_capacity_gain_cost_efficiency")
    plt.close(fig)


def plot_parameter_sensitivity(sensitivity: pd.DataFrame) -> None:
    """图3：关键参数敏感性排序。"""

    labels = (
        sensitivity[["parameter", "parameter_label"]]
        .drop_duplicates()
        .set_index("parameter")["parameter_label"]
    )
    order = (
        sensitivity.groupby("parameter")["capacity_sensitivity"]
        .apply(lambda s: s.abs().max())
        .sort_values()
        .index.tolist()
    )
    y = np.arange(len(order))
    fig, axes = plt.subplots(1, 2, figsize=(7.2, 3.6), sharey=True)
    metrics = [
        ("capacity_sensitivity", "最优容量敏感性"),
        ("cost_sensitivity", "最优成本敏感性"),
    ]
    colors = {"city": "#2f6f9f", "long": "#b45f3c"}
    for ax, (metric, xlabel) in zip(axes, metrics):
        for offset, scenario in [(-0.18, q1.SCENARIOS[0]), (0.18, q1.SCENARIOS[1])]:
            values = (
                sensitivity[sensitivity["scenario"] == scenario.name]
                .set_index("parameter")
                .loc[order, metric]
            )
            ax.barh(y + offset, values, height=0.32, color=colors[scenario.name], alpha=0.82, label=scenario.label)
        ax.axvline(0, color="#444444", linewidth=0.8)
        ax.set_xlabel(xlabel)
        ax.grid(axis="x", linestyle="--", alpha=0.55)
        ax.spines[["top", "right"]].set_visible(False)
    axes[0].set_yticks(y)
    axes[0].set_yticklabels([labels.loc[p] for p in order])
    axes[1].legend(loc="upper center", bbox_to_anchor=(0.5, -0.13), ncol=2)
    fig.tight_layout()
    fig.subplots_adjust(bottom=0.18)
    q1.save_figure(fig, "q3_clean_fig3_parameter_sensitivity")
    plt.close(fig)


def plot_density_effect(density_effect: pd.DataFrame) -> None:
    """图4：能量密度技术水平变化对最优容量的影响。"""

    fig, ax = plt.subplots(figsize=(5.8, 3.6))
    colors = {"city": "#2f6f9f", "long": "#b45f3c"}
    for scenario in q1.SCENARIOS:
        sub = density_effect[density_effect["scenario"] == scenario.name].sort_values("density_lambda")
        ax.plot(
            sub["density_lambda"],
            sub["capacity_kwh"],
            marker="o",
            markersize=4,
            linewidth=1.8,
            color=colors[scenario.name],
            label=scenario.label,
        )
        row = sub.iloc[-1]
        ax.annotate(
            row["lightweight_short_label"],
            (row["density_lambda"], row["capacity_kwh"]),
            xytext=(4, 0),
            textcoords="offset points",
            fontsize=7.5,
            color=colors[scenario.name],
            va="center",
        )
    ax.set_xlabel("电池能量密度技术水平系数")
    ax.set_ylabel("代表性最优容量 (kWh)")
    ax.grid(True, linestyle="--", alpha=0.55)
    ax.legend(loc="best")
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    q1.save_figure(fig, "q3_clean_fig4_density_effect")
    plt.close(fig)


def plot_robustness(samples: pd.DataFrame) -> None:
    """图5：不确定扰动下的容量分布和技术组合频率。"""

    fig, axes = plt.subplots(1, 2, figsize=(7.2, 3.6))
    feasible = samples[samples["feasible"]].copy()
    data = [
        feasible[feasible["scenario"] == scenario.name]["capacity_kwh"].to_numpy()
        for scenario in q1.SCENARIOS
    ]
    axes[0].boxplot(
        data,
        tick_labels=[scenario.label for scenario in q1.SCENARIOS],
        patch_artist=True,
        boxprops={"facecolor": "#d9e8f2", "edgecolor": "#355c7d"},
        medianprops={"color": "#8c3b2e", "linewidth": 1.4},
        whiskerprops={"color": "#555555"},
        capprops={"color": "#555555"},
    )
    axes[0].set_ylabel("最优容量 (kWh)")
    axes[0].grid(axis="y", linestyle="--", alpha=0.55)
    axes[0].spines[["top", "right"]].set_visible(False)

    counts = (
        feasible.groupby(["scenario_label", "lightweight_short_label"])
        .size()
        .reset_index(name="count")
    )
    counts["frequency"] = counts["count"] / counts.groupby("scenario_label")["count"].transform("sum")
    freq = counts[["scenario_label", "lightweight_short_label", "frequency"]]
    pivot = freq.pivot(index="scenario_label", columns="lightweight_short_label", values="frequency").fillna(0)
    pivot = pivot.reindex([scenario.label for scenario in q1.SCENARIOS])
    bottoms = np.zeros(len(pivot))
    palette = {
        "无轻量化": "#c9c9c9",
        "CTP": "#8bb6d6",
        "CTB": "#6f9e8f",
        "CTC": "#d2a45f",
        "CTC+全铝": "#b66b5d",
    }
    for col in pivot.columns:
        color = palette.get(col, "#999999")
        axes[1].bar(pivot.index, pivot[col], bottom=bottoms, label=col, color=color, edgecolor="#ffffff", linewidth=0.5)
        bottoms += pivot[col].to_numpy()
        for i, value in enumerate(pivot[col].to_numpy()):
            if value > 0.08:
                axes[1].text(i, bottoms[i] - value / 2, f"{col}\n{value:.0%}", ha="center", va="center", fontsize=8, color="#ffffff")
    axes[1].set_ylim(0, 1.0)
    axes[1].set_ylabel("技术组合选择频率")
    axes[1].grid(axis="y", linestyle="--", alpha=0.55)
    axes[1].legend(loc="upper center", bbox_to_anchor=(0.5, -0.12), ncol=3)
    axes[1].spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    q1.save_figure(fig, "q3_clean_fig5_robustness")
    plt.close(fig)


# =============================================================================
# 输出
# =============================================================================


def export_tables(result: Q3Result) -> None:
    """保存第三问结果表。"""

    q1.TABLE_DIR.mkdir(parents=True, exist_ok=True)
    pd.DataFrame([pkg.__dict__ for pkg in TECH_PACKAGES]).to_csv(
        q1.TABLE_DIR / "q3_clean_technology_packages.csv",
        index=False,
        encoding="utf-8-sig",
    )
    result.base_optima.to_csv(q1.TABLE_DIR / "q3_clean_base_optima.csv", index=False, encoding="utf-8-sig")
    result.base_intervals.to_csv(q1.TABLE_DIR / "q3_clean_capacity_intervals.csv", index=False, encoding="utf-8-sig")
    result.technology_gain.to_csv(q1.TABLE_DIR / "q3_clean_technology_capacity_gain.csv", index=False, encoding="utf-8-sig")
    result.density_effect.to_csv(q1.TABLE_DIR / "q3_clean_density_effect.csv", index=False, encoding="utf-8-sig")
    result.sensitivity.to_csv(q1.TABLE_DIR / "q3_clean_parameter_sensitivity.csv", index=False, encoding="utf-8-sig")
    result.robustness_samples.to_csv(q1.TABLE_DIR / "q3_clean_robustness_samples.csv", index=False, encoding="utf-8-sig")
    result.robustness_summary.to_csv(q1.TABLE_DIR / "q3_clean_robustness_summary.csv", index=False, encoding="utf-8-sig")
    result.decision_mapping.to_csv(q1.TABLE_DIR / "q3_clean_decision_mapping.csv", index=False, encoding="utf-8-sig")


def export_run_report(result: Q3Result) -> None:
    """保存第三问运行报告。"""

    opt_cols = [
        "scenario_label",
        "capacity_kwh",
        "density_wh_per_kg",
        "battery_mass_kg",
        "lightweight_short_label",
        "lightweight_kg",
        "scenario_range_km",
        "q2_score",
        "cost_yuan",
    ]
    opt_view = result.base_optima[opt_cols].rename(
        columns={
            "scenario_label": "场景",
            "capacity_kwh": "代表性最优容量(kWh)",
            "density_wh_per_kg": "能量密度(Wh/kg)",
            "battery_mass_kg": "电池质量(kg)",
            "lightweight_short_label": "技术组合",
            "lightweight_kg": "等效减重(kg)",
            "scenario_range_km": "场景续航(km)",
            "q2_score": "综合得分",
            "cost_yuan": "成本代理(元)",
        }
    )

    gain_view = result.technology_gain[
        [
            "scenario_label",
            "lightweight_short_label",
            "nominal_lightweight_kg",
            "capacity_min_kwh",
            "capacity_max_kwh",
            "lower_bound_gain_kwh",
            "gain_per_10k_yuan",
        ]
    ].rename(
        columns={
            "scenario_label": "场景",
            "lightweight_short_label": "技术组合",
            "nominal_lightweight_kg": "等效减重(kg)",
            "capacity_min_kwh": "容量下界(kWh)",
            "capacity_max_kwh": "容量上界(kWh)",
            "lower_bound_gain_kwh": "下界下降(kWh)",
            "gain_per_10k_yuan": "容量收益(kWh/万元)",
        }
    )

    sens_view = result.sensitivity[
        [
            "scenario_label",
            "parameter_label",
            "capacity_sensitivity",
            "cost_sensitivity",
            "lower_bound_sensitivity",
            "switch_flag",
        ]
    ].rename(
        columns={
            "scenario_label": "场景",
            "parameter_label": "参数",
            "capacity_sensitivity": "容量敏感性",
            "cost_sensitivity": "成本敏感性",
            "lower_bound_sensitivity": "下界敏感性",
            "switch_flag": "是否方案切换",
        }
    )

    report = f"""# 第三问 clean 版运行报告

## 求解说明

第三问在第一问政策合规候选集和第二问分场景优化目标基础上，新增等效轻量化技术组合、
容量增益指标、关键参数敏感性和 Monte Carlo 情景鲁棒性分析。技术组合减重是情景参数，
不是 CTP、CTB、CTC 或全铝车身的单项真实实测值。

## 基准最优方案

{q1.markdown_table(opt_view, float_digits=3)}

## 技术减重--容量增益

{q1.markdown_table(gain_view, float_digits=3)}

## 参数敏感性

{q1.markdown_table(sens_view, float_digits=3)}

## 鲁棒性摘要

{q1.markdown_table(result.robustness_summary, float_digits=3)}

## 输出文件

- `05_code/q3_clean_solver.py`
- `07_tables/q3_clean_technology_packages.csv`
- `07_tables/q3_clean_base_optima.csv`
- `07_tables/q3_clean_capacity_intervals.csv`
- `07_tables/q3_clean_technology_capacity_gain.csv`
- `07_tables/q3_clean_density_effect.csv`
- `07_tables/q3_clean_parameter_sensitivity.csv`
- `07_tables/q3_clean_robustness_samples.csv`
- `07_tables/q3_clean_robustness_summary.csv`
- `07_tables/q3_clean_decision_mapping.csv`
- `06_figures/q3_clean_fig1_technology_capacity_space.png/.svg`
- `06_figures/q3_clean_fig2_capacity_gain_cost_efficiency.png/.svg`
- `06_figures/q3_clean_fig3_parameter_sensitivity.png/.svg`
- `06_figures/q3_clean_fig4_density_effect.png/.svg`
- `06_figures/q3_clean_fig5_robustness.png/.svg`
"""
    q1.AUDIT_DIR.mkdir(parents=True, exist_ok=True)
    (q1.AUDIT_DIR / "q3_clean_run_report.md").write_text(report, encoding="utf-8")


def solve_q3() -> Q3Result:
    """运行第三问完整求解流程。"""

    q1.ensure_dirs()
    q1.set_chinese_style()
    base_policy, base_scenario_all, base_optima, base_intervals = solve_for_params(Q3Params())
    technology_gain = build_technology_gain(base_intervals, base_optima)
    density_effect = build_density_effect()
    sensitivity = build_parameter_sensitivity(base_optima, base_intervals)
    robustness_samples, robustness_summary = build_robustness_samples()
    decision_mapping = build_decision_mapping(sensitivity, technology_gain)
    return Q3Result(
        base_policy=base_policy,
        base_scenario_all=base_scenario_all,
        base_optima=base_optima,
        base_intervals=base_intervals,
        technology_gain=technology_gain,
        density_effect=density_effect,
        sensitivity=sensitivity,
        robustness_samples=robustness_samples,
        robustness_summary=robustness_summary,
        decision_mapping=decision_mapping,
    )


def main() -> None:
    result = solve_q3()
    export_tables(result)
    plot_technology_capacity_space(result.technology_gain, result.base_optima)
    plot_capacity_gain_cost_efficiency(result.technology_gain)
    plot_parameter_sensitivity(result.sensitivity)
    plot_density_effect(result.density_effect)
    plot_robustness(result.robustness_samples)
    export_run_report(result)
    print("第三问 clean 版求解完成。")
    print(result.base_optima[["scenario_label", "capacity_kwh", "lightweight_short_label", "q2_score"]])


if __name__ == "__main__":
    main()
