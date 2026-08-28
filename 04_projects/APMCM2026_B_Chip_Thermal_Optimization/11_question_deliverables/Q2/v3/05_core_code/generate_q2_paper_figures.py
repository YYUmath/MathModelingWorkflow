from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


PROJECT = Path(__file__).resolve().parents[1]
TABLE_DIR = PROJECT / "07_tables"
FIGURE_DIR = PROJECT / "06_figures"

TARGET_LABELS = {
    "thermal_resistance": "无量纲热阻",
    "pressure_drop": "无量纲压降",
    "temperature_nonuniformity": "无量纲温度非均匀性",
}
FEATURE_LABELS = {
    "pin_width_ratio": "针肋宽度比 $a$",
    "manifold_depth_ratio": "歧管深高比 $b$",
    "pin_rows": "针肋排数 $n$",
}


def configure():
    plt.rcParams["font.sans-serif"] = ["Microsoft YaHei", "SimHei", "Arial Unicode MS"]
    plt.rcParams["axes.unicode_minus"] = False
    plt.rcParams["axes.edgecolor"] = "#333333"
    plt.rcParams["axes.linewidth"] = 0.8
    plt.rcParams["grid.color"] = "#D8DDE3"
    plt.rcParams["grid.linewidth"] = 0.6


def validation_figure():
    data = pd.read_csv(TABLE_DIR / "q2_selected_model_validation_summary.csv")
    order = ["thermal_resistance", "pressure_drop", "temperature_nonuniformity"]
    data = data.set_index("target").loc[order].reset_index()
    x = np.arange(len(data))

    fig, axis = plt.subplots(figsize=(7.2, 3.8))
    axis.bar(x - 0.18, data["cv_nrmse"], 0.36, color="#3B6EA8", label="重复五折交叉验证")
    axis.bar(x + 0.18, data["leave_layer_nrmse"], 0.36, color="#D98C3F", label="留整层验证")
    axis.set_yscale("log")
    axis.set_xticks(x, ["热阻", "压降", "温度非均匀性"])
    axis.set_ylabel("归一化均方根误差")
    axis.grid(axis="y", alpha=0.8)
    axis.legend(frameon=False, ncol=2, loc="upper left")
    axis.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(FIGURE_DIR / "q2_model_validation_cn.png", dpi=240, bbox_inches="tight")
    plt.close(fig)


def response_figure():
    effects = pd.read_csv(TABLE_DIR / "stage10_q2_response_surface_effects.csv")
    features = ["pin_width_ratio", "manifold_depth_ratio", "pin_rows"]
    targets = ["thermal_resistance", "pressure_drop", "temperature_nonuniformity"]
    colors = ["#2F6690", "#B5653A", "#557A46"]

    fig, axes = plt.subplots(3, 3, figsize=(12, 9))
    for row, feature in enumerate(features):
        for col, target in enumerate(targets):
            axis = axes[row, col]
            group = effects[(effects["feature"] == feature) & (effects["target"] == target)].sort_values(
                "feature_value"
            )
            marker = "o" if feature == "pin_rows" else None
            axis.plot(
                group["feature_value"],
                group["prediction"],
                color=colors[col],
                linewidth=1.8,
                marker=marker,
                markersize=3.5,
            )
            axis.set_title(f"{FEATURE_LABELS[feature]} → {TARGET_LABELS[target]}", fontsize=10)
            axis.grid(alpha=0.75)
            axis.spines[["top", "right"]].set_visible(False)
            if feature == "pin_rows":
                axis.set_xticks(np.arange(2, 11, 2))
    fig.suptitle("参考结构 $(a,b,n)=(0.20,3.75,6)$ 处的单参数响应切片", fontsize=13, y=0.995)
    fig.tight_layout()
    fig.savefig(FIGURE_DIR / "q2_response_slices_cn.png", dpi=240, bbox_inches="tight")
    plt.close(fig)


def main():
    configure()
    FIGURE_DIR.mkdir(parents=True, exist_ok=True)
    validation_figure()
    response_figure()


if __name__ == "__main__":
    main()
