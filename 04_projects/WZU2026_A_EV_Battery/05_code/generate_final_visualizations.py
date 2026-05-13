"""Generate the final visualization set and Word explanations.

The figures in this script are designed for the EV battery capacity paper after
the capacity upper bound is restored to 152 kWh.  All inputs come from the
project result tables, and each figure is paired with paper-ready explanatory
text in a Word document.
"""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt
from matplotlib import font_manager
from matplotlib.lines import Line2D

import q1_clean_solver as q1


PROJECT_ROOT = Path(__file__).resolve().parents[1]
TABLE_DIR = PROJECT_ROOT / "07_tables"
FIG_DIR = PROJECT_ROOT / "06_figures"
PAPER_DIR = PROJECT_ROOT / "08_paper"
AUDIT_DIR = PROJECT_ROOT / "09_audit"

OUTPUT_DOCX = PAPER_DIR / "final_visualization_explanations.docx"
OUTPUT_REPORT = AUDIT_DIR / "final_visualization_report.md"
OUTPUT_CONTACT_SHEET = FIG_DIR / "final_visualization_contact_sheet.png"


def ensure_dirs() -> None:
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    PAPER_DIR.mkdir(parents=True, exist_ok=True)
    AUDIT_DIR.mkdir(parents=True, exist_ok=True)


def set_style() -> None:
    candidates = [
        "Microsoft YaHei",
        "SimHei",
        "Noto Sans CJK SC",
        "Source Han Sans SC",
        "Arial Unicode MS",
    ]
    available = {font.name for font in font_manager.fontManager.ttflist}
    chosen = next((font for font in candidates if font in available), "DejaVu Sans")
    plt.rcParams.update(
        {
            "font.family": chosen,
            "axes.unicode_minus": False,
            "figure.dpi": 160,
            "savefig.dpi": 300,
            "axes.linewidth": 0.8,
            "axes.edgecolor": "#333333",
            "axes.labelcolor": "#222222",
            "font.size": 9,
            "axes.titlesize": 11,
            "axes.labelsize": 9.5,
            "xtick.labelsize": 8.2,
            "ytick.labelsize": 8.2,
            "legend.fontsize": 8.0,
            "figure.titlesize": 12,
            "xtick.color": "#333333",
            "ytick.color": "#333333",
            "grid.color": "#d8d8d8",
            "grid.linewidth": 0.55,
            "legend.frameon": False,
        }
    )


def save_figure(fig: plt.Figure, name: str) -> tuple[Path, Path]:
    png = FIG_DIR / f"{name}.png"
    svg = FIG_DIR / f"{name}.svg"
    fig.savefig(png, bbox_inches="tight", facecolor="white")
    fig.savefig(svg, bbox_inches="tight", facecolor="white")
    return png, svg


def load_data() -> dict[str, pd.DataFrame]:
    return {
        "q1_policy": pd.read_csv(TABLE_DIR / "q1_clean_policy_candidates.csv"),
        "q1_pareto_city": pd.read_csv(TABLE_DIR / "q1_clean_pareto_city.csv"),
        "q1_pareto_long": pd.read_csv(TABLE_DIR / "q1_clean_pareto_long.csv"),
        "q1_recommend": pd.read_csv(TABLE_DIR / "q1_clean_recommendations.csv"),
        "q2_pareto_city": pd.read_csv(TABLE_DIR / "q2_clean_pareto_city.csv"),
        "q2_pareto_long": pd.read_csv(TABLE_DIR / "q2_clean_pareto_long.csv"),
        "q2_opt": pd.read_csv(TABLE_DIR / "q2_clean_optimal_capacities.csv"),
        "q2_intervals": pd.read_csv(TABLE_DIR / "q2_clean_suv_capacity_intervals.csv"),
        "q3_sensitivity": pd.read_csv(TABLE_DIR / "q3_final_sensitivity.csv"),
        "q3_robust_samples": pd.read_csv(TABLE_DIR / "q3_final_robustness_samples.csv"),
        "q3_robust_summary": pd.read_csv(TABLE_DIR / "q3_final_robustness_summary.csv"),
        "q3_gain": pd.read_csv(TABLE_DIR / "q3_final_technology_gain.csv"),
    }


def evenly_sample(df: pd.DataFrame, n: int, sort_col: str) -> pd.DataFrame:
    if len(df) <= n:
        return df.copy()
    ordered = df.sort_values(sort_col).reset_index(drop=True)
    idx = np.linspace(0, len(ordered) - 1, n).round().astype(int)
    return ordered.iloc[np.unique(idx)].copy()


def plot_q1_coupling_3d() -> tuple[str, Path, Path, str]:
    densities = np.linspace(q1.ENERGY_DENSITY_MIN, q1.ENERGY_DENSITY_MAX, 220)
    cm_values = np.linspace(1380, 2240, 260)
    density_grid, cm_grid = np.meshgrid(densities, cm_values)
    e_lim_grid = np.vectorize(q1.gb_limit)(cm_grid)

    fig, axes = plt.subplots(1, 2, figsize=(12.6, 5.55), sharex=True, sharey=True)
    fig.subplots_adjust(left=0.07, right=0.91, top=0.83, bottom=0.18, wspace=0.10)
    fig.suptitle("边界来源：电池质量 m_b∈[180,760] kg，CM=1800+m_b-360-L", y=0.965, fontsize=10.5)
    levels = [(0.0, "无轻量化 L=0"), (200.0, "强轻量化 L=200 kg")]
    image = None
    for ax, (lightweight, title) in zip(axes, levels):
        image = ax.pcolormesh(
            density_grid,
            cm_grid,
            e_lim_grid,
            cmap="YlGnBu",
            shading="auto",
            vmin=float(np.nanmin(e_lim_grid)),
            vmax=float(np.nanmax(e_lim_grid)),
        )
        ax.contour(density_grid, cm_grid, e_lim_grid, levels=[12, 13, 14, 15, 16], colors="#ffffff", linewidths=0.55, alpha=0.78)
        cm_low = q1.BASE_MASS_KG + q1.BATTERY_MASS_MIN_KG - q1.BASE_BATTERY_MASS_KG - lightweight
        cm_high = q1.BASE_MASS_KG + q1.BATTERY_MASS_MAX_KG - q1.BASE_BATTERY_MASS_KG - lightweight
        ax.axhspan(cm_low, cm_high, color="#f8f8f8", alpha=0.16, ec="#1f3d5a", lw=0.9)
        ax.hlines([cm_low, cm_high], densities.min(), densities.max(), colors="#1f3d5a", linestyles=["--", "-"], linewidth=1.05)
        ax.text(
            densities.max() - 1,
            cm_high + 12,
            f"上界: m_b=760 kg -> CM={cm_high:.0f} kg",
            ha="right",
            va="bottom",
            fontsize=8.0,
            color="#1f3d5a",
            bbox={"facecolor": "white", "edgecolor": "none", "alpha": 0.78, "boxstyle": "round,pad=0.18"},
        )
        ax.text(
            densities.max() - 1,
            cm_low - 12,
            f"下界: m_b=180 kg -> CM={cm_low:.0f} kg",
            ha="right",
            va="top",
            fontsize=8.0,
            color="#1f3d5a",
            bbox={"facecolor": "white", "edgecolor": "none", "alpha": 0.78, "boxstyle": "round,pad=0.18"},
        )
        ax.set_title(title, pad=8)
        ax.set_xlabel("包级能量密度 e_b (Wh/kg)", labelpad=6)
        ax.grid(False)
        ax.tick_params(labelsize=8.2)
    axes[0].set_ylabel("整车整备质量 CM (kg)")

    cb = fig.colorbar(image, ax=axes, fraction=0.026, pad=0.02)
    cb.set_label("电耗限值 E_lim")
    fig.text(
        0.49,
        0.055,
        "L=0：1620≤CM≤2200 kg；L=200 kg：1420≤CM≤2000 kg。阴影带为电池质量边界映射后的整车质量可行区间。",
        ha="center",
        va="center",
        fontsize=8.8,
        color="#222222",
    )
    png, svg = save_figure(fig, "final_q1_coupling_3d_L0_L200")
    plt.close(fig)
    explanation = (
        "图1用二维热力图表示能量密度、整车整备质量和电耗限值三者关系。横轴为包级能量密度，纵轴为整车整备质量，颜色表示法规电耗限值 E_lim(CM)。"
        "两幅子图分别对应 L=0 和 L=200 kg，蓝色边界标出电池质量上下界映射到整车整备质量后的可行带。边界不是人为容量截断，而是由电池质量范围 m_b∈[180,760] kg 和整车质量传递式 CM=CM_b+m_b-m_{b0}-L=1800+m_b-360-L 推出：当 L=0 时，CM 下界和上界分别为 1620 kg、2200 kg；当 L=200 kg 时，分别为 1420 kg、2000 kg。"
        "由图可见，E_lim 的直接决定变量是 CM；轻量化技术通过降低 CM 改变车辆落入电耗限值分段函数的位置，而能量密度通过容量--电池质量关系影响 CM 的可行组合。"
    )
    return "图1  能量密度-整车质量-电耗限值二维耦合图", png, svg, explanation


def plot_q1_pareto_3d(data: dict[str, pd.DataFrame]) -> tuple[str, Path, Path, str]:
    fig = plt.figure(figsize=(12.4, 6.0), constrained_layout=True)
    scenario_meta = [
        ("city", "q1_pareto_city", "城市通勤", "#3d7ea6"),
        ("long", "q1_pareto_long", "长途出行", "#c76f4b"),
    ]

    sampled_fronts: dict[str, pd.DataFrame] = {}
    for scenario, key, _label, _color in scenario_meta:
        sampled_fronts[scenario] = evenly_sample(data[key], 360, "cost_yuan")
    all_fronts = pd.concat(sampled_fronts.values(), ignore_index=True)
    xlim = (float(all_fronts["cost_yuan"].min() / 10000.0) - 0.25, float(all_fronts["cost_yuan"].max() / 10000.0) + 0.25)
    ylim = (float(all_fronts["scenario_range_km"].min()) - 25, float(all_fronts["scenario_range_km"].max()) + 25)
    zlim = (float(all_fronts["H"].min()) - 0.025, float(all_fronts["H"].max()) + 0.025)

    sc = None
    for index, (scenario, key, label, color) in enumerate(scenario_meta, start=1):
        ax = fig.add_subplot(1, 2, index, projection="3d")
        front = sampled_fronts[scenario]
        sc = ax.scatter(
            front["cost_yuan"] / 10000.0,
            front["scenario_range_km"],
            front["H"],
            c=front["capacity_kwh"],
            cmap="YlGnBu",
            s=12,
            alpha=0.68,
            edgecolors="#42505a",
            linewidths=0.06,
        )
        rec = data["q1_recommend"][data["q1_recommend"]["scenario"] == scenario].iloc[0]
        ax.scatter(
            [rec["cost_yuan"] / 10000.0],
            [rec["scenario_range_km"]],
            [rec["H"]],
            color=color,
            marker="*",
            s=230,
            edgecolors="#222222",
            linewidths=0.9,
            depthshade=False,
        )
        ax.set_title(label, pad=8)
        ax.set_xlabel("成本 C (万元)", labelpad=7)
        ax.set_ylabel("续航 R_s (km)", labelpad=7)
        ax.set_zlabel("综合裕度 H", labelpad=6)
        ax.set_xlim(*xlim)
        ax.set_ylim(*ylim)
        ax.set_zlim(*zlim)
        ax.view_init(elev=22, azim=-42)
        ax.grid(True, alpha=0.28)
        ax.tick_params(labelsize=7.8, pad=1)

    star_handle = Line2D([0], [0], marker="*", color="none", markerfacecolor="#ffffff", markeredgecolor="#222222", markersize=11, label="推荐方案")
    fig.legend(handles=[star_handle], loc="upper center", bbox_to_anchor=(0.5, 0.98), frameon=False)
    cb = fig.colorbar(sc, ax=fig.axes, location="bottom", fraction=0.045, pad=0.08, aspect=40)
    cb.set_label("电池容量 x (kWh)")
    png, svg = save_figure(fig, "final_q1_pareto_3d_tradeoff")
    plt.close(fig)
    explanation = (
        "图2将第一问的成本、场景续航和综合合规裕度放在同一三维坐标系中，展示城市通勤和长途出行两个场景的 Pareto 权衡。"
        "成本越低、续航越高、H 越大越优，但三者难以同时达到最优，因此非支配解形成一片折中前沿。"
        "散点颜色表示电池容量 x(kWh)，底部色带由浅到深对应容量由小到大；星号为本文报告的代表性方案。"
        "代表性方案位于可行 Pareto 前沿上，说明推荐容量不是单纯追求最大续航或最低成本，而是在合规裕度和经济性之间折中得到。"
    )
    return "图2  第一问成本-续航-综合合规裕度三维 Pareto 权衡", png, svg, explanation


def plot_q2_parallel_pareto(data: dict[str, pd.DataFrame]) -> tuple[str, Path, Path, str]:
    objectives = [
        ("cost_score", "经济性"),
        ("range_score", "续航"),
        ("composite_score", "综合裕度"),
        ("range_need_score", "适配度"),
        ("policy_score", "政策合规"),
        ("lightweight_score", "轻量化"),
    ]
    fig, axes = plt.subplots(1, 2, figsize=(12.4, 5.2), sharey=True)
    fig.subplots_adjust(top=0.82, bottom=0.13, wspace=0.12)
    x = np.arange(len(objectives))
    meta = [("city", "q2_pareto_city", "城市通勤", "#3d7ea6"), ("long", "q2_pareto_long", "长途出行", "#c76f4b")]

    for ax, (scenario, key, label, color) in zip(axes, meta):
        front = data[key].copy()
        sampled = evenly_sample(front, 18, "q2_score")
        values = front[[col for col, _ in objectives]].to_numpy(float)
        sampled_values = sampled[[col for col, _ in objectives]].to_numpy(float)
        q10 = np.nanquantile(values, 0.10, axis=0)
        q25 = np.nanquantile(values, 0.25, axis=0)
        q50 = np.nanquantile(values, 0.50, axis=0)
        q75 = np.nanquantile(values, 0.75, axis=0)
        q90 = np.nanquantile(values, 0.90, axis=0)
        ax.fill_between(x, q10, q90, color=color, alpha=0.10)
        ax.fill_between(x, q25, q75, color=color, alpha=0.22)
        ax.plot(x, q50, color=color, linewidth=1.5, linestyle="--", alpha=0.86)
        for row in sampled_values:
            ax.plot(x, row, color=color, alpha=0.09, linewidth=0.65)
        best = data["q2_opt"][data["q2_opt"]["scenario"] == scenario].iloc[0]
        best_values = [best[col] for col, _ in objectives]
        ax.plot(x, best_values, color="#1f1f1f", linewidth=2.5, marker="o", markersize=4.7)
        ax.set_title(label)
        ax.set_xticks(x)
        ax.set_xticklabels([name for _, name in objectives], rotation=0)
        ax.set_ylim(-0.04, 1.05)
        ax.grid(axis="y", linestyle="--", alpha=0.42)
        ax.spines[["top", "right"]].set_visible(False)
    axes[0].set_ylabel("归一化目标得分")
    legend_handles = [
        Line2D([0], [0], color="#7f9fb8", linewidth=8, alpha=0.22, label="25%-75%分布带"),
        Line2D([0], [0], color="#7f9fb8", linewidth=8, alpha=0.10, label="10%-90%分布带"),
        Line2D([0], [0], color="#3d7ea6", linestyle="--", linewidth=1.5, label="Pareto中位数"),
        Line2D([0], [0], color="#1f1f1f", marker="o", linewidth=2.5, label="推荐方案"),
    ]
    fig.legend(handles=legend_handles, loc="upper center", ncol=4, bbox_to_anchor=(0.5, 0.98), frameon=False, fontsize=8.4)
    png, svg = save_figure(fig, "final_q2_six_objective_pareto_parallel")
    plt.close(fig)
    explanation = (
        "图3采用分场景平行坐标展示第二问六个目标的 Pareto 权衡。阴影带表示 Pareto 解在各目标上的 10%--90% 和 25%--75% 分布范围，虚线为中位数，黑色粗线为最终推荐方案。"
        "经济性、续航、综合裕度、续航适配、政策合规和轻量化六个指标均已归一化到 0--1 区间，便于比较。"
        "图中可以看到，推荐方案并不是所有单项得分都最高，而是在续航适配、轻量化和政策合规保持较高水平的同时，兼顾成本和综合裕度。"
        "这比直接最大化续航更能体现第二问的场景适配逻辑。"
    )
    return "图3  第二问六目标 Pareto 平行坐标权衡", png, svg, explanation


def plot_q2_interval_demo(data: dict[str, pd.DataFrame]) -> tuple[str, Path, Path, str]:
    interval_all = data["q2_intervals"][data["q2_intervals"]["lightweight_level"] == "all"].set_index("interval_type")
    rows = [
        ("policy_only", "政策合规", "#7b9bb8"),
        ("city", "城市通勤", "#65a6a5"),
        ("long", "长途出行", "#dd9368"),
        ("joint_city_long", "双场景联合", "#cc6f5d"),
    ]
    fig, ax = plt.subplots(figsize=(9.4, 4.2))
    y = np.arange(len(rows))[::-1]
    constraint_lows = interval_all.loc[["policy_only", "city", "long"], "capacity_min_kwh"]
    final_lower = float(constraint_lows.max())
    final_upper = float(interval_all.loc["joint_city_long", "capacity_max_kwh"])
    for yi, (key, label, color) in zip(y, rows):
        row = interval_all.loc[key]
        low = row["capacity_min_kwh"]
        high = row["capacity_max_kwh"]
        ax.hlines(yi, low, high, color=color, linewidth=10, alpha=0.72)
        ax.scatter([low, high], [yi, yi], color=color, s=35, zorder=4)
        ax.text(23.2, yi, label, ha="right", va="center", fontsize=9)
        lower_label = f"最终下界 {low:.2f}" if key == "joint_city_long" else f"下界 {low:.2f}"
        upper_label = f"最终上界 {high:.2f}" if key == "joint_city_long" else f"上界 {high:.2f}"
        ax.text(low, yi + 0.19, lower_label, ha="center", va="bottom", fontsize=8.0, color="#333333")
        ax.text(high, yi + 0.19, upper_label, ha="center", va="bottom", fontsize=8.0, color="#333333")
        ax.vlines([low, high], yi - 0.12, yi + 0.12, color="#333333", linewidth=0.8, alpha=0.55)

    ax.text(
        (final_lower + final_upper) / 2,
        -0.18,
        f"最终联合区间：{final_lower:.2f}--{final_upper:.2f} kWh；下界=max(各约束下界)",
        ha="center",
        va="top",
        fontsize=8.2,
        color="#7a2d27",
    )
    ax.set_xlim(18, 160)
    ax.set_ylim(-0.5, len(rows) - 0.05)
    ax.set_xlabel("电池容量 x (kWh)")
    ax.set_yticks([])
    ax.grid(axis="x", linestyle="--", alpha=0.36)
    ax.spines[["top", "right", "left"]].set_visible(False)
    png, svg = save_figure(fig, "final_q2_capacity_interval_demo")
    plt.close(fig)
    explanation = (
        "图4展示了中型 SUV 样车容量可行区间在约束逐步叠加后的变化。"
        "仅考虑政策合规时，容量理论范围为 25.71--152.00 kWh；加入城市通勤需求后，下界提高到 39.18 kWh；加入长途出行需求后，下界提高到 92.49 kWh。"
        "双场景联合时，下界取各约束下界的最大值，即 max(25.71,39.18,92.49)=92.49 kWh。"
        "双场景联合区间与长途区间一致，说明同时覆盖两类场景时，长途续航需求是容量下界的主导约束。"
    )
    return "图4  第二问中型 SUV 合规容量区间演示", png, svg, explanation


def plot_q3_sensitivity(data: dict[str, pd.DataFrame]) -> tuple[str, Path, Path, str]:
    sens = data["q3_sensitivity"].copy()
    parameter_order = ["能量密度技术水平", "轻量化减重幅度", "电池单价", "轻量化成本系数", "电耗限值标准系数"]
    scenario_order = ["城市通勤", "长途出行"]
    metric_cols = ["capacity_sensitivity", "cost_sensitivity", "floor_sensitivity", "aggregate_sensitivity"]
    col_labels = ["容量", "成本", "下界", "综合"]

    fig, axes = plt.subplots(1, 2, figsize=(11.6, 4.8), sharey=True, constrained_layout=True)
    vmax = max(0.01, float(np.nanmax(np.abs(sens[metric_cols].to_numpy(float)))))
    image = None
    for ax, scenario_label in zip(axes, scenario_order):
        sub = sens[sens["scenario_label"] == scenario_label].copy()
        sub["order"] = sub["parameter_label"].map({p: i for i, p in enumerate(parameter_order)})
        sub = sub.sort_values("order")
        matrix = sub[metric_cols].to_numpy(float)
        image = ax.imshow(matrix, aspect="auto", cmap="RdBu_r", vmin=-vmax, vmax=vmax)
        ax.set_title(scenario_label)
        ax.set_xticks(np.arange(len(col_labels)))
        ax.set_xticklabels(col_labels)
        ax.set_yticks(np.arange(len(sub)))
        ax.set_yticklabels(sub["parameter_label"])
        for i in range(matrix.shape[0]):
            for j in range(matrix.shape[1]):
                ax.text(j, i, f"{matrix[i, j]:.2f}", ha="center", va="center", fontsize=8.0, color="#222222")
        ax.tick_params(axis="y", labelsize=8.0)
    cb = fig.colorbar(image, ax=axes, fraction=0.028, pad=0.02)
    cb.set_label("敏感性系数")
    png, svg = save_figure(fig, "final_q3_sensitivity_matrix")
    plt.close(fig)
    explanation = (
        "图5给出了第三问的单参数敏感性矩阵。颜色和数字共同表示参数从低值变化到高值时，推荐容量、成本和容量下界的相对响应。"
        "从矩阵可见，电池单价主要影响成本，能量密度和轻量化减重幅度更直接影响容量需求和容量下界。"
        "电耗限值标准系数在当前扰动范围内未引起明显方案切换，说明推荐方案仍主要受续航需求和技术质量参数约束。"
    )
    return "图5  第三问关键参数敏感性矩阵", png, svg, explanation


def plot_q3_robustness(data: dict[str, pd.DataFrame]) -> tuple[str, Path, Path, str]:
    samples = data["q3_robust_samples"].copy()
    samples = samples[samples["feasible"] == True]
    summary = data["q3_robust_summary"].set_index("scenario")
    fig, axes = plt.subplots(1, 3, figsize=(12.2, 4.2), gridspec_kw={"width_ratios": [1.0, 1.0, 0.95]}, constrained_layout=True)

    scenario_order = ["city", "long"]
    labels = ["城市通勤", "长途出行"]
    panel_colors = ["#65a6a5", "#dd9368"]
    for ax, scenario, label, color in zip(axes[:2], scenario_order, labels, panel_colors):
        values = samples[samples["scenario"] == scenario]["capacity_kwh"].to_numpy(float)
        row = summary.loc[scenario]
        ax.hist(values, bins=18, color=color, alpha=0.62, edgecolor="white", linewidth=0.6)
        ax.axvline(row["capacity_mean_kwh"], color="#222222", linewidth=1.2, label="均值")
        ax.axvspan(row["capacity_q05_kwh"], row["capacity_q95_kwh"], color=color, alpha=0.18, label="5%-95%")
        ax.set_title(label)
        ax.set_xlabel("推荐容量 (kWh)")
        ax.set_ylabel("样本数")
        ax.grid(axis="y", linestyle="--", alpha=0.4)
        ax.spines[["top", "right"]].set_visible(False)
        ax.text(
            0.03,
            0.92,
            f"{row['capacity_q05_kwh']:.1f}--{row['capacity_q95_kwh']:.1f} kWh",
            transform=ax.transAxes,
            fontsize=8.0,
            va="top",
        )
        ax.legend(loc="upper right", fontsize=7.5)

    package_counts = samples.groupby(["scenario_label", "package"]).size().reset_index(name="n")
    pivot = package_counts.pivot(index="scenario_label", columns="package", values="n").fillna(0.0)
    pivot = pivot.div(pivot.sum(axis=1), axis=0)
    bottom = np.zeros(len(pivot))
    colors = ["#7b9bb8", "#65a6a5", "#dd9368", "#cc6f5d", "#8a8a8a"]
    for i, col in enumerate(pivot.columns):
        vals = pivot[col].to_numpy()
        axes[2].bar(pivot.index, vals, bottom=bottom, color=colors[i % len(colors)], label=col, alpha=0.82)
        bottom += vals
    axes[2].set_ylim(0, 1.02)
    axes[2].set_ylabel("技术组合频率")
    axes[2].set_title("技术组合稳定性")
    axes[2].grid(axis="y", linestyle="--", alpha=0.45)
    axes[2].legend(loc="upper center", bbox_to_anchor=(0.5, 1.15), ncol=1)
    axes[2].spines[["top", "right"]].set_visible(False)
    png, svg = save_figure(fig, "final_q3_robustness_distribution")
    plt.close(fig)
    explanation = (
        "图6展示 Monte Carlo 参数联合扰动下推荐容量和技术组合的鲁棒性。前两个子图分别给出城市通勤和长途出行的容量分布，并用阴影标注 5%--95% 区间；右图给出不同技术组合在扰动样本中的出现频率。"
        "城市通勤容量主要集中在约 42.71--44.77 kWh，长途出行容量主要集中在约 95.62--99.74 kWh，可行率均为 100%。"
        "技术组合频率集中在 CTC+全铝方案，说明在本文设置的扰动范围内，代表性方案没有出现频繁切换。"
    )
    return "图6  第三问参数联合扰动下的鲁棒性分析", png, svg, explanation


def plot_q3_technology_gain(data: dict[str, pd.DataFrame]) -> tuple[str, Path, Path, str]:
    gain = data["q3_gain"].copy()
    fig, ax = plt.subplots(figsize=(8.0, 4.2))
    scenarios = [("city", "城市通勤", "#65a6a5"), ("long", "长途出行", "#dd9368")]
    for scenario, label, color in scenarios:
        sub = gain[gain["scenario"] == scenario].sort_values("nominal_lightweight_kg")
        ax.plot(sub["nominal_lightweight_kg"], sub["capacity_min_kwh"], marker="o", linewidth=2.0, color=color, label=label)
        for _, row in sub.iterrows():
            ax.text(row["nominal_lightweight_kg"], row["capacity_min_kwh"], f" {row['capacity_min_kwh']:.1f}", fontsize=7.6, va="center")
    ax.set_xlabel("等效轻量化减重 (kg)")
    ax.set_ylabel("容量下界 (kWh)")
    ax.grid(True, linestyle="--", alpha=0.45)
    ax.legend()
    ax.spines[["top", "right"]].set_visible(False)
    png, svg = save_figure(fig, "final_q3_technology_capacity_gain")
    plt.close(fig)
    explanation = (
        "图7补充展示不同等效轻量化技术组合对容量下界的影响。横轴为等效减重幅度，纵轴为满足对应场景需求所需的最低容量。"
        "随着减重幅度增加，两类场景的容量下界均有所下降，其中长途出行场景下降更明显。"
        "这说明轻量化技术的主要作用不是直接增加电池能量，而是通过降低整备质量和电耗来减少达到同一续航需求所需的最低容量。"
    )
    return "图7  不同轻量化技术组合下的容量下界变化", png, svg, explanation


def set_run_font(run, size: float = 10.5, bold: bool | None = None, name: str = "宋体") -> None:
    if bold is not None:
        run.bold = bold
    run.font.name = name
    run.font.size = Pt(size)
    r_pr = run._element.get_or_add_rPr()
    r_fonts = r_pr.rFonts
    if r_fonts is None:
        r_fonts = OxmlElement("w:rFonts")
        r_pr.append(r_fonts)
    r_fonts.set(qn("w:eastAsia"), name)


def add_doc_paragraph(doc: Document, text: str, bold: bool = False, size: float = 10.5) -> None:
    paragraph = doc.add_paragraph()
    paragraph.paragraph_format.first_line_indent = Pt(21)
    paragraph.paragraph_format.line_spacing = 1.2
    run = paragraph.add_run(text)
    set_run_font(run, size=size, bold=bold)


def export_word(figures: list[tuple[str, Path, Path, str]]) -> None:
    doc = Document()
    style = doc.styles["Normal"]
    style.font.name = "宋体"
    style._element.get_or_add_rPr().get_or_add_rFonts().set(qn("w:eastAsia"), "宋体")
    style.font.size = Pt(10.5)

    title = doc.add_paragraph()
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = title.add_run("论文最终可视化图件与解释文字")
    set_run_font(run, size=16, bold=True)

    add_doc_paragraph(
        doc,
        "本文件汇总第一问、第二问和第三问建议放入论文的最终图件。每幅图均由项目结果表或模型公式生成，可复现代码为 05_code/generate_final_visualizations.py。",
    )

    for title_text, png, _svg, explanation in figures:
        heading = doc.add_paragraph()
        heading.paragraph_format.space_before = Pt(8)
        heading_run = heading.add_run(title_text)
        set_run_font(heading_run, size=12, bold=True)
        doc.add_picture(str(png), width=Cm(14.8))
        caption = doc.add_paragraph()
        caption.alignment = WD_ALIGN_PARAGRAPH.CENTER
        cap_run = caption.add_run(title_text)
        set_run_font(cap_run, size=9)
        add_doc_paragraph(doc, explanation)

    doc.save(OUTPUT_DOCX)


def export_contact_sheet(figures: list[tuple[str, Path, Path, str]]) -> None:
    rows, cols = 4, 2
    fig, axes = plt.subplots(rows, cols, figsize=(9.0, 12.0))
    axes_flat = axes.ravel()
    for ax, (title_text, png, _svg, _explanation) in zip(axes_flat, figures):
        image = plt.imread(png)
        ax.imshow(image)
        ax.set_title(png.stem, fontsize=7.2, pad=4)
        ax.axis("off")
    for ax in axes_flat[len(figures) :]:
        ax.axis("off")
    fig.tight_layout(pad=1.0)
    fig.savefig(OUTPUT_CONTACT_SHEET, dpi=150, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def main() -> None:
    ensure_dirs()
    set_style()
    data = load_data()
    figures = [
        plot_q1_coupling_3d(),
        plot_q1_pareto_3d(data),
        plot_q2_parallel_pareto(data),
        plot_q2_interval_demo(data),
        plot_q3_sensitivity(data),
        plot_q3_robustness(data),
        plot_q3_technology_gain(data),
    ]
    export_word(figures)
    export_contact_sheet(figures)

    lines = [
        "# 最终可视化导出报告",
        "",
        f"- Word 说明文件：`{OUTPUT_DOCX.relative_to(PROJECT_ROOT)}`",
        f"- 总览预览图：`{OUTPUT_CONTACT_SHEET.relative_to(PROJECT_ROOT)}`",
        "- 生成图件：",
    ]
    for title, png, svg, _ in figures:
        lines.append(f"  - {title}: `{png.relative_to(PROJECT_ROOT)}`, `{svg.relative_to(PROJECT_ROOT)}`")
    OUTPUT_REPORT.write_text("\n".join(lines), encoding="utf-8")

    print(f"Saved {OUTPUT_DOCX}")
    print(f"Saved {OUTPUT_CONTACT_SHEET}")
    print(f"Saved {OUTPUT_REPORT}")
    for title, png, svg, _ in figures:
        print(f"{title}: {png.name}, {svg.name}")


if __name__ == "__main__":
    main()
