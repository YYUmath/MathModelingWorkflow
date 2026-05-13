"""问题二独立求解脚本。

本脚本在问题一 clean 版政策合规候选集基础上，增加第二问要求的
续航需求、政策合规要求和整车轻量化需求目标函数，分别求解城市通勤
与长途出行两种情况下的最优电池容量，并给出题面中型 SUV 样车的
合规容量区间。

说明：
1. 本脚本导入 `q1_clean_solver.py` 中的政策合规模型，保证第二问承接第一问；
2. 输出全部采用 `q2_clean_*` 前缀，不覆盖第一问结果；
3. 题面未给中型 SUV 的真实基准电池容量，主情景沿用第一问 clean 版
   `BASE_CAPACITY_KWH=60 kWh`，并在报告中说明其为情景参数。
"""

from __future__ import annotations

from dataclasses import dataclass

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.lines import Line2D

import q1_clean_solver as q1


# =============================================================================
# 第二问目标函数参数
# =============================================================================

# 续航需求适配目标：鼓励满足需求并保留适度冗余，而不是无上限堆容量。
RANGE_TARGET_RESERVE = {
    "city": 0.08,  # 城市通勤保留约 8% 续航冗余
    "long": 0.04,  # 长途出行保留约 4% 续航冗余
}
RANGE_SCORE_WIDTH = {
    "city": 0.16,
    "long": 0.10,
}

# 第二问代表性方案的折中权重。第二问不替代第一问目标，而是在第一问
# 成本、续航和综合合规裕度基础上，增加续航适配、政策合规和轻量化三目标。
Q2_SCORE_WEIGHTS = {
    "cost": 0.20,
    "range": 0.15,
    "composite": 0.15,
    "range_need": 0.20,
    "policy": 0.15,
    "lightweight": 0.15,
}


@dataclass(frozen=True)
class Q2Result:
    """第二问求解结果容器。"""

    policy: pd.DataFrame
    scenario_all: pd.DataFrame
    pareto_sets: dict[str, pd.DataFrame]
    optima: pd.DataFrame
    intervals: pd.DataFrame
    joint_interval: pd.DataFrame


# =============================================================================
# 第二问指标与目标函数
# =============================================================================


def range_need_score(
    range_km: pd.Series,
    demand_km: float,
    scenario_name: str,
) -> pd.Series:
    """续航需求适配度。

    该指标以需求里程为中心：不足需求不可行；在可行候选集中，适度冗余得分最高，
    过大续航会因容量和质量冗余降低适配性，从而避免“容量越大越好”。
    """

    reserve_ratio = (range_km - demand_km) / demand_km
    target = RANGE_TARGET_RESERVE[scenario_name]
    width = RANGE_SCORE_WIDTH[scenario_name]
    return np.exp(-((reserve_ratio - target) / width) ** 2)


def add_q2_objectives(policy_df: pd.DataFrame, scenario: q1.Scenario) -> pd.DataFrame:
    """在第一问三目标基础上加入第二问三个新增目标函数。"""

    df = q1.add_scenario_metrics(policy_df, scenario)
    if df.empty:
        return df

    # 目标一：续航需求适配度，强调满足特定场景需求而非盲目最大续航。
    df["range_need_score"] = range_need_score(
        df["scenario_range_km"],
        scenario.demand_km,
        scenario.name,
    )

    # 目标二：政策合规要求，采用法规电耗相对裕度作为政策得分。
    df["policy_score"] = q1.normalize_positive(df["g_E"])

    # 目标三：整车轻量化需求，采用轻量化减重比例。
    df["lightweight_score"] = df["lightweight_kg"] / max(level.reduction_kg for level in q1.LIGHTWEIGHT_LEVELS)

    # 第一问继承目标：成本、续航和综合合规裕度。
    df["cost_score"] = q1.normalize_negative(df["cost_yuan"])
    df["range_score"] = q1.normalize_positive(df["scenario_range_km"])
    df["composite_score"] = q1.normalize_positive(df["H"])

    df["q2_score"] = (
        Q2_SCORE_WEIGHTS["cost"] * df["cost_score"]
        + Q2_SCORE_WEIGHTS["range"] * df["range_score"]
        + Q2_SCORE_WEIGHTS["composite"] * df["composite_score"]
        + Q2_SCORE_WEIGHTS["range_need"] * df["range_need_score"]
        + Q2_SCORE_WEIGHTS["policy"] * df["policy_score"]
        + Q2_SCORE_WEIGHTS["lightweight"] * df["lightweight_score"]
    )
    return df


def choose_q2_optimum(pareto_df: pd.DataFrame) -> pd.Series:
    """从第二问 Pareto 集中选取代表性最优方案。"""

    if pareto_df.empty:
        raise RuntimeError("第二问 Pareto 集为空，无法选择最优方案。")

    return pareto_df.sort_values(
        by=[
            "q2_score",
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


def solve_q2_scenarios(policy: pd.DataFrame) -> tuple[pd.DataFrame, dict[str, pd.DataFrame], pd.DataFrame]:
    """分别求解城市通勤和长途出行场景。"""

    scenario_frames: list[pd.DataFrame] = []
    pareto_sets: dict[str, pd.DataFrame] = {}
    optima: list[pd.Series] = []

    for scenario in q1.SCENARIOS:
        df = add_q2_objectives(policy, scenario)
        scenario_frames.append(df)

        front = q1.pareto_front(
            df,
            minimize_cols=("cost_yuan",),
            maximize_cols=(
                "scenario_range_km",
                "H",
                "range_need_score",
                "policy_score",
                "lightweight_score",
            ),
        )
        front = front.sort_values(["cost_yuan", "capacity_kwh"]).reset_index(drop=True)
        pareto_sets[scenario.name] = front

        best = choose_q2_optimum(front).copy()
        best["scenario"] = scenario.name
        best["scenario_label"] = scenario.label
        best["scenario_demand_km"] = scenario.demand_km
        optima.append(best)

    return pd.concat(scenario_frames, ignore_index=True), pareto_sets, pd.DataFrame(optima).reset_index(drop=True)


# =============================================================================
# 中型 SUV 合规容量区间
# =============================================================================


def build_suv_intervals(policy: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """计算中型 SUV 样车的合规容量区间。

    区间分为：
    1. 政策合规区间：只要求 GB 电耗限值合规；
    2. 城市通勤区间：政策合规且满足 350 km 需求；
    3. 长途出行区间：政策合规且满足 600 km 需求；
    4. 双场景联合区间：同时满足城市和长途需求。
    """

    rows: list[dict[str, float | int | str]] = []

    def append_interval(label: str, df: pd.DataFrame, level_name: str = "all", level_label: str = "全部轻量化水平") -> None:
        if df.empty:
            rows.append(
                {
                    "interval_type": label,
                    "lightweight_level": level_name,
                    "lightweight_label": level_label,
                    "n": 0,
                    "capacity_min_kwh": np.nan,
                    "capacity_max_kwh": np.nan,
                    "min_cost_yuan": np.nan,
                    "max_policy_margin": np.nan,
                }
            )
            return

        rows.append(
            {
                "interval_type": label,
                "lightweight_level": level_name,
                "lightweight_label": level_label,
                "n": len(df),
                "capacity_min_kwh": df["capacity_kwh"].min(),
                "capacity_max_kwh": df["capacity_kwh"].max(),
                "min_cost_yuan": df["cost_yuan"].min(),
                "max_policy_margin": df["m_E"].max(),
            }
        )

    append_interval("policy_only", policy)

    scenario_feasible = {}
    for scenario in q1.SCENARIOS:
        df = q1.add_scenario_metrics(policy, scenario)
        scenario_feasible[scenario.name] = df
        append_interval(scenario.name, df)
        for level in q1.LIGHTWEIGHT_LEVELS:
            sub = df[df["lightweight_level"] == level.name]
            append_interval(scenario.name, sub, level.name, level.label)

    # 同一设计同时满足两类出行场景。由于所有列均从 policy 派生，可用决策变量键合并。
    design_keys = ["density_wh_per_kg", "battery_mass_kg", "lightweight_level"]
    city_keys = scenario_feasible["city"][design_keys]
    long_keys = scenario_feasible["long"][design_keys]
    joint_keys = city_keys.merge(long_keys.drop_duplicates(), on=design_keys, how="inner").drop_duplicates()
    joint = policy.merge(joint_keys, on=design_keys, how="inner")
    append_interval("joint_city_long", joint)
    for level in q1.LIGHTWEIGHT_LEVELS:
        sub = joint[joint["lightweight_level"] == level.name]
        append_interval("joint_city_long", sub, level.name, level.label)

    intervals = pd.DataFrame(rows)
    joint_interval = intervals[intervals["interval_type"] == "joint_city_long"].reset_index(drop=True)
    return intervals, joint_interval


# =============================================================================
# 图表输出
# =============================================================================


def plot_q2_three_objective_pareto(
    pareto_sets: dict[str, pd.DataFrame],
    optima: pd.DataFrame,
) -> None:
    """图1：第二问新增三目标的 Pareto 三维投影。

    第二问正式求解采用六目标非支配筛选；三维图只展示新增的续航适配、
    政策合规和轻量化三项目标，成本、续航和综合合规裕度在表格中保留。
    """

    fig = plt.figure(figsize=(5.9, 4.5))
    ax = fig.add_subplot(111, projection="3d")
    ax.set_proj_type("ortho")
    markers = {"city": "o", "long": "^"}
    last_scatter = None
    x_values: list[pd.Series] = []
    y_values: list[pd.Series] = []
    z_values: list[pd.Series] = []

    for scenario in q1.SCENARIOS:
        front = pareto_sets[scenario.name].copy().sort_values("capacity_kwh")
        if len(front) > 150:
            idx = np.linspace(0, len(front) - 1, 150).round().astype(int)
            front = front.iloc[idx]
        x_values.append(front["range_need_score"])
        y_values.append(front["policy_score"])
        z_values.append(front["lightweight_score"])
        last_scatter = ax.scatter(
            front["range_need_score"],
            front["policy_score"],
            front["lightweight_score"],
            c=front["capacity_kwh"],
            cmap="YlGnBu",
            marker=markers[scenario.name],
            s=17,
            alpha=0.74,
            edgecolors="#59636d",
            linewidths=0.18,
            label=scenario.label,
        )
        best = optima[optima["scenario"] == scenario.name].iloc[0]
        ax.scatter(
            best["range_need_score"],
            best["policy_score"],
            best["lightweight_score"],
            c=[best["capacity_kwh"]],
            cmap="YlGnBu",
            marker="*",
            s=110,
            edgecolors="#222222",
            linewidths=0.8,
            zorder=8,
        )

    def padded_limits(series_list: list[pd.Series], pad: float = 0.035) -> tuple[float, float]:
        values = pd.concat(series_list).to_numpy(dtype=float)
        lo = max(0.0, float(np.nanmin(values)) - pad)
        hi = min(1.02, float(np.nanmax(values)) + pad)
        return lo, hi

    ax.set_xlabel("$F_R$ 续航需求", labelpad=4, fontsize=8.2)
    ax.set_ylabel("$F_E$ 政策合规", labelpad=4, fontsize=8.2)
    ax.set_zlabel("$F_L$", labelpad=2, fontsize=8.2)
    ax.set_xlim(*padded_limits(x_values))
    ax.set_ylim(*padded_limits(y_values))
    ax.set_zlim(*padded_limits(z_values, pad=0.05))
    ax.view_init(elev=22, azim=-54)
    ax.tick_params(axis="both", labelsize=7.6, pad=0)
    for axis in (ax.xaxis, ax.yaxis, ax.zaxis):
        axis.pane.set_facecolor((1, 1, 1, 0))
        axis.pane.set_edgecolor("#d7d7d7")
    ax.grid(True, color="#e6e6e6", linewidth=0.45)
    legend_handles = [
        Line2D([0], [0], marker="o", color="none", markerfacecolor="#6ec6d0", markeredgecolor="#4a4a4a", markersize=6, label="城市通勤"),
        Line2D([0], [0], marker="^", color="none", markerfacecolor="#f1f5b8", markeredgecolor="#4a4a4a", markersize=6, label="长途出行"),
        Line2D([0], [0], marker="*", color="none", markerfacecolor="white", markeredgecolor="#222222", markersize=9, label="推荐方案"),
    ]
    ax.legend(handles=legend_handles, loc="upper left", frameon=False, fontsize=7.4, handletextpad=0.45, borderpad=0.1)
    if last_scatter is not None:
        cb = fig.colorbar(last_scatter, ax=ax, pad=0.10, fraction=0.034, shrink=0.78)
        cb.set_label("电池容量 x (kWh)", fontsize=8.2)
        cb.ax.tick_params(labelsize=7.6)
    q1.save_figure(fig, "q2_clean_fig1_three_objective_pareto")
    plt.close(fig)


def plot_q2_capacity_feasibility_map(
    policy: pd.DataFrame,
    scenario_all: pd.DataFrame,
    intervals: pd.DataFrame,
    optima: pd.DataFrame,
) -> None:
    """图2：中型 SUV 容量可行域随约束叠加的收缩。"""

    rows = [
        ("policy_only", "政策合规", "#7b9bb8"),
        ("city", "城市通勤", "#65a6a5"),
        ("long", "长途出行", "#dd9368"),
        ("joint_city_long", "双场景联合", "#cc6f5d"),
    ]
    interval_all = intervals[intervals["lightweight_level"] == "all"].set_index("interval_type")
    fig, ax = plt.subplots(figsize=(6.9, 3.15))
    y_positions = np.arange(len(rows))[::-1]
    for y, (interval_type, label, color) in zip(y_positions, rows):
        row = interval_all.loc[interval_type]
        low = row["capacity_min_kwh"]
        high = row["capacity_max_kwh"]
        ax.hlines(y, low, high, color=color, linewidth=9, alpha=0.72)
        ax.scatter([low, high], [y, y], color=color, s=28, zorder=4)
        ax.text(35.2, y, label, ha="right", va="center", fontsize=8.4)
        ax.text((low + high) / 2, y, f"{low:.1f}--{high:.1f}", ha="center", va="center", fontsize=7.7, color="#1f1f1f")

    city_low = interval_all.loc["city", "capacity_min_kwh"]
    long_low = interval_all.loc["long", "capacity_min_kwh"]
    ax.annotate(
        "",
        xy=(long_low, 1.45),
        xytext=(city_low, 1.45),
        arrowprops={"arrowstyle": "<->", "color": "#444444", "linewidth": 0.9},
    )
    ax.text(
        (city_low + long_low) / 2,
        1.58,
        f"下界抬升 {long_low - city_low:.1f} kWh",
        fontsize=8,
        ha="center",
        va="center",
    )
    opt_color = {"city": "#2f6fbb", "long": "#c8553d"}
    for scenario in q1.SCENARIOS:
        best = optima[optima["scenario"] == scenario.name].iloc[0]
        ax.axvline(best["capacity_kwh"], color=opt_color[scenario.name], linestyle="--", linewidth=1.1, alpha=0.86)
        ax.text(
            best["capacity_kwh"],
            len(rows) - 0.18,
            f"{scenario.label} {best['capacity_kwh']:.1f}",
            color=opt_color[scenario.name],
            fontsize=7.4,
            ha="center",
            va="bottom",
        )

    finite_lows = interval_all["capacity_min_kwh"].dropna()
    finite_highs = interval_all["capacity_max_kwh"].dropna()
    x_min = max(0.0, float(finite_lows.min()) - 0.06 * float(finite_highs.max() - finite_lows.min()))
    x_max = float(finite_highs.max()) + 0.06 * float(finite_highs.max() - finite_lows.min())
    ax.set_xlim(x_min, x_max)
    ax.set_ylim(-0.42, len(rows) - 0.02)
    ax.set_xlabel("电池容量 x (kWh)", fontsize=9)
    ax.set_yticks([])
    ax.tick_params(axis="x", labelsize=8.5)
    ax.grid(axis="x", linestyle="--", color="#d8d8d8", alpha=0.65)
    ax.spines[["top", "right", "left"]].set_visible(False)
    q1.save_figure(fig, "q2_clean_fig2_capacity_feasibility_map")
    plt.close(fig)


def plot_q2_optima_engineering_profile(optima: pd.DataFrame) -> None:
    """图3：两种场景推荐方案的工程参数对照。"""

    city = optima[optima["scenario"] == "city"].iloc[0]
    long = optima[optima["scenario"] == "long"].iloc[0]
    rows = [
        ("推荐容量", "kWh", city["capacity_kwh"], long["capacity_kwh"]),
        ("场景续航", "km", city["scenario_range_km"], long["scenario_range_km"]),
        ("电池包质量", "kg", city["battery_mass_kg"], long["battery_mass_kg"]),
        ("整备质量", "kg", city["curb_mass_kg"], long["curb_mass_kg"]),
        ("认证电耗", "kWh/100 km", city["E_cert"], long["E_cert"]),
        ("电耗裕度", "kWh/100 km", city["m_E"], long["m_E"]),
    ]
    plot_rows = []
    for label, unit, city_value, long_value in rows:
        pct = (long_value - city_value) / city_value * 100
        plot_rows.append((label, unit, city_value, long_value, pct))

    fig, ax = plt.subplots(figsize=(6.8, 3.35))
    y = np.arange(len(plot_rows))[::-1]
    pct_values = np.array([item[4] for item in plot_rows])
    colors = np.where(pct_values >= 0, "#dd8452", "#4c78a8")
    ax.barh(y, pct_values, height=0.44, color=colors, alpha=0.82)
    ax.axvline(0, color="#333333", linewidth=0.8)
    for yi, (label, unit, city_value, long_value, pct) in zip(y, plot_rows):
        ax.text(-24, yi, f"{label}\n({unit})", ha="right", va="center", fontsize=8.1)
        label_x = pct + 3 if pct >= 0 else 3
        label_ha = "left"
        ax.text(
            label_x,
            yi,
            f"{pct:+.1f}%  {city_value:.1f}->{long_value:.1f}",
            ha=label_ha,
            va="center",
            fontsize=7.8,
            color="#222222" if pct >= 0 else "#2f5f8f",
        )

    ax.set_yticks([])
    ax.set_xlabel("长途出行相对城市通勤变化率 (%)", fontsize=8.6)
    ax.set_xlim(-30, max(130, float(pct_values.max()) + 24))
    ax.tick_params(axis="x", labelsize=8)
    ax.grid(axis="x", linestyle="--", color="#d8d8d8", alpha=0.65)
    ax.spines[["top", "right", "left"]].set_visible(False)
    q1.save_figure(fig, "q2_clean_fig3_optimum_engineering_profile")
    plt.close(fig)


# =============================================================================
# 结果保存与报告
# =============================================================================


def export_q2_tables(result: Q2Result) -> None:
    """保存第二问表格。"""

    q1.TABLE_DIR.mkdir(parents=True, exist_ok=True)
    result.scenario_all.to_csv(q1.TABLE_DIR / "q2_clean_scenario_candidates.csv", index=False, encoding="utf-8-sig")
    result.optima.to_csv(q1.TABLE_DIR / "q2_clean_optimal_capacities.csv", index=False, encoding="utf-8-sig")
    result.intervals.to_csv(q1.TABLE_DIR / "q2_clean_suv_capacity_intervals.csv", index=False, encoding="utf-8-sig")
    result.joint_interval.to_csv(q1.TABLE_DIR / "q2_clean_suv_joint_interval.csv", index=False, encoding="utf-8-sig")
    for scenario_name, front in result.pareto_sets.items():
        front.to_csv(q1.TABLE_DIR / f"q2_clean_pareto_{scenario_name}.csv", index=False, encoding="utf-8-sig")


def export_q2_report(result: Q2Result) -> None:
    """保存第二问运行报告。"""

    cols = [
        "scenario_label",
        "capacity_kwh",
        "density_wh_per_kg",
        "battery_mass_kg",
        "lightweight_label",
        "scenario_range_km",
        "range_score",
        "composite_score",
        "range_need_score",
        "policy_score",
        "lightweight_score",
        "cost_score",
        "q2_score",
        "cost_yuan",
    ]
    opt_view = result.optima[cols].rename(
        columns={
            "scenario_label": "场景",
            "capacity_kwh": "最优容量(kWh)",
            "density_wh_per_kg": "能量密度(Wh/kg)",
            "battery_mass_kg": "电池质量(kg)",
            "lightweight_label": "轻量化水平",
            "scenario_range_km": "场景续航(km)",
            "range_score": "续航得分",
            "composite_score": "综合合规裕度得分",
            "range_need_score": "续航需求得分",
            "policy_score": "政策合规得分",
            "lightweight_score": "轻量化得分",
            "cost_score": "经济性得分",
            "q2_score": "综合得分",
            "cost_yuan": "代理成本(元)",
        }
    )

    interval_view = result.intervals[
        result.intervals["lightweight_level"] == "all"
    ][
        [
            "interval_type",
            "n",
            "capacity_min_kwh",
            "capacity_max_kwh",
            "min_cost_yuan",
            "max_policy_margin",
        ]
    ].rename(
        columns={
            "interval_type": "区间类型",
            "n": "可行解数",
            "capacity_min_kwh": "容量下界(kWh)",
            "capacity_max_kwh": "容量上界(kWh)",
            "min_cost_yuan": "最低代理成本(元)",
            "max_policy_margin": "最大电耗裕度",
        }
    )

    pareto_lines = []
    for scenario in q1.SCENARIOS:
        front = result.pareto_sets[scenario.name]
        feasible = result.scenario_all[result.scenario_all["scenario"] == scenario.name]
        pareto_lines.append(
            f"- {scenario.label}：场景可行解 {len(feasible)} 个，第二问 Pareto 解 {len(front)} 个。"
        )

    report = f"""# 第二问 clean 版运行报告

## 模型继承关系

第二问继承 `q1_clean_solver.py` 的政策合规候选集，即所有候选方案均已经满足
整车整备质量 `CM<3500 kg` 和 GB 36980.1-2025 电耗限值合规判定。第二问不替代第一问目标，而是在第一问
成本、续航和综合合规裕度三目标基础上，增加三个场景适配目标，形成六目标优化：

1. 成本最小化：沿用第一问代理直接成本；
2. 续航最大化：沿用第一问场景续航指标；
3. 综合合规裕度最大化：沿用第一问综合合规裕度 `H`；
4. 续航需求适配目标：鼓励满足城市通勤或长途出行需求，并保留适度冗余；
5. 政策合规要求目标：采用法规电耗相对裕度得分；
6. 整车轻量化需求目标：采用轻量化减重比例。

## 求解规模

{chr(10).join(pareto_lines)}

## 两种场景最优容量

{q1.markdown_table(opt_view, float_digits=3)}

## 中型 SUV 合规容量区间

题面给出的中型 SUV 样车参数为基础整备质量 1800 kg、基础电耗
12.0 kWh/100km。本文沿用第一问 clean 版 60 kWh 主情景基准容量，
用于保证第二问与第一问的相对质量模型口径一致。

{q1.markdown_table(interval_view, float_digits=3)}

## 输出文件

- `05_code/q2_clean_solver.py`
- `07_tables/q2_clean_scenario_candidates.csv`
- `07_tables/q2_clean_optimal_capacities.csv`
- `07_tables/q2_clean_suv_capacity_intervals.csv`
- `07_tables/q2_clean_suv_joint_interval.csv`
- `07_tables/q2_clean_pareto_city.csv`
- `07_tables/q2_clean_pareto_long.csv`
- `06_figures/q2_clean_fig1_three_objective_pareto.png/.svg`
- `06_figures/q2_clean_fig2_capacity_feasibility_map.png/.svg`
- `06_figures/q2_clean_fig3_optimum_engineering_profile.png/.svg`
"""
    q1.AUDIT_DIR.mkdir(parents=True, exist_ok=True)
    (q1.AUDIT_DIR / "q2_clean_run_report.md").write_text(report, encoding="utf-8")


def solve_q2() -> Q2Result:
    """运行第二问完整求解流程。"""

    q1.ensure_dirs()
    q1.set_chinese_style()
    policy = q1.enumerate_policy_candidates()
    scenario_all, pareto_sets, optima = solve_q2_scenarios(policy)
    intervals, joint_interval = build_suv_intervals(policy)
    return Q2Result(policy, scenario_all, pareto_sets, optima, intervals, joint_interval)


def main() -> None:
    result = solve_q2()
    export_q2_tables(result)
    plot_q2_three_objective_pareto(result.pareto_sets, result.optima)
    plot_q2_capacity_feasibility_map(result.policy, result.scenario_all, result.intervals, result.optima)
    plot_q2_optima_engineering_profile(result.optima)
    export_q2_report(result)
    print("第二问 clean 版求解完成。")
    print(result.optima[["scenario_label", "capacity_kwh", "scenario_range_km", "q2_score"]])


if __name__ == "__main__":
    main()
