from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from feasibility_models import normalize_objectives, simplex_weights


PROJECT = Path(__file__).resolve().parents[1]
TABLE_DIR = PROJECT / "07_tables"
FIGURE_DIR = PROJECT / "06_figures"

FEATURES = ["pin_width_ratio", "manifold_depth_ratio", "pin_rows"]
TARGETS = ["thermal_resistance", "pressure_drop", "temperature_nonuniformity"]
CONSERVATIVE_TARGETS = [
    "conservative_thermal_resistance",
    "conservative_pressure_drop",
    "conservative_temperature_nonuniformity",
]
TARGET_LABELS = {
    "thermal_resistance": "热阻",
    "pressure_drop": "压降",
    "temperature_nonuniformity": "温度非均匀性",
}
DESIGN_LABELS = {
    "q3_balanced": "Q3 综合最优",
    "q3_observed_backup": "Q3 已观测层备选",
    "q4_minimax_regret": "Q4 偏好鲁棒",
}
SCENARIOS = [
    {
        "scenario": "balanced",
        "scenario_label": "综合均衡",
        "short_label": "均衡",
        "meaning": "常规综合设计，三项性能同等关注",
        "weights": (1 / 3, 1 / 3, 1 / 3),
    },
    {
        "scenario": "thermal_priority",
        "scenario_label": "散热能力优先",
        "short_label": "热阻优先",
        "meaning": "高热流密度或算力释放受限，优先降低热阻",
        "weights": (0.60, 0.20, 0.20),
    },
    {
        "scenario": "pressure_priority",
        "scenario_label": "泵功约束优先",
        "short_label": "压降优先",
        "meaning": "泵功、能耗或系统压头受限，优先降低压降",
        "weights": (0.20, 0.60, 0.20),
    },
    {
        "scenario": "uniformity_priority",
        "scenario_label": "均温可靠性优先",
        "short_label": "均温优先",
        "meaning": "热点可靠性和温度梯度受限，优先降低温度非均匀性",
        "weights": (0.20, 0.20, 0.60),
    },
    {
        "scenario": "thermal_uniformity_priority",
        "scenario_label": "散热-均温并重",
        "short_label": "热阻均温",
        "meaning": "芯片热点约束较强，同时要求整体热阻较低",
        "weights": (0.45, 0.10, 0.45),
    },
    {
        "scenario": "pressure_uniformity_priority",
        "scenario_label": "低泵功-均温并重",
        "short_label": "压降均温",
        "meaning": "系统泵功受限，同时需要控制局部温度不均",
        "weights": (0.10, 0.45, 0.45),
    },
]
SCENARIO_COLORS = {
    "balanced": "#4F81BD",
    "thermal_priority": "#C0504D",
    "pressure_priority": "#6FA86F",
    "uniformity_priority": "#8064A2",
    "thermal_uniformity_priority": "#D98245",
    "pressure_uniformity_priority": "#4BACC6",
}
PIN_ROW_COLORS = {
    2: "#8FB7D6",
    3: "#4F81BD",
    4: "#6FA86F",
    5: "#E0B15D",
    6: "#D98245",
    10: "#8B6FB1",
}


def configure():
    plt.rcParams["font.sans-serif"] = ["Microsoft YaHei", "SimHei", "Arial Unicode MS"]
    plt.rcParams["axes.unicode_minus"] = False
    plt.rcParams["axes.edgecolor"] = "#333333"
    plt.rcParams["axes.linewidth"] = 0.8
    plt.rcParams["axes.titleweight"] = "semibold"
    plt.rcParams["axes.titlesize"] = 11
    plt.rcParams["axes.labelsize"] = 10
    plt.rcParams["xtick.labelsize"] = 9
    plt.rcParams["ytick.labelsize"] = 9
    plt.rcParams["legend.fontsize"] = 8.5
    plt.rcParams["grid.color"] = "#D9DEE5"
    plt.rcParams["grid.linewidth"] = 0.55
    plt.rcParams["figure.facecolor"] = "white"
    plt.rcParams["axes.facecolor"] = "white"


def clean_axis(axis, grid_axis="y"):
    axis.spines["top"].set_visible(False)
    axis.spines["right"].set_visible(False)
    axis.grid(axis=grid_axis, alpha=0.7)


def load_front():
    front = pd.read_csv(TABLE_DIR / "q3_risk_adjusted_pareto.csv")
    required = set(FEATURES + TARGETS + CONSERVATIVE_TARGETS + ["risk_score", "balanced", "observed_layer_backup"])
    missing = required.difference(front.columns)
    if missing:
        raise ValueError(f"Missing required Q3 columns: {sorted(missing)}")
    return front


def evaluate_weight_space(front, resolution):
    weights = simplex_weights(resolution)
    normalized = normalize_objectives(front[CONSERVATIVE_TARGETS].to_numpy(float))
    losses = normalized @ weights.T
    best_loss = losses.min(axis=0)
    winners = losses.argmin(axis=0)
    regret_matrix = losses - best_loss
    max_regret = regret_matrix.max(axis=1)
    mean_regret = regret_matrix.mean(axis=1)
    p95_regret = np.quantile(regret_matrix, 0.95, axis=1)

    enriched = front.copy()
    enriched[["z_R", "z_P", "z_U"]] = normalized
    enriched["max_regret"] = max_regret
    enriched["mean_regret"] = mean_regret
    enriched["p95_regret"] = p95_regret

    regions = pd.DataFrame(weights, columns=["w_R", "w_P", "w_U"])
    regions["winner_index"] = winners
    winner_rows = front.iloc[winners].reset_index(drop=True)
    regions["winner_pin_rows"] = winner_rows["pin_rows"].to_numpy(int)
    regions["winner_a"] = winner_rows["pin_width_ratio"].to_numpy(float)
    regions["winner_b"] = winner_rows["manifold_depth_ratio"].to_numpy(float)
    regions["winner_odd_layer"] = winner_rows["odd_layer"].to_numpy(int)

    summary = (
        regions.groupby(["winner_pin_rows", "winner_odd_layer"])
        .size()
        .rename("weight_count")
        .reset_index()
        .sort_values(["winner_pin_rows", "winner_odd_layer"])
    )
    summary["weight_share"] = summary["weight_count"] / len(regions)
    return enriched, regions, summary


def scenario_representatives(enriched):
    records = []
    normalized = enriched[["z_R", "z_P", "z_U"]].to_numpy(float)
    for rank, item in enumerate(SCENARIOS, start=1):
        weights = np.array(item["weights"], dtype=float)
        losses = normalized @ weights
        index = int(np.argmin(losses))
        row = enriched.iloc[index]
        records.append(
            {
                "scenario_order": rank,
                "scenario": item["scenario"],
                "scenario_label": item["scenario_label"],
                "short_label": item["short_label"],
                "meaning": item["meaning"],
                "w_R": float(weights[0]),
                "w_P": float(weights[1]),
                "w_U": float(weights[2]),
                "source_index": index,
                "pin_width_ratio": float(row["pin_width_ratio"]),
                "manifold_depth_ratio": float(row["manifold_depth_ratio"]),
                "pin_rows": int(row["pin_rows"]),
                "thermal_resistance": float(row["thermal_resistance"]),
                "pressure_drop": float(row["pressure_drop"]),
                "temperature_nonuniformity": float(row["temperature_nonuniformity"]),
                "conservative_thermal_resistance": float(row["conservative_thermal_resistance"]),
                "conservative_pressure_drop": float(row["conservative_pressure_drop"]),
                "conservative_temperature_nonuniformity": float(
                    row["conservative_temperature_nonuniformity"]
                ),
                "z_R": float(row["z_R"]),
                "z_P": float(row["z_P"]),
                "z_U": float(row["z_U"]),
                "weighted_loss": float(losses[index]),
                "risk_score": float(row["risk_score"]),
                "ideal_distance": float(row["ideal_distance"]),
                "max_regret": float(row["max_regret"]),
            }
        )
    return pd.DataFrame(records)


def assign_application_region(row):
    weights = {"热阻主导": row["w_R"], "压降主导": row["w_P"], "均温主导": row["w_U"]}
    label, value = max(weights.items(), key=lambda pair: pair[1])
    if value >= 0.5:
        return label
    return "无单项主导"


def scenario_region_summary(regions):
    frame = regions.copy()
    frame["application_region"] = frame.apply(assign_application_region, axis=1)
    rows = []
    total_by_region = frame.groupby("application_region").size().to_dict()
    for (region, pin_rows), group in frame.groupby(["application_region", "winner_pin_rows"]):
        count = int(len(group))
        total = int(total_by_region[region])
        rows.append(
            {
                "application_region": region,
                "winner_pin_rows": int(pin_rows),
                "weight_count": count,
                "region_total_count": total,
                "within_region_share": count / total,
                "overall_share": count / len(frame),
            }
        )
    order = {"热阻主导": 0, "压降主导": 1, "均温主导": 2, "无单项主导": 3}
    result = pd.DataFrame(rows)
    result["region_order"] = result["application_region"].map(order)
    return result.sort_values(["region_order", "winner_pin_rows"]).drop(columns=["region_order"])


def application_parameter_summary(regions):
    frame = regions.copy()
    frame["application_region"] = frame.apply(assign_application_region, axis=1)
    order = {"热阻主导": 0, "压降主导": 1, "均温主导": 2, "无单项主导": 3}
    rows = []
    for region, group in frame.groupby("application_region"):
        row = {
            "application_region": region,
            "weight_count": int(len(group)),
            "mean_a": float(group["winner_a"].mean()),
            "median_a": float(group["winner_a"].median()),
            "min_a": float(group["winner_a"].min()),
            "max_a": float(group["winner_a"].max()),
            "mean_b": float(group["winner_b"].mean()),
            "median_b": float(group["winner_b"].median()),
            "min_b": float(group["winner_b"].min()),
            "max_b": float(group["winner_b"].max()),
            "mean_n": float(group["winner_pin_rows"].mean()),
            "median_n": float(group["winner_pin_rows"].median()),
            "min_n": int(group["winner_pin_rows"].min()),
            "max_n": int(group["winner_pin_rows"].max()),
        }
        rows.append(row)
    result = pd.DataFrame(rows)
    result["region_order"] = result["application_region"].map(order)
    return result.sort_values("region_order").drop(columns=["region_order"])


def convergence(front):
    rows = []
    for resolution in (11, 21, 41, 61, 81, 101):
        enriched, _, _ = evaluate_weight_space(front, resolution)
        index = int(enriched["max_regret"].idxmin())
        row = enriched.loc[index]
        rows.append(
            {
                "resolution": resolution,
                "weight_count": int(len(simplex_weights(resolution))),
                "pin_width_ratio": float(row["pin_width_ratio"]),
                "manifold_depth_ratio": float(row["manifold_depth_ratio"]),
                "pin_rows": int(row["pin_rows"]),
                "thermal_resistance": float(row["thermal_resistance"]),
                "pressure_drop": float(row["pressure_drop"]),
                "temperature_nonuniformity": float(row["temperature_nonuniformity"]),
                "risk_score": float(row["risk_score"]),
                "max_regret": float(row["max_regret"]),
            }
        )
    return pd.DataFrame(rows)


def selected_designs(enriched):
    records = []
    robust_index = int(enriched["max_regret"].idxmin())
    selectors = [
        ("q3_balanced", enriched.index[enriched["balanced"] == 1][0]),
        ("q3_observed_backup", enriched.index[enriched["observed_layer_backup"] == 1][0]),
        ("q4_minimax_regret", robust_index),
    ]
    for design, index in selectors:
        row = enriched.loc[int(index)]
        records.append(
            {
                "design": design,
                "design_label": DESIGN_LABELS[design],
                "source_index": int(index),
                "pin_width_ratio": float(row["pin_width_ratio"]),
                "manifold_depth_ratio": float(row["manifold_depth_ratio"]),
                "pin_rows": int(row["pin_rows"]),
                "thermal_resistance": float(row["thermal_resistance"]),
                "pressure_drop": float(row["pressure_drop"]),
                "temperature_nonuniformity": float(row["temperature_nonuniformity"]),
                "conservative_thermal_resistance": float(row["conservative_thermal_resistance"]),
                "conservative_pressure_drop": float(row["conservative_pressure_drop"]),
                "conservative_temperature_nonuniformity": float(row["conservative_temperature_nonuniformity"]),
                "z_R": float(row["z_R"]),
                "z_P": float(row["z_P"]),
                "z_U": float(row["z_U"]),
                "risk_score": float(row["risk_score"]),
                "ideal_distance": float(row["ideal_distance"]),
                "max_regret": float(row["max_regret"]),
                "mean_regret": float(row["mean_regret"]),
                "p95_regret": float(row["p95_regret"]),
            }
        )
    return pd.DataFrame(records)


def comparison_rows(selected):
    robust = selected.loc[selected["design"] == "q4_minimax_regret"].iloc[0]
    rows = []
    for _, row in selected.iterrows():
        if row["design"] == "q4_minimax_regret":
            continue
        record = {
            "baseline_design": row["design"],
            "baseline_label": row["design_label"],
            "comparison_design": "q4_minimax_regret",
            "comparison_label": robust["design_label"],
        }
        for column in [
            "thermal_resistance",
            "pressure_drop",
            "temperature_nonuniformity",
            "risk_score",
            "ideal_distance",
            "max_regret",
        ]:
            record[f"{column}_relative_change_percent"] = float((robust[column] - row[column]) / row[column] * 100)
        rows.append(record)
    return pd.DataFrame(rows)


def ternary_coordinates(frame):
    x = frame["w_P"] + 0.5 * frame["w_U"]
    y = np.sqrt(3) / 2 * frame["w_U"]
    return x, y


def draw_ternary_frame(axis):
    axis.plot([0, 1, 0.5, 0], [0, 0, np.sqrt(3) / 2, 0], color="#222222", linewidth=0.9)
    axis.text(-0.03, -0.035, "$w_R=1$", ha="right", va="top", fontsize=8.8)
    axis.text(1.03, -0.035, "$w_P=1$", ha="left", va="top", fontsize=8.8)
    axis.text(0.5, np.sqrt(3) / 2 + 0.018, "$w_U=1$", ha="center", va="bottom", fontsize=8.8)
    axis.set_axis_off()


def save_weight_region_figure(regions):
    fig, axes = plt.subplots(1, 3, figsize=(12.0, 4.4), constrained_layout=True)
    x = regions["w_P"] + 0.5 * regions["w_U"]
    y = np.sqrt(3) / 2 * regions["w_U"]
    items = [
        ("winner_a", "最优针肋宽度比 $a$", "YlGnBu", ".4f"),
        ("winner_b", "最优歧管深高比 $b$", "YlOrRd", ".3f"),
        ("winner_pin_rows", "最优针肋排数 $n$", "viridis", ".0f"),
    ]
    for axis, (column, title, cmap, fmt) in zip(axes, items):
        scatter = axis.scatter(
            x,
            y,
            c=regions[column],
            cmap=cmap,
            s=16,
            alpha=0.88,
            linewidths=0,
        )
        draw_ternary_frame(axis)
        axis.set_title(title, pad=18)
        cbar = fig.colorbar(scatter, ax=axis, shrink=0.78, pad=0.01)
        cbar.ax.tick_params(labelsize=8)
    fig.suptitle("全权重空间下最优结构参数分布", fontsize=13, fontweight="semibold", y=1.03)
    fig.savefig(FIGURE_DIR / "q4_weight_space_regions_cn.png", dpi=300, bbox_inches="tight")
    plt.close(fig)


def save_regret_figure(enriched, selected):
    fig, axes = plt.subplots(1, 2, figsize=(11.8, 4.2))
    plot_selected = selected.copy()
    x_positions = np.arange(len(plot_selected))
    axes[0].bar(
        x_positions - 0.2,
        plot_selected["max_regret"],
        width=0.38,
        color="#C0504D",
        label="最大后悔",
    )
    axes[0].bar(
        x_positions + 0.2,
        plot_selected["mean_regret"],
        width=0.38,
        color="#4F81BD",
        label="平均后悔",
    )
    axes[0].set_xticks(x_positions, plot_selected["design_label"], rotation=12, ha="right")
    axes[0].set_ylabel("后悔值")
    axes[0].set_title("(a) 代表方案后悔值比较")
    axes[0].legend(frameon=False)
    clean_axis(axes[0])

    top = enriched.nsmallest(12, "max_regret").sort_values("max_regret", ascending=False)
    labels = [
        f"a={row.pin_width_ratio:.3f}, n={int(row.pin_rows)}"
        for row in top.itertuples()
    ]
    colors = ["#D98245" if int(row.pin_rows) == 6 else "#9E9E9E" for row in top.itertuples()]
    axes[1].barh(np.arange(len(top)), top["max_regret"], color=colors)
    axes[1].set_yticks(np.arange(len(top)), labels)
    axes[1].set_xlabel("最大后悔")
    axes[1].set_title("(b) 最大后悔最小的邻域候选")
    for index, value in enumerate(top["max_regret"]):
        axes[1].text(value + 0.002, index, f"{value:.3f}", va="center", fontsize=8.5)
    axes[1].set_xlim(0, max(0.38, float(top["max_regret"].max()) * 1.16))
    clean_axis(axes[1], grid_axis="x")
    fig.tight_layout(w_pad=2.0)
    fig.savefig(FIGURE_DIR / "q4_regret_comparison_cn.png", dpi=300, bbox_inches="tight")
    plt.close(fig)


def save_application_scenario_figure(enriched, scenario_designs, application_summary, parameter_summary):
    fig, axes = plt.subplots(1, 2, figsize=(11.8, 5.1), constrained_layout=True)

    scenario_matrix = scenario_designs[["pin_width_ratio", "manifold_depth_ratio", "pin_rows"]].to_numpy(float)
    scenario_norm = column_normalize(scenario_matrix)
    axes[0].imshow(scenario_norm, cmap="YlGnBu", aspect="auto", vmin=0, vmax=1)
    axes[0].set_xticks([0, 1, 2], ["针肋宽度比 $a$", "歧管深高比 $b$", "针肋排数 $n$"])
    axes[0].set_yticks(np.arange(len(scenario_designs)), scenario_designs["short_label"])
    axes[0].set_title("(a) 代表性场景下的最优结构参数")
    for i, row in enumerate(scenario_designs.itertuples()):
        labels = [f"{row.pin_width_ratio:.4f}", f"{row.manifold_depth_ratio:.4f}", f"{int(row.pin_rows)}"]
        for j, label in enumerate(labels):
            color = "white" if scenario_norm[i, j] > 0.58 else "#222222"
            axes[0].text(j, i, label, ha="center", va="center", fontsize=8.8, color=color)

    region_matrix = parameter_summary[["mean_a", "mean_b", "mean_n"]].to_numpy(float)
    region_norm = column_normalize(region_matrix)
    axes[1].imshow(region_norm, cmap="YlOrRd", aspect="auto", vmin=0, vmax=1)
    axes[1].set_xticks([0, 1, 2], ["平均 $a$", "平均 $b$", "平均 $n$"])
    axes[1].set_yticks(np.arange(len(parameter_summary)), parameter_summary["application_region"])
    axes[1].set_title("(b) 权重区域内最优结构参数均值（括号为范围）")
    for i, row in enumerate(parameter_summary.itertuples()):
        labels = [
            f"{row.mean_a:.4f}\n[{row.min_a:.4f},{row.max_a:.4f}]",
            f"{row.mean_b:.3f}\n[{row.min_b:.3f},{row.max_b:.3f}]",
            f"{row.mean_n:.2f}\n[{int(row.min_n)},{int(row.max_n)}]",
        ]
        for j, label in enumerate(labels):
            color = "white" if region_norm[i, j] > 0.58 else "#222222"
            axes[1].text(j, i, label, ha="center", va="center", fontsize=8.1, color=color)

    for axis in axes:
        axis.tick_params(axis="x", labelrotation=12)
        axis.tick_params(length=0)
        for spine in axis.spines.values():
            spine.set_visible(False)
        axis.set_xticks(np.arange(-0.5, 3, 1), minor=True)
        axis.set_yticks(np.arange(-0.5, len(axis.get_yticklabels()), 1), minor=True)
        axis.grid(which="minor", color="white", linestyle="-", linewidth=1.2)
        axis.tick_params(which="minor", bottom=False, left=False)

    fig.suptitle("应用场景权重变化下的结构参数响应", fontsize=13, fontweight="semibold", y=1.03)
    fig.savefig(FIGURE_DIR / "q4_application_scenario_weight_effects_cn.png", dpi=300, bbox_inches="tight")
    plt.close(fig)


def column_normalize(matrix):
    matrix = np.asarray(matrix, dtype=float)
    minimum = matrix.min(axis=0, keepdims=True)
    maximum = matrix.max(axis=0, keepdims=True)
    denominator = np.where(maximum - minimum == 0, 1.0, maximum - minimum)
    return (matrix - minimum) / denominator


def save_structural_parameter_response_figure(scenario_designs, parameter_summary):
    fig, axes = plt.subplots(1, 2, figsize=(11.8, 5.1), constrained_layout=True)

    scenario_matrix = scenario_designs[["pin_width_ratio", "manifold_depth_ratio", "pin_rows"]].to_numpy(float)
    scenario_norm = column_normalize(scenario_matrix)
    im0 = axes[0].imshow(scenario_norm, cmap="YlGnBu", aspect="auto", vmin=0, vmax=1)
    axes[0].set_xticks([0, 1, 2], ["针肋宽度比 $a$", "歧管深高比 $b$", "针肋排数 $n$"])
    axes[0].set_yticks(np.arange(len(scenario_designs)), scenario_designs["short_label"])
    axes[0].set_title("(a) 代表性场景下的结构参数最优值")
    for i, row in enumerate(scenario_designs.itertuples()):
        values = [row.pin_width_ratio, row.manifold_depth_ratio, row.pin_rows]
        labels = [f"{values[0]:.4f}", f"{values[1]:.4f}", f"{int(values[2])}"]
        for j, label in enumerate(labels):
            color = "white" if scenario_norm[i, j] > 0.58 else "#222222"
            axes[0].text(j, i, label, ha="center", va="center", fontsize=8.8, color=color)

    region_matrix = parameter_summary[["mean_a", "mean_b", "mean_n"]].to_numpy(float)
    region_norm = column_normalize(region_matrix)
    im1 = axes[1].imshow(region_norm, cmap="YlOrRd", aspect="auto", vmin=0, vmax=1)
    axes[1].set_xticks([0, 1, 2], ["平均 $a$", "平均 $b$", "平均 $n$"])
    axes[1].set_yticks(np.arange(len(parameter_summary)), parameter_summary["application_region"])
    axes[1].set_title("(b) 权重区域内场景最优结构参数均值（括号为范围）")
    for i, row in enumerate(parameter_summary.itertuples()):
        labels = [
            f"{row.mean_a:.4f}\n[{row.min_a:.4f},{row.max_a:.4f}]",
            f"{row.mean_b:.3f}\n[{row.min_b:.3f},{row.max_b:.3f}]",
            f"{row.mean_n:.2f}\n[{int(row.min_n)},{int(row.max_n)}]",
        ]
        for j, label in enumerate(labels):
            color = "white" if region_norm[i, j] > 0.58 else "#222222"
            axes[1].text(j, i, label, ha="center", va="center", fontsize=8.2, color=color)

    for axis in axes:
        axis.tick_params(axis="x", labelrotation=12)
        axis.tick_params(length=0)
        for spine in axis.spines.values():
            spine.set_visible(False)
        axis.set_xticks(np.arange(-0.5, 3, 1), minor=True)
        axis.set_yticks(np.arange(-0.5, len(axis.get_yticklabels()), 1), minor=True)
        axis.grid(which="minor", color="white", linestyle="-", linewidth=1.2)
        axis.tick_params(which="minor", bottom=False, left=False)

    fig.savefig(FIGURE_DIR / "q4_structural_parameter_weight_response_cn.png", dpi=300, bbox_inches="tight")
    plt.close(fig)


def save_convergence_figure(convergence_frame):
    fig, axis = plt.subplots(figsize=(7.4, 3.7))
    axis.plot(
        convergence_frame["weight_count"],
        convergence_frame["max_regret"],
        marker="o",
        linewidth=2.0,
        color="#4F81BD",
    )
    first = convergence_frame.iloc[0]
    last = convergence_frame.iloc[-1]
    for row in (first, last):
        axis.text(
            row["weight_count"],
            row["max_regret"] + 0.0007,
            f"$(a,b,n)=({row['pin_width_ratio']:.3f},{row['manifold_depth_ratio']:.1f},{int(row['pin_rows'])})$",
            ha="center",
            fontsize=8.5,
        )
    axis.set_xlabel("权重场景数")
    axis.set_ylabel("最小最大后悔")
    axis.set_title("权重网格加密下的偏好鲁棒方案收敛")
    center = float(convergence_frame["max_regret"].iloc[0])
    axis.set_ylim(center - 0.003, center + 0.003)
    clean_axis(axis)
    fig.tight_layout()
    fig.savefig(FIGURE_DIR / "q4_weight_convergence_cn.png", dpi=300, bbox_inches="tight")
    plt.close(fig)


def main():
    configure()
    TABLE_DIR.mkdir(parents=True, exist_ok=True)
    FIGURE_DIR.mkdir(parents=True, exist_ok=True)

    front = load_front()
    convergence_frame = convergence(front)
    enriched, regions, region_summary = evaluate_weight_space(front, resolution=101)
    selected = selected_designs(enriched)
    comparison = comparison_rows(selected)
    scenario_designs = scenario_representatives(enriched)
    application_summary = scenario_region_summary(regions)
    parameter_summary = application_parameter_summary(regions)

    enriched.to_csv(TABLE_DIR / "q4_pareto_with_regret.csv", index=False)
    regions.to_csv(TABLE_DIR / "q4_weight_regions.csv", index=False)
    region_summary.to_csv(TABLE_DIR / "q4_weight_region_summary.csv", index=False)
    convergence_frame.to_csv(TABLE_DIR / "q4_weight_convergence.csv", index=False)
    selected.to_csv(TABLE_DIR / "q4_representative_designs.csv", index=False)
    comparison.to_csv(TABLE_DIR / "q4_representative_comparison.csv", index=False)
    scenario_designs.to_csv(TABLE_DIR / "q4_application_scenario_representatives.csv", index=False)
    application_summary.to_csv(TABLE_DIR / "q4_application_scenario_region_summary.csv", index=False)
    parameter_summary.to_csv(TABLE_DIR / "q4_application_parameter_region_summary.csv", index=False)

    save_weight_region_figure(regions)
    save_application_scenario_figure(enriched, scenario_designs, application_summary, parameter_summary)
    save_structural_parameter_response_figure(scenario_designs, parameter_summary)
    save_regret_figure(enriched, selected)
    save_convergence_figure(convergence_frame)

    print(scenario_designs.to_string(index=False))
    print(application_summary.to_string(index=False))
    print(parameter_summary.to_string(index=False))
    print(selected.to_string(index=False))
    print(region_summary.to_string(index=False))


if __name__ == "__main__":
    main()
