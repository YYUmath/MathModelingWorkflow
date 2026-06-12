from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch


ROOT = Path(__file__).resolve().parents[1]
TABLE_DIR = ROOT / "06_outputs" / "tables" / "cumcm_2024_c_lp_template_audit"
FIGURE_DIR = ROOT / "06_outputs" / "figures" / "cumcm2024c_q1_formal_paper"
FIGURE_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams["font.sans-serif"] = ["Microsoft YaHei", "SimHei", "Arial Unicode MS"]
plt.rcParams["axes.unicode_minus"] = False


def add_box(ax, x, y, width, height, text, facecolor, edgecolor="#3b4754"):
    box = FancyBboxPatch(
        (x, y),
        width,
        height,
        boxstyle="round,pad=0.015,rounding_size=0.015",
        linewidth=1.2,
        edgecolor=edgecolor,
        facecolor=facecolor,
    )
    ax.add_patch(box)
    ax.text(
        x + width / 2,
        y + height / 2,
        text,
        ha="center",
        va="center",
        fontsize=10,
        linespacing=1.35,
    )


def add_arrow(ax, start, end):
    ax.add_patch(
        FancyArrowPatch(
            start,
            end,
            arrowstyle="-|>",
            mutation_scale=13,
            linewidth=1.2,
            color="#56616d",
            connectionstyle="arc3,rad=0",
        )
    )


def draw_model_logic():
    fig, ax = plt.subplots(figsize=(11.2, 5.7))
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")

    add_box(ax, 0.03, 0.66, 0.18, 0.20, "官方附件数据\n地块、作物、产量\n成本、价格、销量", "#e9f1f7")
    add_box(ax, 0.29, 0.66, 0.18, 0.20, "决策变量\n种植面积 $x_{ikst}$\n作物选择 $z_{ikst}$", "#eef4e8")
    add_box(ax, 0.55, 0.66, 0.18, 0.20, "产销关系\n总产量 $q_{kst}$\n正常销量与超产量", "#fff4dc")
    add_box(ax, 0.79, 0.66, 0.18, 0.20, "利润目标\n正常销售收入\n超产收入－种植成本", "#fce9e7")

    add_box(ax, 0.20, 0.25, 0.23, 0.22, "农业可行性约束\n面积容量、作物适宜性\n禁止重茬、豆类轮作", "#edf0f6")
    add_box(ax, 0.55, 0.25, 0.23, 0.22, "两种情形求解\n滞销：$\\rho=0$\n折价销售：$\\rho=0.5$", "#f3ebf7")
    add_box(ax, 0.82, 0.25, 0.15, 0.22, "结果审查\n业务复算\n官方模板映射", "#e9f3ef")

    add_arrow(ax, (0.21, 0.76), (0.29, 0.76))
    add_arrow(ax, (0.47, 0.76), (0.55, 0.76))
    add_arrow(ax, (0.73, 0.76), (0.79, 0.76))
    add_arrow(ax, (0.38, 0.66), (0.33, 0.47))
    add_arrow(ax, (0.67, 0.66), (0.67, 0.47))
    add_arrow(ax, (0.43, 0.36), (0.55, 0.36))
    add_arrow(ax, (0.78, 0.36), (0.82, 0.36))

    ax.text(
        0.5,
        0.94,
        "问题一建模与结果审查逻辑",
        ha="center",
        va="center",
        fontsize=15,
        fontweight="bold",
    )
    ax.text(
        0.5,
        0.08,
        "约束决定方案是否可行，超产处理系数决定收益口径，最终方案须通过业务复算与模板检查。",
        ha="center",
        va="center",
        fontsize=9.5,
        color="#3f4b57",
    )

    fig.tight_layout()
    fig.savefig(FIGURE_DIR / "q1_model_logic.png", dpi=240, bbox_inches="tight")
    plt.close(fig)


def draw_financial_comparison():
    summary = pd.read_csv(TABLE_DIR / "q1_profit_summary.csv")
    labels = {"waste": "超产滞销", "discount": "50%折价销售"}
    summary["情形"] = summary["case"].map(labels)

    metrics = [
        ("total_revenue_yuan", "总收入", "#4c78a8"),
        ("total_cost_yuan", "种植成本", "#e6a04b"),
        ("objective_profit_yuan", "利润", "#59a14f"),
    ]

    fig, ax = plt.subplots(figsize=(9.8, 5.8))
    x = range(len(summary))
    width = 0.23

    for offset, (column, label, color) in zip((-width, 0, width), metrics):
        values = summary[column] / 1_000_000
        bars = ax.bar(
            [value + offset for value in x],
            values,
            width=width,
            label=label,
            color=color,
            edgecolor="white",
            linewidth=0.7,
        )
        ax.bar_label(bars, fmt="%.2f", padding=3, fontsize=9)

    ax.set_xticks(list(x), summary["情形"])
    ax.set_ylabel("金额 / 百万元")
    ax.set_title("不同超产处理情形下的收入、成本与利润对比", fontsize=14, fontweight="bold")
    ax.grid(axis="y", linestyle="--", linewidth=0.7, alpha=0.4)
    ax.legend(frameon=False, ncol=3, loc="upper left")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.set_ylim(0, max(summary["total_revenue_yuan"] / 1_000_000) * 1.22)

    fig.tight_layout()
    fig.savefig(FIGURE_DIR / "q1_financial_comparison.png", dpi=240, bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    draw_model_logic()
    draw_financial_comparison()
    print(f"Generated figures in {FIGURE_DIR}")
