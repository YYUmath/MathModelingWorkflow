from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch
import pandas as pd


PROJECT = Path(__file__).resolve().parents[1]
FIGURE_DIR = PROJECT / "06_figures"
TABLE_DIR = PROJECT / "07_tables"


def box(axis, x, y, width, height, text, color):
    patch = FancyBboxPatch(
        (x, y),
        width,
        height,
        boxstyle="round,pad=0.02",
        facecolor=color,
        edgecolor="#333333",
        linewidth=1.2,
    )
    axis.add_patch(patch)
    axis.text(x + width / 2, y + height / 2, text, ha="center", va="center", fontsize=10)


def arrow(axis, start, end):
    axis.add_patch(FancyArrowPatch(start, end, arrowstyle="-|>", mutation_scale=14, color="#555555"))


def main():
    FIGURE_DIR.mkdir(parents=True, exist_ok=True)
    TABLE_DIR.mkdir(parents=True, exist_ok=True)
    plt.rcParams["font.sans-serif"] = ["Microsoft YaHei", "SimHei", "Arial Unicode MS"]
    plt.rcParams["axes.unicode_minus"] = False

    fig, axis = plt.subplots(figsize=(14, 7))
    axis.set_xlim(0, 14)
    axis.set_ylim(0, 7)
    axis.axis("off")
    box(axis, 0.2, 2.35, 1.9, 2.0, "结构参数\n$a, b, n$", "#DCEAF7")
    box(axis, 2.8, 4.65, 2.7, 1.1, "针肋区等效几何\n$\\varepsilon, A_f, A_{ht}, D_h$", "#E7F3E7")
    box(axis, 2.8, 2.95, 2.7, 1.1, "歧管等效几何\n$A_m, D_{h,m}$", "#E7F3E7")
    box(axis, 2.8, 1.25, 2.7, 1.1, "针肋阵列量\n$N_p, K_p$", "#E7F3E7")
    box(axis, 6.2, 4.65, 2.7, 1.1, "流动状态\n$u_p,u_m,Re_p,Re_m$", "#FFF2CC")
    box(axis, 6.2, 2.95, 2.7, 1.1, "阻力与流量分配\n$\\Delta p_m,\\Delta p_c,\\Delta p_p,M_q$", "#FFF2CC")
    box(axis, 6.2, 1.25, 2.7, 1.1, "换热状态\n$Nu,\\bar h,\\eta_q,h_{eff}$", "#FFF2CC")
    box(axis, 9.6, 4.65, 2.1, 1.1, "热阻模型\n$R_{th}$", "#FCE5CD")
    box(axis, 9.6, 2.95, 2.1, 1.1, "压降模型\n$\\Delta p$", "#FCE5CD")
    box(axis, 9.6, 1.25, 2.1, 1.1, "非均匀性模型\n$U_{phy}$", "#FCE5CD")
    box(axis, 12.35, 4.65, 1.4, 1.1, "$R^*$", "#F4CCCC")
    box(axis, 12.35, 2.95, 1.4, 1.1, "$\\Delta p^*$", "#F4CCCC")
    box(axis, 12.35, 1.25, 1.4, 1.1, "$U^*$", "#F4CCCC")
    for y in (5.2, 3.5, 1.8):
        arrow(axis, (2.1, 3.35), (2.8, y))
        arrow(axis, (5.5, y), (6.2, y))
        arrow(axis, (8.9, y), (9.6, y))
        arrow(axis, (11.7, y), (12.35, y))
    arrow(axis, (8.9, 3.5), (9.6, 5.0))
    arrow(axis, (8.9, 3.5), (9.6, 1.9))
    axis.set_title("问题一：结构参数—状态量—性能指标闭合降阶物理模型", fontsize=15)
    fig.tight_layout()
    fig.savefig(FIGURE_DIR / "q1_mechanism_pathway.png", dpi=220)
    plt.close(fig)

    rows = [
        ["pin width ratio a", "wet area and solid conduction section increase", "flow area decreases and local obstruction increases", "usually increases", "not strictly monotonic", "not strictly monotonic"],
        ["manifold depth ratio b", "mainly changes heat transfer indirectly through flow distribution", "manifold velocity decreases and hydraulic diameter increases", "manifold-section loss tends to decrease; total direction conditional", "direction conditional", "may improve if branch flow distribution improves"],
        ["integer pin rows n", "total wet area and repeated boundary-layer disturbance increase", "accumulated local resistance increases", "usually increases", "may decrease but can have an optimum", "may have an optimum"],
    ]
    pd.DataFrame(
        rows,
        columns=[
            "parameter",
            "heat_transfer_path",
            "flow_path",
            "pressure_drop_mechanism",
            "thermal_resistance_mechanism",
            "nonuniformity_mechanism",
        ],
    ).to_csv(TABLE_DIR / "q1_mechanism_direction_table.csv", index=False)


if __name__ == "__main__":
    main()
