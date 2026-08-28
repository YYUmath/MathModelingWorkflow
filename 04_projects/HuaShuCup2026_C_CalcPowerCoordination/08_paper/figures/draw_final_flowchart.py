from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch


OUT = Path(__file__).parent


plt.rcParams.update({
    "font.family": ["Microsoft YaHei", "SimHei", "DejaVu Sans"],
    "axes.unicode_minus": False,
})


def node(ax, xy, width, height, text, face, edge, fontsize=10.5):
    box = FancyBboxPatch(
        xy, width, height, boxstyle="round,pad=0.015,rounding_size=0.018",
        fc=face, ec=edge, lw=1.4,
    )
    ax.add_patch(box)
    ax.text(xy[0] + width / 2, xy[1] + height / 2, text, ha="center", va="center",
            fontsize=fontsize, linespacing=1.35, color="#1F2937")


def arrow(ax, start, end, label="", color="#4B5563", label_offset=(0, 0)):
    ax.annotate("", xy=end, xytext=start,
                arrowprops=dict(arrowstyle="-|>", lw=1.25, color=color,
                                connectionstyle="arc3,rad=0"))
    if label:
        mx, my = (start[0] + end[0]) / 2 + label_offset[0], (start[1] + end[1]) / 2 + label_offset[1]
        ax.text(mx, my, label, ha="center", va="center", fontsize=8.2,
                color="#374151", bbox=dict(fc="white", ec="none", pad=0.5))


def main():
    fig, ax = plt.subplots(figsize=(12.2, 4.8))
    ax.set_xlim(0, 12.2)
    ax.set_ylim(0, 5.2)
    ax.axis("off")

    node(ax, (0.20, 2.25), 1.55, 0.70,
         "赛题附件数据\n任务、资源与逐时能源参数", "#F3F4F6", "#6B7280")
    node(ax, (2.35, 3.65), 2.15, 0.88,
         "问题一：预测与基础调度\nXGBoost + 两阶段列表调度\nMWAPE=28.53%，2406 h 结清", "#DBEAFE", "#2563EB", 9.6)
    node(ax, (2.35, 2.05), 2.15, 0.88,
         "问题二：碳感知任务调度\nGridCharge 剥离 + ε-约束/LNS\n碳排下降 8.92%", "#DBEAFE", "#2563EB", 9.6)
    node(ax, (2.35, 0.45), 2.15, 0.88,
         "问题三：储能协同优化\n全周期 LP + 锚点平衡\n平衡方案波动 111.65 MWh", "#DBEAFE", "#2563EB", 9.6)
    node(ax, (5.55, 2.05), 2.30, 0.90,
         "问题四：算—储—电联合协调\n任务候选搜索 + 能源侧 LP 精确复核", "#FEF3C7", "#D97706", 10)
    node(ax, (8.80, 2.05), 2.35, 0.90,
         "情景与稳健性复核\n小规模验证、碳预算、新能源扰动\n60% 可行；50% 不可行", "#DCFCE7", "#16A34A", 9.6)
    node(ax, (8.80, 0.45), 2.35, 0.75,
         "协同调度策略\n弹性任务向低碳时空迁移；\n储能跨时段缓冲", "#EDE9FE", "#7C3AED", 10)

    arrow(ax, (1.75, 2.75), (2.35, 4.08))
    arrow(ax, (1.75, 2.60), (2.35, 2.49), "任务与电力参数", label_offset=(0.0, 0.20))
    arrow(ax, (1.75, 2.42), (2.35, 0.88), "储能与逐时能源参数", label_offset=(0.12, -0.18))
    arrow(ax, (3.43, 3.65), (3.43, 2.93), "SLA、可行域与容量规则", "#2563EB", (0.42, 0))
    arrow(ax, (4.50, 2.49), (5.55, 2.49), "弹性任务候选、设施负荷变化", "#2563EB", (0, 0.22))
    arrow(ax, (4.50, 0.88), (5.55, 2.23), "SOC 递推与能源 LP", "#2563EB", (0.12, -0.12))
    arrow(ax, (7.85, 2.49), (8.80, 2.49), "基准方案重算", "#D97706", (0, 0.22))
    arrow(ax, (9.98, 2.05), (9.98, 1.20), "可行边界与机制证据", "#16A34A", (0.68, 0))

    fig.tight_layout(pad=0.25)
    fig.savefig(OUT / "final-flow.png", dpi=360, bbox_inches="tight")
    fig.savefig(OUT / "final-flow.pdf", bbox_inches="tight")


if __name__ == "__main__":
    main()
