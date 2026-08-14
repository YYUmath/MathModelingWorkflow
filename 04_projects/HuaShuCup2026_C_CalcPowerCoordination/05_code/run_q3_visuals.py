"""问题三正式图表：策略权衡、储能运行窗口与全周期 SOC。"""

from __future__ import annotations

from pathlib import Path

import matplotlib as mpl
import matplotlib.font_manager as fm
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]
TABLE_DIR = PROJECT_ROOT / "07_tables" / "q3_formal"
DATA_DIR = PROJECT_ROOT / "05_data_processed" / "q3_formal"
FIG_DIR = PROJECT_ROOT / "06_figures" / "q3_formal"
FONT = fm.FontProperties(fname=r"C:\Windows\Fonts\msyh.ttc")
FONT_BOLD = fm.FontProperties(fname=r"C:\Windows\Fonts\msyhbd.ttc")
mpl.rcParams.update({
    "font.family": "Microsoft YaHei", "axes.unicode_minus": False, "figure.facecolor": "white",
    "axes.spines.top": False, "axes.spines.right": False, "font.size": 11,
    "axes.labelsize": 12, "axes.titlesize": 14, "axes.labelweight": "bold",
    "axes.titleweight": "bold", "xtick.labelsize": 10, "ytick.labelsize": 10,
    "legend.fontsize": 10,
})


def save(fig: plt.Figure, stem: str) -> list[str]:
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    png = FIG_DIR / f"{stem}.png"
    pdf = FIG_DIR / f"{stem}.pdf"
    fig.savefig(png, dpi=900, bbox_inches="tight", facecolor="white")
    fig.savefig(pdf, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    return [str(png), str(pdf)]


def plot_tradeoff(payoff: pd.DataFrame) -> list[str]:
    metrics = ["Cost_CNY", "Carbon_tCO2", "SumRegionalPeak_MW", "SumRegionalVariation_MWh"]
    labels = ["净运行成本", "购电碳排", "六区域峰值正向净购电之和", "区域净购电总波动"]
    policy_labels = {"cost": "成本最优", "carbon": "碳排最优", "peak": "削峰最优", "volatility": "平滑最优", "balanced": "平衡方案"}
    score = payoff.set_index("Policy")[metrics].copy()
    for col in metrics:
        spread = score[col].max() - score[col].min()
        score[col] = 0.0 if spread <= 1e-8 else (score[col] - score[col].min()) / spread
    score = score.loc[["cost", "carbon", "peak", "volatility", "balanced"]]
    fig, ax = plt.subplots(figsize=(10.4, 5.4))
    im = ax.imshow(score.to_numpy(), cmap="YlGnBu", vmin=0, vmax=1, aspect="auto")
    for i in range(score.shape[0]):
        for j in range(score.shape[1]):
            ax.text(j, i, f"{score.iloc[i, j]:.2f}", ha="center", va="center",
                    color="white" if score.iloc[i, j] > 0.55 else "#1f2937", fontsize=12, fontweight="bold")
    ax.set_xticks(range(len(labels)), labels, fontproperties=FONT_BOLD)
    ax.set_yticks(range(len(score.index)), [policy_labels[x] for x in score.index], fontproperties=FONT_BOLD)
    ax.set_title("问题三五类可行储能策略的归一化目标损失（越小越优）", fontproperties=FONT_BOLD, fontsize=15, pad=10)
    cb = fig.colorbar(im, ax=ax, fraction=0.038, pad=0.02)
    cb.set_label("在五类策略中的相对损失", fontproperties=FONT_BOLD)
    ax.text(0, -0.22, "说明：以四个单目标策略构成收益矩阵；平衡方案采用各目标跨度倒数加权，原始基线因终端 SOC 不可行，未参与归一化。",
            transform=ax.transAxes, fontproperties=FONT, fontsize=8)
    return save(fig, "q3_policy_tradeoff_heatmap")


def choose_window(solution: pd.DataFrame, length: int = 72) -> tuple[int, int]:
    x = solution.loc[solution.Region.isin(["RegionD", "RegionE", "RegionF"])].copy()
    x["Throughput"] = x["ChargePower_MW"] + x["DischargePower_MW"]
    hourly = x.groupby("Hour", as_index=True)["Throughput"].sum().reindex(range(2407), fill_value=0.0)
    rolling = hourly.rolling(length, min_periods=length).sum()
    end = int(rolling.idxmax())
    return end - length + 1, end


def plot_storage_window(solution: pd.DataFrame) -> tuple[list[str], pd.DataFrame]:
    start, end = choose_window(solution)
    sub = solution.loc[(solution.Hour >= start) & (solution.Hour <= end) & solution.Region.isin(["RegionD", "RegionE", "RegionF"])].copy()
    fig, axes = plt.subplots(3, 3, figsize=(14.8, 8.4), sharex=True)
    colors = {"load": "#1F2937", "renew": "#529B66", "charge": "#3D72A4", "discharge": "#D46842", "sell": "#8D5EAF", "soc": "#2B6CB0"}
    init = {"RegionD": 405.0, "RegionE": 370.0, "RegionF": 382.5}
    for col, region in enumerate(["RegionD", "RegionE", "RegionF"]):
        g = sub.loc[sub.Region.eq(region)].sort_values("Hour")
        t = g.Hour.to_numpy()
        axes[0, col].plot(t, g.Q3_Facility_Load_MW, color=colors["load"], lw=1.4, label="固定设施负荷")
        axes[0, col].plot(t, g.AvailableRenewable_MW, color=colors["renew"], lw=1.4, label="可用新能源")
        axes[0, col].set_title(region, fontproperties=FONT_BOLD, fontsize=12)
        axes[1, col].bar(t, g.ChargePower_MW, width=0.9, color=colors["charge"], label="充电")
        axes[1, col].bar(t, -g.DischargePower_MW, width=0.9, color=colors["discharge"], label="放电")
        axes[1, col].plot(t, g.GridSell_MW, color=colors["sell"], lw=1.0, label="绿电外送")
        axes[2, col].plot(t, g.SOC_MWh, color=colors["soc"], lw=1.4, label="SOC")
        axes[2, col].axhline(init[region], color="#6B7280", lw=1, ls="--", label="初始SOC")
        for row in range(3):
            axes[row, col].grid(axis="y", alpha=0.25)
        axes[2, col].set_xlabel("小时 t", fontproperties=FONT_BOLD)
    axes[0, 0].set_ylabel("功率（MW）", fontproperties=FONT_BOLD)
    axes[1, 0].set_ylabel("功率（MW）", fontproperties=FONT_BOLD)
    axes[2, 0].set_ylabel("电量（MWh）", fontproperties=FONT_BOLD)
    handles, labels = axes[0, 0].get_legend_handles_labels()
    axes[0, 2].legend(handles, labels, frameon=False, prop=FONT, loc="upper right")
    handles, labels = axes[1, 0].get_legend_handles_labels()
    axes[1, 2].legend(handles, labels, frameon=False, prop=FONT, loc="upper right")
    handles, labels = axes[2, 0].get_legend_handles_labels()
    axes[2, 2].legend(handles, labels, frameon=False, prop=FONT, loc="upper right")
    fig.suptitle(f"典型储能运行窗口（t={start}--{end}）：绿电富余下的充放电与外送协同", fontproperties=FONT_BOLD, fontsize=16, y=1.01)
    return save(fig, "q3_typical_storage_operation_window"), sub


def plot_soc_horizon(solution: pd.DataFrame) -> list[str]:
    cap = {"RegionD": 900, "RegionE": 820, "RegionF": 850}
    initial = {"RegionD": 405, "RegionE": 370, "RegionF": 382.5}
    colors = {"RegionD": "#E45756", "RegionE": "#72B7B2", "RegionF": "#B279A2"}
    fig, axes = plt.subplots(3, 1, figsize=(11.8, 8.2), sharex=True)
    for ax, region in zip(axes, ["RegionD", "RegionE", "RegionF"]):
        g = solution.loc[solution.Region.eq(region)].sort_values("Hour")
        ax.plot(g.Hour, g.SOC_MWh / cap[region] * 100, lw=0.9, color=colors[region], label=f"{region} SOC")
        ax.axhline(initial[region] / cap[region] * 100, color="#6B7280", lw=1, ls="--", label="初始 SOC")
        ax.axhline(g.SOC_MWh.min() / cap[region] * 100, color="#9CA3AF", lw=0.8, ls=":", label="运行期最小 SOC")
        ax.set_ylabel("SOC / 容量（%）", fontproperties=FONT_BOLD)
        ax.set_title(region, loc="left", fontproperties=FONT_BOLD, fontsize=12)
        ax.grid(axis="y", alpha=0.25)
        ax.legend(frameon=False, prop=FONT, loc="upper right", ncol=3)
    axes[-1].set_xlabel("小时 t", fontproperties=FONT_BOLD)
    fig.suptitle("平衡方案下 D--F 调节区域的全周期 SOC 轨迹", fontproperties=FONT_BOLD, fontsize=16, y=0.99)
    axes[-1].text(0.0, -0.48, "A--C 区域全周期均由可再生能源直供、SOC 保持初始值；六个区域 t=2406 的终端 SOC 可行性见表3-3。",
            transform=axes[-1].transAxes, fontproperties=FONT, fontsize=8)
    return save(fig, "q3_soc_full_horizon")


def main() -> None:
    payoff = pd.read_csv(TABLE_DIR / "q3_policy_payoff_table.csv")
    solution = pd.read_csv(DATA_DIR / "q3_balanced_dispatch.csv")
    files1 = plot_tradeoff(payoff)
    files2, window = plot_storage_window(solution)
    files3 = plot_soc_horizon(solution)
    window.to_csv(TABLE_DIR / "q3_typical_storage_operation_window.csv", index=False, encoding="utf-8-sig")
    evidence = pd.DataFrame([
        {"Figure": "图3-1", "File": files1[0], "Purpose": "比较五类可行策略的目标权衡", "SupportedConclusion": "平衡方案以极小净收益让渡换取显著降低的净购电波动", "PaperLocation": "问题三结果分析", "EvidenceRole": "策略选择", "Risk": "原始基线终端SOC不可行，不能参与归一化"},
        {"Figure": "图3-2", "File": files2[0], "Purpose": "展示D--F区典型窗口的储能运行机制", "SupportedConclusion": "储能在绿电富余时充电，在可再生相对不足时放电，并受售电上限约束", "PaperLocation": "问题三策略解释", "EvidenceRole": "机理", "Risk": "窗口按吞吐量最大原则选择，不能替代全周期指标"},
        {"Figure": "图3-3", "File": files3[0], "Purpose": "展示全周期SOC及终端回补", "SupportedConclusion": "六区SOC均满足上下界与终端回补约束，主要调节发生在D--F", "PaperLocation": "问题三可行性验证", "EvidenceRole": "约束审计", "Risk": "SOC曲线需与约束审计表共同引用"},
    ])
    evidence.to_csv(TABLE_DIR / "q3_figure_table_evidence_map.csv", index=False, encoding="utf-8-sig")
    print(evidence.to_string(index=False))


if __name__ == "__main__":
    main()
