"""问题四论文图表与约束审计表：均由全量联合/情景结果直接生成。"""
from __future__ import annotations

from pathlib import Path

import matplotlib as mpl
import matplotlib.font_manager as fm
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]
SCENARIO_DIR = PROJECT_ROOT / "05_data_processed" / "q4_scenarios"
JOINT_DIR = PROJECT_ROOT / "05_data_processed" / "q4_joint"
TABLE_DIR = PROJECT_ROOT / "07_tables" / "q4_scenarios"
FIG_DIR = PROJECT_ROOT / "06_figures" / "q4_formal"
FONT = fm.FontProperties(fname=r"C:\Windows\Fonts\msyh.ttc")
FONT_BOLD = fm.FontProperties(fname=r"C:\Windows\Fonts\msyhbd.ttc")
mpl.rcParams.update({"font.family": "Microsoft YaHei", "axes.unicode_minus": False, "figure.facecolor": "white", "axes.spines.top": False, "axes.spines.right": False, "font.size": 11, "axes.labelsize": 12, "axes.titlesize": 14, "axes.labelweight": "bold", "axes.titleweight": "bold", "xtick.labelsize": 10, "ytick.labelsize": 10, "legend.fontsize": 10})


def save(fig: plt.Figure, stem: str) -> tuple[str, str]:
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    # 旧版图件可能正被论文编辑器占用；修正后结果以独立文件名发布，避免
    # 将未经修正的图重新作为证据引用。
    png, pdf = FIG_DIR / f"{stem}_corrected.png", FIG_DIR / f"{stem}_corrected.pdf"
    fig.savefig(png, dpi=900, bbox_inches="tight", facecolor="white")
    fig.savefig(pdf, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    return str(png), str(pdf)


def plot_carbon_frontier(s: pd.DataFrame) -> tuple[str, str]:
    x = s[(s.Dimension == "Carbon") & (s.Status == "Feasible")].copy().sort_values("CarbonBudget_tCO2", ascending=False)
    x["BudgetPct"] = x.CarbonBudget_tCO2 / x.CarbonBudget_tCO2.max() * 100
    ref_cost = float(x.iloc[0].NetCost_CNY)
    x["CostIncreaseWan"] = (x.NetCost_CNY - ref_cost) / 1e4
    fig, ax1 = plt.subplots(figsize=(8.7, 4.8))
    ax1.plot(x.BudgetPct, x.CostIncreaseWan, "o-", lw=1.8, color="#C44E52", label="相对100%预算的成本增加")
    ax1.set_xlabel("碳预算比例（%）", fontproperties=FONT_BOLD); ax1.set_ylabel("净运行成本增加（万元）", fontproperties=FONT_BOLD, color="#C44E52")
    ax1.tick_params(axis="y", labelcolor="#C44E52"); ax1.grid(axis="y", alpha=.25)
    ax2 = ax1.twinx(); ax2.plot(x.BudgetPct, x.Carbon_tCO2, "s--", lw=1.5, color="#3D72A4", label="实际购电碳排")
    ax2.set_ylabel("购电碳排（tCO2）", fontproperties=FONT_BOLD, color="#3D72A4"); ax2.tick_params(axis="y", labelcolor="#3D72A4")
    for row in x.itertuples(): ax1.annotate(f"{row.CostIncreaseWan:.1f}", (row.BudgetPct, row.CostIncreaseWan), xytext=(0, 7), textcoords="offset points", ha="center", fontsize=8)
    ax1.axvline(50, color="#6B7280", ls=":", lw=1); ax1.text(50, max(x.CostIncreaseWan)*.72, "50%：全系统 ε-LP 不可行", rotation=90, va="center", ha="right", fontproperties=FONT, fontsize=8)
    ax1.set_title("受压新能源情景下的碳预算—成本前沿", fontproperties=FONT_BOLD, fontsize=15, pad=10)
    h1,l1=ax1.get_legend_handles_labels(); h2,l2=ax2.get_legend_handles_labels(); ax1.legend(h1+h2,l1+l2,frameon=False,prop=FONT,loc="upper left")
    ax1.text(0, -0.22, "说明：新能源时序波动放大 1.5 倍且各区域新能源总量保持不变；80%、60%点由全系统直接 ε-约束 LP 求得。", transform=ax1.transAxes, fontproperties=FONT, fontsize=8)
    return save(fig, "q4_carbon_epsilon_frontier")


def plot_scenario_response(s: pd.DataFrame) -> tuple[str, str]:
    wanted = ["official_reference", "price_widened_tou", "renewable_low_variability", "renewable_high_variability"]
    d = s.set_index("Scenario").loc[wanted].reset_index()
    labels = ["官方", "峰谷价差放大", "新能源低波动", "新能源高波动"]
    fig, axes = plt.subplots(1, 3, figsize=(13.6, 4.6))
    values = [d.Carbon_tCO2/1000, d.SystemSynchronousNetPurchasePeak_MW, d.SumRegionalNetPurchaseVariation_MWh/1000]
    titles = ["购电碳排", "系统同步净购电峰值", "区域净购电总波动"]
    units = ["千 tCO2", "MW", "千 MWh"]
    colors = ["#5B8FF9", "#E8684A", "#5AD8A6", "#9270CA"]
    for ax, val, title, unit in zip(axes, values, titles, units):
        ax.bar(range(len(d)), val, color=colors, width=.62)
        ax.set_xticks(range(len(d)), labels, rotation=18, ha="right", fontproperties=FONT)
        ax.set_title(title, fontproperties=FONT_BOLD, fontsize=12); ax.set_ylabel(unit, fontproperties=FONT_BOLD); ax.grid(axis="y", alpha=.25)
        for i, v in enumerate(val): ax.text(i, v, f"{v:.2f}", ha="center", va="bottom", fontsize=10, fontweight="bold")
    fig.suptitle("不同价格与新能源时序下的系统响应", fontproperties=FONT_BOLD, fontsize=16, y=1.03)
    return save(fig, "q4_price_renewable_scenario_response")


def plot_typical_region_window() -> tuple[tuple[str, str], pd.DataFrame]:
    ledger = pd.read_csv(SCENARIO_DIR / "renewable_high_variability_energy_ledger.csv")
    ledger["Carbon"] = ledger.GridPurchase_MW * ledger.CarbonIntensity_tCO2_per_MWh
    region = ledger.groupby("Region").Carbon.sum().idxmax()
    g = ledger[ledger.Region.eq(region)].sort_values("Hour").copy()
    rolling = g.GridPurchase_MW.rolling(48, min_periods=48).sum(); end = int(g.loc[rolling.idxmax(), "Hour"]); start = end-47
    w = g[g.Hour.between(start, end)].copy()
    fig, axes = plt.subplots(3, 1, figsize=(12.0, 8.2), sharex=True)
    t=w.Hour.to_numpy(); axes[0].plot(t,w.Total_Load_MW,color="#1F2937",lw=1.35,label="设施负荷"); axes[0].plot(t,w.AvailableRenewable_MW,color="#529B66",lw=1.35,label="可用新能源"); axes[0].plot(t,w.GridPurchase_MW,color="#C44E52",lw=1.2,label="购电")
    axes[1].bar(t,w.ChargePower_MW,width=.9,color="#3D72A4",label="充电"); axes[1].bar(t,-w.DischargePower_MW,width=.9,color="#E8684A",label="放电"); axes[1].plot(t,w.GridSell_MW,color="#8D5EAF",lw=1.1,label="绿电外送")
    axes[2].plot(t,w.SOC_MWh,color="#2B6CB0",lw=1.5,label="SOC"); initial=float(w.SOC_MWh.iloc[0]); axes[2].axhline(initial,color="#6B7280",ls="--",lw=1,label="窗口起点SOC")
    for ax, ylabel in zip(axes,["功率（MW）","功率（MW）","电量（MWh）"]):
        ax.set_ylabel(ylabel,fontproperties=FONT_BOLD); ax.grid(axis="y",alpha=.25); ax.legend(frameon=False,prop=FONT,loc="upper right",ncol=3)
    axes[-1].set_xlabel("小时 t",fontproperties=FONT_BOLD)
    fig.suptitle(f"高新能源波动情景下 {region} 的典型受压窗口（t={start}–{end}）",fontproperties=FONT_BOLD,fontsize=16,y=1.01)
    return save(fig,"q4_typical_region_compute_storage_power_window"), w


def task_adjustment_table() -> pd.DataFrame:
    base = pd.read_csv(JOINT_DIR / "q4_joint_schedule.csv").set_index("TaskID")
    rows=[]
    for scenario in ["price_widened_tou", "renewable_high_variability"]:
        cur=pd.read_csv(SCENARIO_DIR / f"{scenario}_task_schedule.csv").set_index("TaskID")
        x=cur.join(base[["ExecuteRegion","StartHour","WaitHour"]],lsuffix="_new",rsuffix="_base")
        x["RegionChanged"]=x.ExecuteRegion_new.ne(x.ExecuteRegion_base); x["StartChanged"]=x.StartHour_new.ne(x.StartHour_base)
        for typ,g in x.groupby("TaskType"):
            rows.append({"Scenario":scenario,"TaskType":typ,"RegionChangedTasks":int(g.RegionChanged.sum()),"StartChangedTasks":int(g.StartChanged.sum()),"AnyChangedTasks":int((g.RegionChanged|g.StartChanged).sum()),"MeanWaitChange_min":float(((g.WaitHour_new-g.WaitHour_base)*60).mean())})
    return pd.DataFrame(rows)


def plot_task_adjustment(t: pd.DataFrame) -> tuple[str, str]:
    order=["AITraining","BatchInference","RealTimeInference"]; labels=["训练任务","批量推理","实时推理"]
    region = t.pivot(index="TaskType", columns="Scenario", values="RegionChangedTasks").reindex(order, fill_value=0)
    start = t.pivot(index="TaskType", columns="Scenario", values="StartChangedTasks").reindex(order, fill_value=0)
    fig,axes=plt.subplots(1,2,figsize=(10.6,4.6)); x=np.arange(3); width=.34
    for j,(scenario,color,label) in enumerate([("price_widened_tou","#3D72A4","峰谷价差放大"),("renewable_high_variability","#E8684A","新能源高波动")]):
        axes[0].bar(x+(j-.5)*width,region[scenario].to_numpy(),width,color=color,label=label); axes[1].bar(x+(j-.5)*width,start[scenario].to_numpy(),width,color=color,label=label)
    for ax,title in zip(axes,["执行区域改变的任务数","开工时段改变的任务数"]):
        ax.set_xticks(x,labels,fontproperties=FONT_BOLD); ax.set_title(title,fontproperties=FONT_BOLD,fontsize=12); ax.set_ylabel("任务数",fontproperties=FONT_BOLD); ax.grid(axis="y",alpha=.25); ax.legend(frameon=False,prop=FONT)
    fig.suptitle("敏感情景下通过精确能源复核的任务侧调整",fontproperties=FONT_BOLD,fontsize=16,y=1.03)
    return save(fig,"q4_task_strategy_adjustments")


def constraint_audit(s: pd.DataFrame) -> pd.DataFrame:
    rows=[]
    for item in s[s.Status.eq("Feasible")].itertuples(index=False):
        ep=SCENARIO_DIR / f"{item.Scenario}_energy_ledger.csv"; sp=SCENARIO_DIR / f"{item.Scenario}_task_schedule.csv"
        if not ep.exists() or not sp.exists(): continue
        e=pd.read_csv(ep); q=pd.read_csv(sp)
        bal=e.GridPurchase_MW+e.UsedRenewable_MW+e.DischargePower_MW-e.Total_Load_MW-e.GridCharge_MW
        ren=e.AvailableRenewable_MW-e.UsedRenewable_MW-e.RenewableCharge_MW-e.GridSell_MW-e.Curtailment_MW
        terminal=e[e.Hour.eq(2406)].groupby("Region").SOC_MWh.last()
        buy_sell_overlap=np.minimum(e.GridPurchase_MW,e.GridSell_MW)
        rows.append({"Scenario":item.Scenario,"MaxLatencyViolation_ms":float((q.Latency_ms-q.MaxLatency_ms).max()),"MaxFinishViolation_h":float((q.FinishHour-q.LatestFinishHour).max()),"RealTimeStartViolation_h":float((q.loc[q.TaskType.eq("RealTimeInference"),"StartHour"]-q.loc[q.TaskType.eq("RealTimeInference"),"ArrivalHour"]).max()),"MaxEnergyResidual_MW":float(np.abs(bal).max()),"MaxRenewableResidual_MW":float(np.abs(ren).max()),"MaxSimChargeDischarge_MW":float(np.minimum(e.ChargePower_MW,e.DischargePower_MW).max()),"MaxSimGridPurchaseSell_MW":float(buy_sell_overlap.max()),"SimGridPurchaseSell_MWh":float(buy_sell_overlap.sum()),"MinTerminalSOC_MWh":float(terminal.min())})
    return pd.DataFrame(rows)


def main() -> None:
    TABLE_DIR.mkdir(parents=True,exist_ok=True); FIG_DIR.mkdir(parents=True,exist_ok=True)
    s=pd.read_csv(TABLE_DIR / "q4_scenario_comparison.csv")
    f1=plot_carbon_frontier(s); f2=plot_scenario_response(s); f3,window=plot_typical_region_window(); adjustment=task_adjustment_table(); f4=plot_task_adjustment(adjustment); audit=constraint_audit(s)
    adjustment.to_csv(TABLE_DIR / "q4_task_adjustment_summary.csv",index=False,encoding="utf-8-sig"); audit.to_csv(TABLE_DIR / "q4_scenario_constraint_audit.csv",index=False,encoding="utf-8-sig"); window.to_csv(TABLE_DIR / "q4_typical_region_window.csv",index=False,encoding="utf-8-sig")
    evidence=pd.DataFrame([
        {"Figure":"图6-1","File":f1[0],"Purpose":"展示受压新能源下碳预算的成本代价与不可行边界","SupportedConclusion":"碳预算收紧存在连续成本代价，50%预算越过当前可行域","PaperLocation":"6.4.1碳预算前沿","EvidenceRole":"权衡与可行域","Risk":"仅适用于1.5倍新能源波动受压情景"},
        {"Figure":"图6-2","File":f2[0],"Purpose":"比较价格与新能源时序变化的系统响应","SupportedConclusion":"高新能源波动显著抬升碳排、峰值和净购电波动","PaperLocation":"6.4.2情景分析","EvidenceRole":"稳健性","Risk":"不同电价机制的绝对成本不可直接横向比较"},
        {"Figure":"图6-3","File":f3[0],"Purpose":"展示典型区域受压窗口的算—储—电协同","SupportedConclusion":"新能源不足窗口由储能与购电共同补足负荷","PaperLocation":"6.4.2机制解释","EvidenceRole":"机理","Risk":"典型窗口不能替代全周期指标"},
        {"Figure":"图6-4","File":f4[0],"Purpose":"展示敏感情景下被实际重排的任务类型","SupportedConclusion":"仅部分弹性任务发生区域/时段调整，实时任务不移时","PaperLocation":"6.4.2策略变化","EvidenceRole":"策略","Risk":"限于小批次精确复核的近似算法"},
    ])
    evidence.to_csv(TABLE_DIR / "q4_figure_table_evidence_map.csv",index=False,encoding="utf-8-sig")
    print(evidence.to_string(index=False)); print(audit.to_string(index=False))


if __name__ == "__main__": main()
