from pathlib import Path
import json

import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator
import numpy as np
import pandas as pd

from run_stage6_8_feasibility import (
    FEATURES,
    SEED,
    TARGETS,
    compare_models,
    load_data,
    predict_objectives,
)


PROJECT = Path(__file__).resolve().parents[1]
FIGURE_DIR = PROJECT / "06_figures"
TABLE_DIR = PROJECT / "07_tables"
AUDIT_DIR = PROJECT / "09_audit"

DESIGNS = {
    "q3_balanced": "Q3 综合最优",
    "q4_preference_robust": "Q4 偏好鲁棒",
}
PARAMETERS = {
    "pin_width_ratio": "针肋宽度比 $a$",
    "manifold_depth_ratio": "歧管深高比 $b$",
    "pin_rows": "针肋排数 $n$",
}
TARGET_LABELS = {
    "thermal_resistance": "热阻 $R^*$",
    "pressure_drop": "压降 $\\Delta p^*$",
    "temperature_nonuniformity": "温度非均匀性 $U^*$",
}
TARGET_COLORS = {
    "thermal_resistance": "#32658A",
    "pressure_drop": "#C65D57",
    "temperature_nonuniformity": "#5B8C5A",
}
DESIGN_STYLES = {
    "q3_balanced": {
        "linestyle": "-",
        "marker": "o",
        "color": "#3F6F99",
    },
    "q4_preference_robust": {
        "linestyle": "--",
        "marker": "s",
        "color": "#D17A36",
    },
}
RHO_LEVELS = np.array([0.01, 0.02, 0.03, 0.04, 0.05])


def configure_plotting():
    mpl.rcParams.update(
        {
            "font.family": "sans-serif",
            "font.sans-serif": [
                "Microsoft YaHei",
                "SimHei",
                "Noto Sans CJK SC",
                "DejaVu Sans",
            ],
            "axes.unicode_minus": False,
            "mathtext.fontset": "dejavusans",
            "font.size": 9,
            "axes.titlesize": 9.5,
            "axes.titleweight": "normal",
            "axes.labelsize": 9,
            "axes.spines.top": False,
            "axes.spines.right": False,
            "axes.linewidth": 0.8,
            "xtick.labelsize": 8,
            "ytick.labelsize": 8,
            "legend.frameon": False,
            "pdf.fonttype": 42,
            "svg.fonttype": "none",
        }
    )


def save_figure(fig, stem, width_in=None):
    if width_in is not None:
        current = fig.get_size_inches()
        fig.set_size_inches(width_in, width_in * current[1] / current[0])
    fig.savefig(FIGURE_DIR / f"{stem}.pdf", bbox_inches="tight")
    fig.savefig(FIGURE_DIR / f"{stem}.svg", bbox_inches="tight")
    fig.savefig(FIGURE_DIR / f"{stem}.png", dpi=360, bbox_inches="tight")
    plt.close(fig)


def representative_designs():
    frame = pd.read_csv(TABLE_DIR / "q4_representative_designs.csv")
    rows = []
    source_names = {
        "q3_balanced": "q3_balanced",
        "q4_preference_robust": "q4_minimax_regret",
    }
    for design, source in source_names.items():
        row = frame.loc[frame["design"] == source].iloc[0]
        record = {"design": design, "design_label": DESIGNS[design]}
        for column in FEATURES + TARGETS:
            record[column] = float(row[column])
        rows.append(record)
    return pd.DataFrame(rows)


def bounded_grid(base, rho, count=101):
    a_low = max(0.1, base[0] * (1 - rho))
    a_high = min(0.3, base[0] * (1 + rho))
    b_low = max(3.0, base[1] * (1 - rho))
    b_high = min(4.5, base[1] * (1 + rho))
    a_values = np.linspace(a_low, a_high, count)
    b_values = np.linspace(b_low, b_high, count)
    return np.array(
        [[a, b, base[2]] for a in a_values for b in b_values],
        dtype=float,
    )


def sensitivity_indices(designs, models, relative_step=0.01):
    records = []
    for _, design in designs.iterrows():
        base = design[FEATURES].to_numpy(float)
        nominal = predict_objectives(models, base.reshape(1, -1))[0]

        continuous_scenarios = {
            "pin_width_ratio": [
                np.array([base[0] * (1 - relative_step), base[1], base[2]]),
                np.array([base[0] * (1 + relative_step), base[1], base[2]]),
            ],
            "manifold_depth_ratio": [
                np.array([base[0], base[1] * (1 - relative_step), base[2]]),
                np.array([base[0], base[1] * (1 + relative_step), base[2]]),
            ],
        }
        for parameter, points in continuous_scenarios.items():
            parameter_index = FEATURES.index(parameter)
            sensitivities = [[] for _ in TARGETS]
            for point in points:
                valid = 0.1 <= point[0] <= 0.3 and 3.0 <= point[1] <= 4.5
                if not valid:
                    continue
                values = predict_objectives(models, point.reshape(1, -1))[0]
                relative_input = abs(
                    (point[parameter_index] - base[parameter_index])
                    / base[parameter_index]
                )
                for target_index in range(len(TARGETS)):
                    relative_output = abs(
                        (values[target_index] - nominal[target_index])
                        / nominal[target_index]
                    )
                    sensitivities[target_index].append(relative_output / relative_input)
            for target_index, target in enumerate(TARGETS):
                records.append(
                    {
                        "design": design["design"],
                        "design_label": design["design_label"],
                        "parameter": parameter,
                        "parameter_label": PARAMETERS[parameter],
                        "target": target,
                        "target_label": TARGET_LABELS[target],
                        "normalized_sensitivity": float(max(sensitivities[target_index])),
                        "available_directions": len(sensitivities[target_index]),
                    }
                )

        n0 = int(round(base[2]))
        n_points = sorted(set([max(2, n0 - 1), min(10, n0 + 1)]))
        sensitivities = [[] for _ in TARGETS]
        for n_value in n_points:
            point = base.copy()
            point[2] = float(n_value)
            values = predict_objectives(models, point.reshape(1, -1))[0]
            relative_input = abs((n_value - n0) / n0)
            for target_index in range(len(TARGETS)):
                relative_output = abs(
                    (values[target_index] - nominal[target_index])
                    / nominal[target_index]
                )
                sensitivities[target_index].append(relative_output / relative_input)
        for target_index, target in enumerate(TARGETS):
            records.append(
                {
                    "design": design["design"],
                    "design_label": design["design_label"],
                    "parameter": "pin_rows",
                    "parameter_label": PARAMETERS["pin_rows"],
                    "target": target,
                    "target_label": TARGET_LABELS[target],
                    "normalized_sensitivity": float(max(sensitivities[target_index])),
                    "available_directions": len(sensitivities[target_index]),
                }
            )
    return pd.DataFrame(records)


def worst_case_stability(designs, models):
    records = []
    for _, design in designs.iterrows():
        base = design[FEATURES].to_numpy(float)
        nominal = predict_objectives(models, base.reshape(1, -1))[0]
        for rho in RHO_LEVELS:
            grid = bounded_grid(base, rho)
            values = predict_objectives(models, grid)
            relative = (values - nominal) / nominal * 100
            for target_index, target in enumerate(TARGETS):
                target_relative = relative[:, target_index]
                worst_index = int(np.argmax(target_relative))
                records.append(
                    {
                        "design": design["design"],
                        "design_label": design["design_label"],
                        "rho": rho,
                        "rho_pct": rho * 100,
                        "target": target,
                        "target_label": TARGET_LABELS[target],
                        "worst_deterioration_pct": float(max(0.0, target_relative[worst_index])),
                        "best_improvement_pct": float(min(0.0, target_relative.min())),
                        "worst_a": float(grid[worst_index, 0]),
                        "worst_b": float(grid[worst_index, 1]),
                        "pin_rows": int(round(base[2])),
                    }
                )
    return pd.DataFrame(records)


def discrete_row_scenarios(designs, models):
    records = []
    for _, design in designs.iterrows():
        base = design[FEATURES].to_numpy(float)
        nominal = predict_objectives(models, base.reshape(1, -1))[0]
        n0 = int(round(base[2]))
        for scenario_n in [n0 - 1, n0 + 1]:
            if not 2 <= scenario_n <= 10:
                continue
            point = base.copy()
            point[2] = scenario_n
            values = predict_objectives(models, point.reshape(1, -1))[0]
            for target_index, target in enumerate(TARGETS):
                records.append(
                    {
                        "design": design["design"],
                        "design_label": design["design_label"],
                        "nominal_n": n0,
                        "scenario_n": scenario_n,
                        "target": target,
                        "target_label": TARGET_LABELS[target],
                        "relative_change_pct": float(
                            (values[target_index] - nominal[target_index])
                            / nominal[target_index]
                            * 100
                        ),
                    }
                )
    return pd.DataFrame(records)


def operating_conditions():
    return pd.DataFrame(
        [
            {
                "operating_parameter": "入口流量 $Q_v$",
                "conditional_relation": "$\\partial\\ln R_{th}/\\partial\\ln Q_v=-m\\phi$；$\\partial\\ln\\Delta p/\\partial\\ln Q_v=r_p>0$",
                "effect": "流量增大通常降低热阻、提高压降；均温性取决于流量分配",
                "boundary": "附件无多流量数据，不能给出精确变化幅度",
            },
            {
                "operating_parameter": "入口温度 $T_{in}$",
                "conditional_relation": "$\\partial T_{max}/\\partial T_{in}=1$（物性不变）",
                "effect": "入口温度升高近似等量抬升绝对最高温度",
                "boundary": "无量纲指标变化方向取决于定义与物性",
            },
            {
                "operating_parameter": "热源功率 $P$",
                "conditional_relation": "$T_{max}-T_{in}=P R_{th}$",
                "effect": "热源增强近似同比例放大温升与热点风险",
                "boundary": "仅在线性传热、物性不变近似下成立",
            },
        ]
    )


def plot_sensitivity_matrix(sensitivity):
    configure_plotting()
    parameter_order = list(PARAMETERS)
    target_order = list(TARGETS)
    row_labels = [
        "$a$",
        "$b$（域内单侧）",
        "$n$",
    ]
    fig, axes = plt.subplots(1, 2, figsize=(7.15, 2.35), constrained_layout=True)
    for panel_index, (axis, design) in enumerate(zip(axes, DESIGNS)):
        subset = sensitivity.loc[sensitivity["design"] == design]
        matrix = (
            subset.pivot(index="parameter", columns="target", values="normalized_sensitivity")
            .reindex(index=parameter_order, columns=target_order)
        )
        image = axis.imshow(
            matrix.to_numpy(float),
            cmap="Blues",
            vmin=0,
            vmax=1,
            aspect="auto",
        )
        axis.set_title(f"({chr(97 + panel_index)}) {DESIGNS[design]}", pad=5)
        axis.set_xticks(
            np.arange(3),
            ["$R^*$", "$\\Delta p^*$", "$U^*$"],
        )
        axis.set_yticks(np.arange(3), row_labels)
        axis.tick_params(length=0)
        axis.set_xticks(np.arange(-0.5, 3, 1), minor=True)
        axis.set_yticks(np.arange(-0.5, 3, 1), minor=True)
        axis.grid(which="minor", color="white", linewidth=1.1)
        axis.tick_params(which="minor", bottom=False, left=False)
        for row in range(3):
            for col in range(3):
                value = matrix.iloc[row, col]
                text_color = "white" if value > 0.55 else "#222222"
                axis.text(
                    col,
                    row,
                    f"{value:.2f}",
                    ha="center",
                    va="center",
                    color=text_color,
                    fontsize=8.2,
                )
    colorbar = fig.colorbar(image, ax=axes, fraction=0.025, pad=0.025)
    colorbar.set_label("归一化敏感度")
    save_figure(fig, "q5_sensitivity_matrix_final_cn")


def plot_worst_case_stability(stability):
    configure_plotting()
    fig, axes = plt.subplots(1, 3, figsize=(7.25, 2.35), constrained_layout=True)
    for panel_index, (axis, target) in enumerate(zip(axes, TARGETS)):
        subset = stability.loc[stability["target"] == target]
        for design in DESIGNS:
            group = subset.loc[subset["design"] == design].sort_values("rho_pct")
            style = DESIGN_STYLES[design]
            axis.plot(
                group["rho_pct"],
                group["worst_deterioration_pct"],
                linestyle=style["linestyle"],
                marker=style["marker"],
                markersize=3.8,
                linewidth=1.5,
                color=style["color"],
                markerfacecolor="white"
                if design == "q4_preference_robust"
                else style["color"],
                markeredgecolor=style["color"],
                markeredgewidth=1.0,
                label=DESIGNS[design],
            )
        axis.set_title(f"({chr(97 + panel_index)}) {TARGET_LABELS[target]}", pad=5)
        axis.set_xticks([1, 2, 3, 4, 5])
        axis.set_ylim(bottom=0)
        axis.yaxis.set_major_locator(MaxNLocator(nbins=4))
        axis.grid(axis="y", color="#D9D9D9", linewidth=0.5, alpha=0.75)
    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(
        handles,
        labels,
        loc="upper center",
        ncol=2,
        bbox_to_anchor=(0.5, 1.07),
        fontsize=8,
        handlelength=2.5,
    )
    fig.supxlabel("连续结构扰动半宽 $\\rho$ / %", fontsize=9)
    fig.supylabel("最坏退化率 / %", fontsize=9)
    save_figure(fig, "q5_worstcase_stability_final_cn")


def main():
    FIGURE_DIR.mkdir(parents=True, exist_ok=True)
    TABLE_DIR.mkdir(parents=True, exist_ok=True)
    AUDIT_DIR.mkdir(parents=True, exist_ok=True)
    _, data = load_data()
    _, _, _, models, _ = compare_models(data)
    designs = representative_designs()
    sensitivity = sensitivity_indices(designs, models)
    stability = worst_case_stability(designs, models)
    row_scenarios = discrete_row_scenarios(designs, models)
    conditions = operating_conditions()

    designs.to_csv(TABLE_DIR / "q5_final_designs.csv", index=False)
    sensitivity.to_csv(TABLE_DIR / "q5_final_sensitivity_indices.csv", index=False)
    stability.to_csv(TABLE_DIR / "q5_final_worstcase_stability.csv", index=False)
    row_scenarios.to_csv(TABLE_DIR / "q5_final_discrete_row_scenarios.csv", index=False)
    conditions.to_csv(TABLE_DIR / "q5_final_operating_conditions.csv", index=False)

    plot_sensitivity_matrix(sensitivity)
    plot_worst_case_stability(stability)

    summary = stability.loc[stability["rho"] == 0.03].copy()
    report = {
        "seed": SEED,
        "designs": designs.to_dict(orient="records"),
        "rho_3pct_worstcase": summary.to_dict(orient="records"),
        "figures": [
            "q5_sensitivity_matrix_final_cn",
            "q5_worstcase_stability_final_cn",
        ],
    }
    (AUDIT_DIR / "q5_final_clean_run.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
