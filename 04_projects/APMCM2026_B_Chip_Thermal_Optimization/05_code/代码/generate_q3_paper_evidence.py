from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from feasibility_models import incremental_pareto_mask
from run_stage6_8_feasibility import (
    FEATURES,
    TARGETS,
    TARGET_LABELS,
    load_data,
    model_factories,
    predict_objectives,
)


PROJECT = Path(__file__).resolve().parents[1]
FIGURE_DIR = PROJECT / "06_figures"
TABLE_DIR = PROJECT / "07_tables"

MAIN_MODEL = "poly3_ridge"
ALTERNATIVE_MODEL = "rbf_g0.1_r0.0001"
MODEL_WEIGHT = 0.25
ODD_WEIGHT = 1.0

TARGET_CN = {
    "thermal_resistance": "热阻",
    "pressure_drop": "压降",
    "temperature_nonuniformity": "温度非均匀性",
}
COLORS = {
    "thermal_resistance": "#326B9B",
    "pressure_drop": "#D77B2D",
    "temperature_nonuniformity": "#5D8150",
}


def configure_chinese():
    plt.rcParams["font.sans-serif"] = [
        "Microsoft YaHei",
        "SimHei",
        "Noto Sans CJK SC",
        "Arial Unicode MS",
    ]
    plt.rcParams["axes.unicode_minus"] = False
    plt.rcParams["figure.facecolor"] = "white"
    plt.rcParams["axes.facecolor"] = "white"


def fit_models(data):
    factories = model_factories()
    x = data[FEATURES].to_numpy(float)
    main = {}
    alternative = {}
    for target in TARGETS:
        y = data[target].to_numpy(float)
        main[target] = factories[MAIN_MODEL]().fit(x, y)
        alternative[target] = factories[ALTERNATIVE_MODEL]().fit(x, y)
    return main, alternative


def candidate_grid(a_count, b_count):
    return np.array(
        [
            [a, b, float(n)]
            for n in range(2, 11)
            for a in np.linspace(0.1, 0.3, a_count)
            for b in np.linspace(3.0, 4.5, b_count)
        ],
        dtype=float,
    )


def leave_pin_row_error():
    comparison = pd.read_csv(TABLE_DIR / "stage10_q2_model_comparison.csv")
    selected = comparison.loc[comparison["model"] == MAIN_MODEL].set_index("target")
    return np.array([selected.loc[target, "leave_layer_nrmse"] for target in TARGETS], dtype=float)


def evaluate(candidates, main, alternative, ranges, odd_weight=ODD_WEIGHT, model_weight=MODEL_WEIGHT):
    prediction = predict_objectives(main, candidates)
    alternative_prediction = predict_objectives(alternative, candidates)
    disagreement = np.abs(prediction - alternative_prediction)
    odd = (candidates[:, 2] % 2 == 1).astype(float)
    odd_error = leave_pin_row_error()
    conservative = (
        prediction
        + model_weight * disagreement
        + odd_weight * odd[:, None] * odd_error * ranges
    )
    risk_score = (disagreement / ranges).mean(axis=1) + odd_weight * odd * odd_error.mean()
    pareto = incremental_pareto_mask(conservative)

    frame = pd.DataFrame(
        np.column_stack([candidates, prediction, conservative]),
        columns=FEATURES + TARGETS + [f"conservative_{target}" for target in TARGETS],
    )
    frame["odd_layer"] = odd.astype(int)
    frame["risk_score"] = risk_score
    frame["pareto"] = pareto.astype(int)
    return frame, conservative, pareto


def select_designs(frame, conservative, pareto):
    front = frame.loc[pareto].reset_index(drop=True)
    front_objectives = conservative[pareto]
    minimum = front_objectives.min(axis=0)
    span = front_objectives.max(axis=0) - minimum
    span[span == 0] = 1.0
    normalized = (front_objectives - minimum) / span
    distance = np.linalg.norm(normalized, axis=1)
    front["ideal_distance"] = distance
    for index, target in enumerate(TARGETS):
        front[f"normalized_{target}"] = normalized[:, index]

    balanced_index = int(np.argmin(distance))
    even_indices = np.flatnonzero(front["odd_layer"].to_numpy(int) == 0)
    even_backup_index = int(even_indices[np.argmin(distance[even_indices])])
    front["balanced"] = 0
    front["observed_layer_backup"] = 0
    front.loc[balanced_index, "balanced"] = 1
    front.loc[even_backup_index, "observed_layer_backup"] = 1
    return front


def solve(a_count, b_count, main, alternative, ranges, odd_weight=ODD_WEIGHT, model_weight=MODEL_WEIGHT):
    candidates = candidate_grid(a_count, b_count)
    frame, conservative, pareto = evaluate(
        candidates,
        main,
        alternative,
        ranges,
        odd_weight=odd_weight,
        model_weight=model_weight,
    )
    return select_designs(frame, conservative, pareto)


def convergence(main, alternative, ranges):
    records = []
    for a_count, b_count in ((21, 17), (31, 25), (41, 33), (81, 65)):
        front = solve(a_count, b_count, main, alternative, ranges)
        for design, flag in (
            ("综合最优", "balanced"),
            ("已观测层备选", "observed_layer_backup"),
        ):
            row = front.loc[front[flag] == 1].iloc[0]
            records.append(
                {
                    "a_count": a_count,
                    "b_count": b_count,
                    "candidate_count": a_count * b_count * 9,
                    "pareto_count": len(front),
                    "design": design,
                    **row[
                        FEATURES
                        + TARGETS
                        + ["risk_score", "ideal_distance"]
                    ].to_dict(),
                }
            )
    return pd.DataFrame(records)


def risk_sensitivity(candidates, main, alternative, ranges):
    records = []
    for model_weight in (0.0, 0.1, 0.25, 0.5, 1.0):
        for odd_weight in (0.0, 1.0, 2.0, 3.0):
            frame, conservative, pareto = evaluate(
                candidates,
                main,
                alternative,
                ranges,
                odd_weight=odd_weight,
                model_weight=model_weight,
            )
            front = select_designs(frame, conservative, pareto)
            row = front.loc[front["balanced"] == 1].iloc[0]
            records.append(
                {
                    "model_weight": model_weight,
                    "odd_weight": odd_weight,
                    "pareto_count": len(front),
                    **row[
                        FEATURES
                        + TARGETS
                        + ["risk_score", "ideal_distance"]
                    ].to_dict(),
                }
            )
    return pd.DataFrame(records)


def selected_comparison(front):
    selected = front.loc[
        (front["balanced"] == 1) | (front["observed_layer_backup"] == 1)
    ].copy()
    selected["design"] = np.where(
        selected["balanced"] == 1, "综合最优", "已观测层备选"
    )
    columns = [
        "design",
        *FEATURES,
        *TARGETS,
        *[f"conservative_{target}" for target in TARGETS],
        *[f"normalized_{target}" for target in TARGETS],
        "odd_layer",
        "risk_score",
        "ideal_distance",
    ]
    return selected[columns]


def save_pareto_figure(front, selected):
    configure_chinese()
    fig, axes = plt.subplots(1, 2, figsize=(12.2, 4.8), gridspec_kw={"width_ratios": [1.35, 1]})

    even = front["odd_layer"] == 0
    odd = ~even
    scatter = axes[0].scatter(
        front.loc[even, "thermal_resistance"],
        front.loc[even, "pressure_drop"],
        c=front.loc[even, "temperature_nonuniformity"],
        cmap="viridis",
        s=24,
        alpha=0.65,
        edgecolors="none",
        label="附件已观测偶数层",
    )
    axes[0].scatter(
        front.loc[odd, "thermal_resistance"],
        front.loc[odd, "pressure_drop"],
        s=30,
        alpha=0.75,
        facecolors="none",
        edgecolors="#8B6F47",
        linewidths=0.8,
        label="跨层预测奇数层",
    )
    markers = {"综合最优": ("*", "#C33E3E"), "已观测层备选": ("D", "#222222")}
    for _, row in selected.iterrows():
        marker, color = markers[row["design"]]
        axes[0].scatter(
            row["thermal_resistance"],
            row["pressure_drop"],
            marker=marker,
            s=135 if marker == "*" else 75,
            color=color,
            edgecolor="white",
            linewidth=0.8,
            zorder=5,
            label=row["design"],
        )
    axes[0].set_xlabel("无量纲热阻")
    axes[0].set_ylabel("无量纲压降")
    axes[0].set_title("(a) 风险修正 Pareto 权衡解集")
    axes[0].grid(alpha=0.2)
    axes[0].legend(fontsize=8, frameon=False)
    fig.colorbar(scatter, ax=axes[0], label="无量纲温度非均匀性")

    x = np.arange(len(TARGETS))
    width = 0.32
    for offset, (_, row) in zip((-width / 2, width / 2), selected.iterrows()):
        values = [row[f"normalized_{target}"] for target in TARGETS]
        color = "#C55A5A" if row["design"] == "综合最优" else "#4C6A83"
        axes[1].bar(x + offset, values, width, label=row["design"], color=color, alpha=0.9)
    axes[1].set_xticks(x, [TARGET_CN[target] for target in TARGETS])
    axes[1].set_ylabel("风险修正目标归一化值")
    axes[1].set_ylim(0, 1.05)
    axes[1].set_title("(b) 两个代表方案的三目标权衡")
    axes[1].grid(axis="y", alpha=0.2)
    axes[1].legend(frameon=False)

    fig.tight_layout()
    fig.savefig(FIGURE_DIR / "q3_pareto_tradeoff_cn.png", dpi=260, bbox_inches="tight")
    plt.close(fig)


def save_integer_layer_figure(front):
    configure_chinese()
    layer = (
        front.groupby("pin_rows")
        .agg(
            pareto_count=("pin_rows", "size"),
            min_ideal_distance=("ideal_distance", "min"),
            min_risk=("risk_score", "min"),
        )
        .reset_index()
    )
    fig, axis = plt.subplots(figsize=(8.8, 4.5))
    colors = ["#C8D8E8" if int(n) % 2 == 0 else "#E7C6C6" for n in layer["pin_rows"]]
    axis.bar(layer["pin_rows"], layer["pareto_count"], color=colors, edgecolor="white")
    axis.set_xlabel("整数针肋排数 $n$")
    axis.set_ylabel("Pareto 候选数量")
    axis.set_xticks(range(2, 11))
    axis.grid(axis="y", alpha=0.2)
    second = axis.twinx()
    second.plot(
        layer["pin_rows"],
        layer["min_ideal_distance"],
        color="#3D5A80",
        marker="o",
        linewidth=1.8,
        label="各排数层最小理想点距离",
    )
    second.set_ylabel("最小理想点距离")
    second.legend(frameon=False, loc="upper left")
    axis.set_title("不同整数排数层对 Pareto 权衡边界的贡献")
    fig.tight_layout()
    fig.savefig(FIGURE_DIR / "q3_integer_layer_contribution_cn.png", dpi=260, bbox_inches="tight")
    plt.close(fig)


def save_sensitivity_figure(sensitivity):
    configure_chinese()
    pivot = sensitivity.pivot(index="odd_weight", columns="model_weight", values="pin_rows")
    fig, axis = plt.subplots(figsize=(7.5, 4.6))
    image = axis.imshow(pivot.to_numpy(float), cmap="YlGnBu", vmin=2, vmax=10, aspect="auto")
    axis.set_xticks(np.arange(len(pivot.columns)), [f"{value:g}" for value in pivot.columns])
    axis.set_yticks(np.arange(len(pivot.index)), [f"{value:g}" for value in pivot.index])
    axis.set_xlabel("模型分歧惩罚系数 $\\lambda_m$")
    axis.set_ylabel("奇数层惩罚系数 $\\lambda_o$")
    axis.set_title("风险参数变化下综合最优排数")
    for row in range(len(pivot.index)):
        for column in range(len(pivot.columns)):
            value = int(round(pivot.iloc[row, column]))
            axis.text(column, row, str(value), ha="center", va="center", color="black", fontsize=10)
    fig.colorbar(image, ax=axis, label="综合最优整数排数 $n$")
    fig.tight_layout()
    fig.savefig(FIGURE_DIR / "q3_risk_sensitivity_cn.png", dpi=260, bbox_inches="tight")
    plt.close(fig)


def main():
    FIGURE_DIR.mkdir(parents=True, exist_ok=True)
    TABLE_DIR.mkdir(parents=True, exist_ok=True)
    _, data = load_data()
    main_models, alternative_models = fit_models(data)
    ranges = data[TARGETS].max().to_numpy(float) - data[TARGETS].min().to_numpy(float)

    convergence_frame = convergence(main_models, alternative_models, ranges)
    candidates = candidate_grid(81, 65)
    frame, conservative, pareto = evaluate(
        candidates, main_models, alternative_models, ranges
    )
    front = select_designs(frame, conservative, pareto)
    selected = selected_comparison(front)
    sensitivity = risk_sensitivity(candidates, main_models, alternative_models, ranges)

    front.to_csv(TABLE_DIR / "q3_risk_adjusted_pareto.csv", index=False)
    selected.to_csv(TABLE_DIR / "q3_selected_designs.csv", index=False)
    convergence_frame.to_csv(TABLE_DIR / "q3_grid_convergence.csv", index=False)
    sensitivity.to_csv(TABLE_DIR / "q3_risk_sensitivity.csv", index=False)

    save_pareto_figure(front, selected)
    save_integer_layer_figure(front)
    save_sensitivity_figure(sensitivity)

    print(selected.to_string(index=False))
    print(f"candidate_count={len(candidates)}, pareto_count={len(front)}, odd_pareto_count={int(front['odd_layer'].sum())}")


if __name__ == "__main__":
    main()
