"""Generate publication-style figures for the short modeling paper."""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


PROJECT_ROOT = Path(__file__).resolve().parents[1]
REPO_ROOT = PROJECT_ROOT.parents[1]
TABLE_DIR = PROJECT_ROOT / "03_outputs" / "tables"
FIGURE_DIR = REPO_ROOT / "06_outputs" / "figures" / "test_problem_01"


def setup_style() -> None:
    sns.set_theme(style="whitegrid", context="paper")
    plt.rcParams.update(
        {
            "font.sans-serif": ["Microsoft YaHei", "SimHei", "Arial Unicode MS", "DejaVu Sans"],
            "axes.unicode_minus": False,
            "figure.dpi": 150,
            "savefig.dpi": 300,
            "axes.titlesize": 14,
            "axes.labelsize": 11,
            "xtick.labelsize": 10,
            "ytick.labelsize": 10,
            "legend.fontsize": 10,
        }
    )


def save_figure(fig: plt.Figure, name: str) -> None:
    FIGURE_DIR.mkdir(parents=True, exist_ok=True)
    png_path = FIGURE_DIR / f"{name}.png"
    svg_path = FIGURE_DIR / f"{name}.svg"
    fig.savefig(png_path, bbox_inches="tight")
    fig.savefig(svg_path, bbox_inches="tight")
    plt.close(fig)
    print(png_path)
    print(svg_path)


def plot_capacity_interval(summary: pd.DataFrame) -> None:
    label_map = {"city_commute": "城市通勤", "long_distance": "长途出行"}
    colors = {"city_commute": "#4E79A7", "long_distance": "#F28E2B"}

    fig, ax = plt.subplots(figsize=(8.6, 3.8))
    y_positions = range(len(summary))
    for y, (_, row) in zip(y_positions, summary.iterrows()):
        scenario = row["scenario"]
        min_cap = row["min_feasible_capacity_kwh"]
        max_cap = row["max_feasible_capacity_kwh"]
        rec = row["recommended_capacity_kwh"]
        ax.barh(
            y,
            max_cap - min_cap,
            left=min_cap,
            height=0.34,
            color=colors[scenario],
            alpha=0.78,
            label=label_map[scenario],
        )
        ax.scatter(rec, y, s=90, color="#263238", zorder=4)
        ax.text(rec, y + 0.28, f"推荐 {rec:.0f} kWh", ha="center", va="bottom", fontsize=10)
        ax.text(min_cap, y - 0.28, f"{min_cap:.0f}", ha="center", va="top", fontsize=9)
        ax.text(max_cap, y - 0.28, f"{max_cap:.0f}", ha="center", va="top", fontsize=9)

    ax.set_yticks(list(y_positions), [label_map[s] for s in summary["scenario"]])
    ax.set_xlim(35, 125)
    ax.set_xlabel("电池容量 / kWh")
    ax.set_title("两类场景下合规容量区间与推荐容量", weight="bold", pad=12)
    ax.grid(axis="x", color="#D7DEE2", linewidth=0.8)
    ax.grid(axis="y", visible=False)
    sns.despine(ax=ax, left=True, bottom=False)
    save_figure(fig, "capacity_interval")


def plot_sensitivity(sensitivity: pd.DataFrame) -> None:
    df = sensitivity[sensitivity["scenario"] == "long_distance"].copy()
    df = df[
        df["parameter"].isin(
            [
                "baseline",
                "battery_mass_per_kwh",
                "lightweight_reduction_kg",
                "consumption_increase_per_100kg",
                "limit_multiplier",
            ]
        )
    ].copy()
    df["case"] = df["parameter"] + "\n" + df["level"]
    order = df["case"].tolist()

    fig, ax = plt.subplots(figsize=(9.4, 4.8))
    sns.barplot(
        data=df,
        x="recommended_capacity_kwh",
        y="case",
        order=order,
        hue="parameter",
        dodge=False,
        palette="muted",
        ax=ax,
    )
    baseline = float(df.loc[df["parameter"] == "baseline", "recommended_capacity_kwh"].iloc[0])
    ax.axvline(baseline, color="#263238", linestyle="--", linewidth=1.2, label=f"基准 {baseline:.0f} kWh")
    for patch in ax.patches:
        width = patch.get_width()
        if width > 0:
            ax.text(width + 0.7, patch.get_y() + patch.get_height() / 2, f"{width:.0f}", va="center", fontsize=9)
    ax.set_xlim(75, 122)
    ax.set_xlabel("长途场景推荐容量 / kWh")
    ax.set_ylabel("")
    ax.set_title("关键参数扰动对长途推荐容量的影响", weight="bold", pad=12)
    ax.legend(loc="lower right", frameon=True, title="")
    ax.grid(axis="x", color="#D7DEE2", linewidth=0.8)
    ax.grid(axis="y", visible=False)
    sns.despine(ax=ax, left=True, bottom=False)
    save_figure(fig, "sensitivity_long_distance")


def plot_batch_capacity(batch: pd.DataFrame) -> None:
    df = batch[batch["scenario"] == "long_distance"].copy()
    df = df.sort_values("recommended_capacity_kwh", ascending=True)
    palette = {
        "compact": "#76B7B2",
        "sedan": "#59A14F",
        "mid_suv": "#4E79A7",
        "large_suv": "#F28E2B",
        "performance": "#E15759",
    }

    fig, ax = plt.subplots(figsize=(9.4, 5.2))
    sns.barplot(
        data=df,
        x="recommended_capacity_kwh",
        y="vehicle_id",
        hue="segment",
        dodge=False,
        palette=palette,
        ax=ax,
    )
    for patch in ax.patches:
        width = patch.get_width()
        if width > 0:
            ax.text(width + 0.7, patch.get_y() + patch.get_height() / 2, f"{width:.0f}", va="center", fontsize=9)
    ax.set_xlim(70, 122)
    ax.set_xlabel("长途场景推荐容量 / kWh")
    ax.set_ylabel("模拟车型")
    ax.set_title("模拟车型长途场景推荐容量对比", weight="bold", pad=12)
    ax.legend(loc="lower right", frameon=True, title="车型类别")
    ax.grid(axis="x", color="#D7DEE2", linewidth=0.8)
    ax.grid(axis="y", visible=False)
    sns.despine(ax=ax, left=False, bottom=False)
    save_figure(fig, "simulated_vehicle_long_distance")


def plot_feasible_heatmap(batch: pd.DataFrame) -> None:
    df = batch.copy()
    label_map = {"city_commute": "城市通勤", "long_distance": "长途出行"}
    pivot = df.pivot(index="vehicle_id", columns="scenario", values="min_feasible_capacity_kwh")
    pivot = pivot[["city_commute", "long_distance"]]
    pivot.columns = [label_map[c] for c in pivot.columns]

    fig, ax = plt.subplots(figsize=(5.4, 5.6))
    sns.heatmap(
        pivot,
        annot=True,
        fmt=".0f",
        cmap="YlGnBu",
        linewidths=0.8,
        linecolor="white",
        cbar_kws={"label": "最低合规容量 / kWh"},
        ax=ax,
    )
    ax.set_xlabel("")
    ax.set_ylabel("模拟车型")
    ax.set_title("不同车型最低合规容量热力图", weight="bold", pad=12)
    save_figure(fig, "min_feasible_capacity_heatmap")


def main() -> None:
    setup_style()
    summary = pd.read_csv(TABLE_DIR / "feasibility_summary.csv")
    sensitivity = pd.read_csv(TABLE_DIR / "parameter_sensitivity_smoke_test.csv")
    batch = pd.read_csv(TABLE_DIR / "simulated_vehicle_batch_test.csv")

    plot_capacity_interval(summary)
    plot_sensitivity(sensitivity)
    plot_batch_capacity(batch)
    plot_feasible_heatmap(batch)


if __name__ == "__main__":
    main()
