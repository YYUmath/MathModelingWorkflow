from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from run_stage6_8_feasibility import (
    FEATURES,
    SEED,
    TARGETS,
    compare_models,
    load_data,
    model_factories,
)


PROJECT = Path(__file__).resolve().parents[1]
TABLE_DIR = PROJECT / "07_tables"
FIGURE_DIR = PROJECT / "06_figures"

FEATURE_LABELS = {
    "pin_width_ratio": "针肋宽度比 $a$",
    "manifold_depth_ratio": "歧管深高比 $b$",
    "pin_rows": "针肋排数 $n$",
}
TARGET_LABELS = {
    "thermal_resistance": "无量纲热阻",
    "pressure_drop": "无量纲压降",
    "temperature_nonuniformity": "无量纲温度非均匀性",
}
SHORT_TARGET_LABELS = {
    "thermal_resistance": "热阻",
    "pressure_drop": "压降",
    "temperature_nonuniformity": "温度非均匀性",
}
VARIABLE_SYMBOLS = {
    "pin_width_ratio": "$a$",
    "manifold_depth_ratio": "$b$",
    "pin_rows": "$n$",
    "thermal_resistance": "$R^*$",
    "pressure_drop": "$\\Delta p^*$",
    "temperature_nonuniformity": "$U^*$",
}
COLORS = {
    "thermal_resistance": "#2F6690",
    "pressure_drop": "#D07A3A",
    "temperature_nonuniformity": "#5B7F4A",
}
LIGHT_COLORS = {
    "thermal_resistance": "#BFD3E2",
    "pressure_drop": "#EBC9AF",
    "temperature_nonuniformity": "#C9D7C1",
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


def modeling_route_figure():
    fig, axis = plt.subplots(figsize=(11.8, 2.15))
    axis.set_xlim(0, 1)
    axis.set_ylim(0, 1)
    axis.axis("off")

    labels = [
        "附件离散样本\n84组结构数据",
        "边界识别与预处理\n分离无针肋拓扑",
        "建立结构—性能映射\n二次、三次岭、RBF",
        "响应与交互规律\n主效应、曲率、交互",
        "拟合与预测评估\n模型比较与分层验证",
        "传递至问题三\n混合变量多目标优化",
    ]
    colors = ["#DCE6F1", "#EAF1F8", "#F5E7D3", "#F8ECD9", "#DDEBD8", "#D7E5D1"]
    centers = np.linspace(0.09, 0.91, len(labels))
    width, height = 0.145, 0.43
    for index, (center, label, color) in enumerate(zip(centers, labels, colors)):
        rectangle = plt.Rectangle(
            (center - width / 2, 0.5 - height / 2),
            width,
            height,
            facecolor=color,
            edgecolor="#49637A",
            linewidth=1.0,
        )
        axis.add_patch(rectangle)
        axis.text(center, 0.5, label, ha="center", va="center", fontsize=9)
        if index < len(labels) - 1:
            axis.annotate(
                "",
                xy=(centers[index + 1] - width / 2 - 0.008, 0.5),
                xytext=(center + width / 2 + 0.008, 0.5),
                arrowprops={"arrowstyle": "->", "color": "#49637A", "linewidth": 1.2},
            )
    fig.tight_layout()
    fig.savefig(FIGURE_DIR / "q2_modeling_route_cn.png", dpi=240, bbox_inches="tight")
    plt.close(fig)


def repeated_oof_mean(factory, x, y, repeats=8, folds=5):
    rng = np.random.default_rng(SEED)
    prediction_sum = np.zeros(len(x), dtype=float)
    prediction_count = np.zeros(len(x), dtype=int)
    for _ in range(repeats):
        indices = rng.permutation(len(x))
        for test_indices in np.array_split(indices, folds):
            train_indices = np.setdiff1d(indices, test_indices, assume_unique=True)
            model = factory().fit(x[train_indices], y[train_indices])
            prediction_sum[test_indices] += model.predict(x[test_indices])
            prediction_count[test_indices] += 1
    return prediction_sum / prediction_count


def data_exploration_figure(raw, data):
    spearman = data[FEATURES + TARGETS].corr(method="spearman")

    fig, axis = plt.subplots(figsize=(7.2, 5.6))
    image = axis.imshow(spearman.to_numpy(), cmap="RdBu_r", vmin=-1, vmax=1)
    labels = [VARIABLE_SYMBOLS[column] for column in spearman.columns]
    axis.set_xticks(np.arange(len(labels)), labels)
    axis.set_yticks(np.arange(len(labels)), labels)
    axis.tick_params(top=True, bottom=False, labeltop=True, labelbottom=False)
    axis.set_xticks(np.arange(-0.5, len(labels), 1), minor=True)
    axis.set_yticks(np.arange(-0.5, len(labels), 1), minor=True)
    axis.grid(which="minor", color="white", linestyle="-", linewidth=1.2)
    axis.tick_params(which="minor", bottom=False, left=False)
    for row in range(len(labels)):
        for column in range(len(labels)):
            value = spearman.iloc[row, column]
            text_color = "white" if abs(value) >= 0.55 else "#222222"
            axis.text(column, row, f"{value:.2f}", ha="center", va="center", color=text_color, fontsize=9)
    colorbar = fig.colorbar(image, ax=axis, fraction=0.045, pad=0.04)
    colorbar.set_label("Spearman 秩相关系数")
    fig.tight_layout()
    fig.savefig(FIGURE_DIR / "q2_spearman_correlation_heatmap_cn.png", dpi=300, bbox_inches="tight")
    plt.close(fig)

    fig, axes = plt.subplots(3, 3, figsize=(11.8, 8.4), sharey="row")
    panel_index = 0
    for row_index, target in enumerate(TARGETS):
        for column_index, feature in enumerate(FEATURES):
            axis = axes[row_index, column_index]
            levels = sorted(data[feature].unique())
            grouped_values = [
                data.loc[data[feature] == level, target].to_numpy(float)
                for level in levels
            ]
            boxes = axis.boxplot(
                grouped_values,
                tick_labels=[f"{level:g}" for level in levels],
                widths=0.58,
                patch_artist=True,
                showfliers=True,
                boxprops={"edgecolor": COLORS[target], "linewidth": 1.0},
                whiskerprops={"color": COLORS[target], "linewidth": 1.0},
                capprops={"color": COLORS[target], "linewidth": 1.0},
                medianprops={"color": "#222222", "linewidth": 1.4},
                flierprops={
                    "marker": "o",
                    "markerfacecolor": COLORS[target],
                    "markeredgecolor": "none",
                    "markersize": 2.8,
                    "alpha": 0.55,
                },
            )
            for patch in boxes["boxes"]:
                patch.set_facecolor(LIGHT_COLORS[target])
                patch.set_alpha(0.82)
            panel_label = chr(ord("a") + panel_index)
            axis.text(
                0.02,
                0.96,
                f"({panel_label})",
                transform=axis.transAxes,
                ha="left",
                va="top",
                fontsize=9,
                fontweight="semibold",
            )
            if row_index == 0:
                axis.set_title(FEATURE_LABELS[feature])
            if column_index == 0:
                axis.set_ylabel(TARGET_LABELS[target])
            if row_index == len(TARGETS) - 1:
                axis.set_xlabel("参数水平")
            clean_axis(axis)
            panel_index += 1
    fig.tight_layout(h_pad=1.7, w_pad=1.6)
    fig.savefig(FIGURE_DIR / "q2_parameter_group_boxplots_cn.png", dpi=300, bbox_inches="tight")
    plt.close(fig)

    fig, axes = plt.subplots(1, 3, figsize=(11.8, 3.45))
    rows_values = np.array(sorted(data["pin_rows"].unique()), dtype=float)
    panel_labels = ["(a)", "(b)", "(c)"]
    for axis, target, panel_label in zip(axes, TARGETS, panel_labels):
        grouped = data.groupby("pin_rows")[target]
        means = grouped.mean().reindex(rows_values).to_numpy()
        std = grouped.std().reindex(rows_values).to_numpy()
        axis.fill_between(
            rows_values,
            means - std,
            means + std,
            color=LIGHT_COLORS[target],
            alpha=0.72,
            linewidth=0,
            label="层均值 ± 标准差",
        )
        axis.plot(rows_values, means, marker="o", markersize=4.5, color=COLORS[target], linewidth=2.0, label="层均值")
        axis.set_xticks(rows_values)
        axis.set_xlabel("针肋排数 $n$")
        axis.set_ylabel(TARGET_LABELS[target])
        axis.set_title(f"{panel_label} {SHORT_TARGET_LABELS[target]}")
        clean_axis(axis)
        if target == "thermal_resistance":
            axis.legend(frameon=False, loc="best")

    fig.tight_layout(w_pad=2.2)
    fig.savefig(FIGURE_DIR / "q2_data_main_effects_cn.png", dpi=300, bbox_inches="tight")
    plt.close(fig)

    summary = data[FEATURES + TARGETS].agg(["min", "max", "mean", "std"]).T.reset_index()
    summary = summary.rename(columns={"index": "variable"})
    summary.to_csv(TABLE_DIR / "q2_data_descriptive_summary.csv", index=False)
    spearman.to_csv(TABLE_DIR / "q2_spearman_correlation.csv")


def interaction_surfaces(models, data):
    reference = {
        "pin_width_ratio": 0.20,
        "manifold_depth_ratio": 3.75,
        "pin_rows": 6.0,
    }
    grids = {
        "pin_width_ratio": np.linspace(0.10, 0.30, 45),
        "manifold_depth_ratio": np.linspace(3.0, 4.5, 45),
        "pin_rows": np.linspace(2.0, 10.0, 45),
    }
    pairs = [
        ("pin_width_ratio", "manifold_depth_ratio"),
        ("pin_width_ratio", "pin_rows"),
        ("manifold_depth_ratio", "pin_rows"),
    ]
    interaction_rows = []
    surfaces = {}
    for target in TARGETS:
        target_range = float(data[target].max() - data[target].min())
        for first, second in pairs:
            first_grid, second_grid = np.meshgrid(grids[first], grids[second])
            points = np.column_stack(
                [
                    np.full(first_grid.size, reference[feature], dtype=float)
                    for feature in FEATURES
                ]
            )
            points[:, FEATURES.index(first)] = first_grid.ravel()
            points[:, FEATURES.index(second)] = second_grid.ravel()
            surface = models[target].predict(points).reshape(first_grid.shape)

            additive = (
                surface.mean(axis=0, keepdims=True)
                + surface.mean(axis=1, keepdims=True)
                - surface.mean()
            )
            nonadditive = surface - additive
            strength = float(np.sqrt(np.mean(nonadditive**2)) / target_range)
            surfaces[(target, first, second)] = (first_grid, second_grid, surface, strength)
            interaction_rows.append(
                {
                    "target": target,
                    "first_feature": first,
                    "second_feature": second,
                    "slice_fixed_feature": next(feature for feature in FEATURES if feature not in (first, second)),
                    "slice_fixed_value": reference[next(feature for feature in FEATURES if feature not in (first, second))],
                    "normalized_interaction_strength": strength,
                }
            )

    interaction = pd.DataFrame(interaction_rows)
    fig, axes = plt.subplots(1, 3, figsize=(11.8, 3.75))
    strongest = (
        interaction.sort_values("normalized_interaction_strength", ascending=False)
        .groupby("target", sort=False)
        .head(1)
        .set_index("target")
        .reindex(TARGETS)
    )
    panel_labels = ["(a)", "(b)", "(c)"]
    for axis, target, panel_label in zip(axes, TARGETS, panel_labels):
        row = strongest.loc[target]
        first, second = row["first_feature"], row["second_feature"]
        first_grid, second_grid, surface, strength = surfaces[(target, first, second)]
        contours = axis.contourf(first_grid, second_grid, surface, levels=15, cmap="YlGnBu_r")
        axis.contour(first_grid, second_grid, surface, levels=7, colors="#FFFFFF", linewidths=0.45, alpha=0.82)
        axis.set_xlabel(FEATURE_LABELS[first])
        axis.set_ylabel(FEATURE_LABELS[second])
        fixed = next(feature for feature in FEATURES if feature not in (first, second))
        fixed_value = reference[fixed]
        axis.set_title(f"{panel_label} {SHORT_TARGET_LABELS[target]}：$H={strength:.4f}$\n固定 {FEATURE_LABELS[fixed]}={fixed_value:g}", fontsize=9.5)
        colorbar = fig.colorbar(contours, ax=axis, orientation="horizontal", fraction=0.08, pad=0.20, aspect=28)
        colorbar.ax.tick_params(labelsize=8)

    fig.tight_layout(w_pad=1.6)
    fig.savefig(FIGURE_DIR / "q2_key_interaction_surfaces_cn.png", dpi=300, bbox_inches="tight")
    plt.close(fig)

    fig, axes = plt.subplots(1, 3, figsize=(11.8, 3.15), sharex=True)
    pair_labels = ["$a\\times b$", "$a\\times n$", "$b\\times n$"]
    strength_matrix = np.array(
        [
            [
                surfaces[(target, first, second)][3]
                for first, second in pairs
            ]
            for target in TARGETS
        ]
    )
    for axis, target, values, panel_label in zip(axes, TARGETS, strength_matrix, panel_labels):
        order = np.argsort(values)
        colors = [LIGHT_COLORS[target]] * 3
        colors[int(np.argmax(values))] = COLORS[target]
        axis.barh(np.arange(3), values, color=colors, height=0.58)
        axis.set_yticks(np.arange(3), pair_labels)
        axis.set_title(f"{panel_label} {SHORT_TARGET_LABELS[target]}")
        axis.set_xlabel("归一化交互强度 $H_{ij}$")
        for index, value in enumerate(values):
            axis.text(value + 0.001, index, f"{value:.4f}", va="center", fontsize=8.5)
        axis.set_xlim(0, max(0.055, strength_matrix.max() * 1.22))
        clean_axis(axis, grid_axis="x")
    fig.tight_layout(w_pad=2.0)
    fig.savefig(FIGURE_DIR / "q2_interaction_strength_cn.png", dpi=300, bbox_inches="tight")
    plt.close(fig)

    interaction.to_csv(TABLE_DIR / "q2_interaction_strength_summary.csv", index=False)
    return interaction


def strict_internal_predictions(factory, data, target):
    truths = []
    predictions = []
    for feature in FEATURES:
        levels = sorted(data[feature].unique())
        for level in levels[1:-1]:
            test = data[feature] == level
            train = ~test
            model = factory().fit(
                data.loc[train, FEATURES].to_numpy(float),
                data.loc[train, target].to_numpy(float),
            )
            truths.extend(data.loc[test, target].to_numpy(float))
            predictions.extend(model.predict(data.loc[test, FEATURES].to_numpy(float)))
    return np.asarray(truths), np.asarray(predictions)


def fit_prediction_figure(selected, fitted, data):
    x = data[FEATURES].to_numpy(float)
    factories = model_factories()
    metric_rows = []

    hierarchy = []
    for target in TARGETS:
        truth = data[target].to_numpy(float)
        fit_prediction = fitted[target].predict(x)
        oof_prediction = repeated_oof_mean(factories[selected[target]], x, truth)
        strict_truth, strict_prediction = strict_internal_predictions(factories[selected[target]], data, target)
        scale = float(truth.max() - truth.min())

        for prediction_type, metric_truth, prediction in [
            ("train_fit", truth, fit_prediction),
            ("repeated_cv_oof", truth, oof_prediction),
            ("strict_internal_layer", strict_truth, strict_prediction),
        ]:
            error = prediction - metric_truth
            nrmse = float(np.sqrt(np.mean(error**2)) / scale)
            metric_rows.append(
                {
                    "target": target,
                    "prediction_type": prediction_type,
                    "rmse": float(np.sqrt(np.mean(error**2))),
                    "nrmse": nrmse,
                    "mae": float(np.mean(np.abs(error))),
                    "r2": float(1 - np.sum(error**2) / np.sum((metric_truth - metric_truth.mean()) ** 2)),
                    "max_abs_error": float(np.max(np.abs(error))),
                }
            )
            hierarchy.append({"target": target, "prediction_type": prediction_type, "nrmse": nrmse})

    hierarchy = pd.DataFrame(hierarchy)
    fig, axis = plt.subplots(figsize=(8.8, 3.8))
    y_positions = np.arange(len(TARGETS))
    types = [
        ("train_fit", "训练拟合", "#A7ADB5", "o"),
        ("repeated_cv_oof", "随机交叉验证", "#4F81BD", "s"),
        ("strict_internal_layer", "完整参数层留出", "#C0504D", "D"),
    ]
    for prediction_type, label, color, marker in types:
        values = [
            hierarchy.loc[
                (hierarchy["target"] == target) & (hierarchy["prediction_type"] == prediction_type),
                "nrmse",
            ].iloc[0]
            for target in TARGETS
        ]
        axis.scatter(values, y_positions, color=color, marker=marker, s=54, label=label, zorder=3)
        if prediction_type == "strict_internal_layer":
            for value, y_position in zip(values, y_positions):
                axis.text(value * 1.12, y_position, f"{value:.3g}", va="center", fontsize=8.5, color=color)
    axis.set_xscale("log")
    axis.set_yticks(y_positions, [SHORT_TARGET_LABELS[target] for target in TARGETS])
    axis.invert_yaxis()
    axis.set_xlabel("归一化均方根误差 NRMSE（对数坐标）")
    axis.axvspan(0.02, 0.07, color="#F4E4C1", alpha=0.38)
    clean_axis(axis, grid_axis="x")
    axis.legend(frameon=False, ncol=3, loc="upper center", bbox_to_anchor=(0.5, 1.13))
    fig.tight_layout()
    fig.savefig(FIGURE_DIR / "q2_prediction_hierarchy_cn.png", dpi=300, bbox_inches="tight")
    plt.close(fig)
    pd.DataFrame(metric_rows).to_csv(TABLE_DIR / "q2_fit_prediction_metrics.csv", index=False)


def single_parameter_tradeoffs(models, data):
    reference = np.array([0.20, 3.75, 6.0], dtype=float)
    target_ranges = data[TARGETS].max().to_numpy(float) - data[TARGETS].min().to_numpy(float)
    grids = {
        "pin_width_ratio": np.linspace(0.10, 0.30, 90),
        "manifold_depth_ratio": np.linspace(3.0, 4.5, 90),
        "pin_rows": np.arange(2, 11, dtype=float),
    }
    reference_prediction = np.array([models[target].predict(reference.reshape(1, -1))[0] for target in TARGETS])
    fig, axes = plt.subplots(1, 3, figsize=(11.8, 3.55))
    panel_labels = ["(a)", "(b)", "(c)"]
    for axis, feature, panel_label in zip(axes, FEATURES, panel_labels):
        values = grids[feature]
        points = np.tile(reference, (len(values), 1))
        points[:, FEATURES.index(feature)] = values
        for target_index, target in enumerate(TARGETS):
            prediction = models[target].predict(points)
            relative = (prediction - reference_prediction[target_index]) / target_ranges[target_index]
            axis.plot(
                values,
                relative,
                color=COLORS[target],
                linewidth=2.0,
                marker="o" if feature == "pin_rows" else None,
                markersize=3.6,
                label=SHORT_TARGET_LABELS[target],
            )
        axis.axhline(0, color="#777777", linestyle="--", linewidth=0.8)
        axis.axvline(reference[FEATURES.index(feature)], color="#A0A0A0", linestyle=":", linewidth=0.9)
        axis.set_xlabel(FEATURE_LABELS[feature])
        axis.set_title(f"{panel_label} 改变 {FEATURE_LABELS[feature]}")
        axis.set_ylabel("相对参考结构的归一化变化")
        clean_axis(axis)
        if feature == "pin_width_ratio":
            axis.legend(frameon=False, loc="best")
    fig.tight_layout(w_pad=2.0)
    fig.savefig(FIGURE_DIR / "q2_single_parameter_tradeoffs_cn.png", dpi=300, bbox_inches="tight")
    plt.close(fig)


def main():
    configure()
    FIGURE_DIR.mkdir(parents=True, exist_ok=True)
    TABLE_DIR.mkdir(parents=True, exist_ok=True)
    raw, data = load_data()
    _, _, selected, fitted, _ = compare_models(data)
    modeling_route_figure()
    data_exploration_figure(raw, data)
    interaction_surfaces(fitted, data)
    fit_prediction_figure(selected, fitted, data)
    single_parameter_tradeoffs(fitted, data)


if __name__ == "__main__":
    main()
