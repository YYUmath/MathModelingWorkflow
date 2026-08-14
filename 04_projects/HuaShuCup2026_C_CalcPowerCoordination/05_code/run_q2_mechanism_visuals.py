"""问题二机制可视化：负荷时空重分布、RegionD 典型窗口和任务迁移矩阵。"""

from __future__ import annotations

import argparse
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.font_manager as fm
import matplotlib.pyplot as plt
from matplotlib.colors import TwoSlopeNorm
import numpy as np
import pandas as pd

from q2_carbon_scheduler import HORIZON, build_context
from run_q1_feasibility import DEFAULT_DATA_DIR, PROJECT_ROOT, read_inputs


FORMAL_LEDGER = PROJECT_ROOT / "05_data_processed" / "q2_formal" / "q2_region_hour_energy_ledger.csv"
REVISED_LEDGER = PROJECT_ROOT / "05_data_processed" / "q2_formal_epsilon_revised_20260808" / "q2_region_hour_energy_ledger.csv"
LEDGER = max((path for path in (FORMAL_LEDGER, REVISED_LEDGER) if path.exists()), key=lambda path: path.stat().st_mtime, default=FORMAL_LEDGER)
SCHEDULE = PROJECT_ROOT / "05_data_processed" / "q2_full_heuristic" / "q2_full_heuristic_schedule.csv"
FIGURE_DIR = PROJECT_ROOT / "06_figures" / "q2_mechanism"
TABLE_DIR = PROJECT_ROOT / "07_tables" / "q2_mechanism"
CHINESE_FONT = fm.FontProperties(fname=r"C:\Windows\Fonts\msyh.ttc")
CHINESE_FONT_BOLD = fm.FontProperties(fname=r"C:\Windows\Fonts\msyhbd.ttc")


def configure_plotting() -> None:
    plt.rcParams.update({
        "font.family": "Microsoft YaHei", "axes.unicode_minus": False,
        "figure.dpi": 200, "savefig.dpi": 900, "axes.spines.top": False,
        "axes.spines.right": False, "font.size": 11, "axes.labelsize": 12,
        "axes.titlesize": 14, "axes.labelweight": "bold", "axes.titleweight": "bold",
        "xtick.labelsize": 10, "ytick.labelsize": 10, "legend.fontsize": 10,
    })


def save_figure(fig: plt.Figure, png_path: Path) -> Path:
    """同时输出 900 dpi PNG 与可无损缩放的 PDF。"""
    fig.savefig(png_path, dpi=900, bbox_inches="tight")
    pdf_path = png_path.with_suffix(".pdf")
    fig.savefig(pdf_path, bbox_inches="tight")
    return pdf_path


def facility_delta(ledger: pd.DataFrame, context) -> pd.DataFrame:
    base = pd.DataFrame({
        "Region": np.repeat(context.regions, HORIZON),
        "Hour": np.tile(np.arange(HORIZON), len(context.regions)),
        "BaselineFacility_Load_MW": context.total_facility_base.reshape(-1),
    })
    merged = ledger.merge(base, on=["Region", "Hour"], validate="one_to_one")
    merged["FacilityDelta_MW"] = merged["Facility_Load_MW"] - merged["BaselineFacility_Load_MW"]
    return merged


def make_heatmap(delta: pd.DataFrame, figure: Path) -> None:
    regions = sorted(delta.Region.unique())
    matrix = delta.pivot(index="Region", columns="Hour", values="FacilityDelta_MW").reindex(index=regions, columns=range(HORIZON))
    bound = max(1.0, float(np.quantile(np.abs(matrix.to_numpy()), 0.995)))
    fig, ax = plt.subplots(figsize=(16.0, 5.1))
    image = ax.imshow(
        matrix.to_numpy(), aspect="auto", cmap="RdBu_r", interpolation="nearest",
        norm=TwoSlopeNorm(vmin=-bound, vcenter=0.0, vmax=bound),
    )
    ax.set_yticks(np.arange(len(regions)), regions)
    ax.set_xticks(np.arange(0, HORIZON, 240), [str(value) for value in range(0, HORIZON, 240)])
    ax.set_xlabel("时段 t（小时）", fontproperties=CHINESE_FONT_BOLD)
    ax.set_ylabel("区域", fontproperties=CHINESE_FONT_BOLD)
    ax.set_title("碳感知调度下区域设施负荷的时空重分布", fontproperties=CHINESE_FONT_BOLD, pad=10)
    colorbar = fig.colorbar(image, ax=ax, pad=0.01)
    colorbar.set_label("设施负荷变化 ΔPfac（MW）", fontproperties=CHINESE_FONT_BOLD)
    ax.text(1.0, -0.24, "红色：该区域该时段承接更多任务；蓝色：该区域该时段释放任务", transform=ax.transAxes, ha="right", va="top", fontsize=9, fontproperties=CHINESE_FONT)
    fig.tight_layout()
    save_figure(fig, figure)
    plt.close(fig)


def select_typical_window(region_delta: pd.DataFrame, window: int = 72) -> tuple[int, int]:
    """选取设施负荷改变量绝对值累计最大的连续窗口，避免主观挑选时段。"""
    score = region_delta.sort_values("Hour")["FacilityDelta_MW"].abs().rolling(window, min_periods=window).sum()
    end = int(score.idxmax())
    start = int(region_delta.sort_values("Hour").iloc[end]["Hour"]) - window + 1
    return start, start + window - 1


def make_regiond_window(delta: pd.DataFrame, figure: Path, table: Path) -> tuple[int, int]:
    region = delta.query("Region == 'RegionD'").sort_values("Hour").reset_index(drop=True)
    start, end = select_typical_window(region, 72)
    window = region[(region.Hour >= start) & (region.Hour <= end)].copy()
    window.to_csv(table, index=False, encoding="utf-8-sig")

    fig, axes = plt.subplots(2, 1, figsize=(14.8, 8.4), sharex=True, gridspec_kw={"height_ratios": [1.15, 1.0]})
    ax0 = axes[0]
    ax0.plot(window.Hour, window.BaselineFacility_Load_MW, color="#8D99AE", linewidth=1.7, label="基准设施负荷")
    ax0.plot(window.Hour, window.Facility_Load_MW, color="#2166AC", linewidth=1.8, label="调度后设施负荷")
    ax0.fill_between(window.Hour, window.BaselineFacility_Load_MW, window.Facility_Load_MW,
                     where=window.FacilityDelta_MW >= 0, color="#D6604D", alpha=0.25, label="承接任务")
    ax0.fill_between(window.Hour, window.BaselineFacility_Load_MW, window.Facility_Load_MW,
                     where=window.FacilityDelta_MW < 0, color="#4393C3", alpha=0.25, label="释放任务")
    ax0.set_ylabel("设施负荷（MW）", fontproperties=CHINESE_FONT_BOLD)
    ax0.set_title(f"RegionD 典型 {end - start + 1} 小时窗口：设施负荷与低碳能源条件的协同变化（t={start}--{end}）", fontproperties=CHINESE_FONT_BOLD, pad=10)
    ax0.legend(ncol=4, frameon=False, loc="upper left", prop=CHINESE_FONT)
    ax0.grid(alpha=0.2)

    ax1 = axes[1]
    bar = ax1.bar(window.Hour, window.AvailableRenewable_MW, width=0.9, color="#74A57F", alpha=0.55, label="可用新能源出力")
    ax1.set_ylabel("可用新能源（MW）", color="#4E7B58", fontproperties=CHINESE_FONT_BOLD)
    ax1.tick_params(axis="y", labelcolor="#4E7B58")
    ax1b = ax1.twinx()
    line = ax1b.plot(window.Hour, window.CarbonIntensity_tCO2_per_MWh, color="#7B2CBF", linewidth=1.8, marker="o", markersize=2.5, label="碳强度")[0]
    ax1b.set_ylabel("碳强度（tCO2/MWh）", color="#7B2CBF", fontproperties=CHINESE_FONT_BOLD)
    ax1b.tick_params(axis="y", labelcolor="#7B2CBF")
    ax1.set_xlabel("时段 t（小时）", fontproperties=CHINESE_FONT_BOLD)
    ax1.grid(alpha=0.2)
    ax1.legend([bar, line], [bar.get_label(), line.get_label()], frameon=False, loc="upper left", prop=CHINESE_FONT)
    fig.tight_layout()
    save_figure(fig, figure)
    plt.close(fig)
    return start, end


def make_migration_matrix(schedule: pd.DataFrame, figure: Path, table: Path) -> None:
    regions = sorted(set(schedule.SourceRegion) | set(schedule.ExecuteRegion))
    matrix = pd.crosstab(schedule.SourceRegion, schedule.ExecuteRegion).reindex(index=regions, columns=regions, fill_value=0)
    matrix.index.name, matrix.columns.name = "SourceRegion", "ExecuteRegion"
    matrix.to_csv(table, encoding="utf-8-sig")
    off_diag = matrix.to_numpy(dtype=float).copy()
    np.fill_diagonal(off_diag, np.nan)
    fig, ax = plt.subplots(figsize=(9.2, 7.8))
    image = ax.imshow(off_diag, cmap="YlOrRd", interpolation="nearest")
    ax.set_xticks(np.arange(len(regions)), regions, rotation=30, ha="right", fontproperties=CHINESE_FONT)
    ax.set_yticks(np.arange(len(regions)), regions, fontproperties=CHINESE_FONT)
    ax.set_xlabel("执行区域", fontproperties=CHINESE_FONT_BOLD)
    ax.set_ylabel("来源区域", fontproperties=CHINESE_FONT_BOLD)
    ax.set_title("跨区域任务迁移矩阵（对角线省略）", fontproperties=CHINESE_FONT_BOLD, pad=10)
    for i in range(len(regions)):
        for j in range(len(regions)):
            if i != j:
                value = int(matrix.iloc[i, j])
                ax.text(j, i, f"{value:,}", ha="center", va="center", fontsize=8,
                color="white" if value > np.nanmax(off_diag) * 0.55 else "#333333", fontweight="bold")
    colorbar = fig.colorbar(image, ax=ax, pad=0.02)
    colorbar.set_label("迁移任务数", fontproperties=CHINESE_FONT_BOLD)
    fig.tight_layout()
    save_figure(fig, figure)
    plt.close(fig)


def run(data_dir: Path, ledger_path: Path = LEDGER, schedule_path: Path = SCHEDULE) -> dict[str, object]:
    for directory in (FIGURE_DIR, TABLE_DIR):
        directory.mkdir(parents=True, exist_ok=True)
    data = read_inputs(data_dir)
    context = build_context(data)
    ledger = pd.read_csv(ledger_path)
    schedule = pd.read_csv(schedule_path)
    delta = facility_delta(ledger, context)
    delta_table = TABLE_DIR / "q2_facility_load_delta_region_hour.csv"
    delta.to_csv(delta_table, index=False, encoding="utf-8-sig")
    heatmap = FIGURE_DIR / "q2_facility_load_delta_heatmap.png"
    window_figure = FIGURE_DIR / "q2_regiond_typical_window.png"
    window_table = TABLE_DIR / "q2_regiond_typical_window.csv"
    migration_figure = FIGURE_DIR / "q2_task_migration_matrix.png"
    migration_table = TABLE_DIR / "q2_task_migration_matrix.csv"
    make_heatmap(delta, heatmap)
    start, end = make_regiond_window(delta, window_figure, window_table)
    make_migration_matrix(schedule, migration_figure, migration_table)
    manifest = pd.DataFrame([
        {"Figure": "图4-3", "Title": "碳感知调度下区域设施负荷的时空重分布", "EvidenceRole": "机制解释", "PNG_900dpi": str(heatmap), "PDF_Vector": str(heatmap.with_suffix('.pdf')), "DataPath": str(delta_table), "Code": "05_code/run_q2_mechanism_visuals.py"},
        {"Figure": "图4-4", "Title": "RegionD典型区域设施负荷与低碳能源条件的协同变化", "EvidenceRole": "典型机制", "PNG_900dpi": str(window_figure), "PDF_Vector": str(window_figure.with_suffix('.pdf')), "DataPath": str(window_table), "Code": "05_code/run_q2_mechanism_visuals.py"},
        {"Figure": "图4-5", "Title": "跨区域任务迁移矩阵", "EvidenceRole": "调度方案展示", "PNG_900dpi": str(migration_figure), "PDF_Vector": str(migration_figure.with_suffix('.pdf')), "DataPath": str(migration_table), "Code": "05_code/run_q2_mechanism_visuals.py"},
    ])
    manifest_path = TABLE_DIR / "q2_mechanism_visual_manifest.csv"
    manifest.to_csv(manifest_path, index=False, encoding="utf-8-sig")
    return {"heatmap": str(heatmap), "regiond_window": str(window_figure), "migration_matrix": str(migration_figure), "regiond_window_hours": [start, end], "manifest": str(manifest_path)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="问题二机制可视化")
    parser.add_argument("--data-dir", type=Path, default=DEFAULT_DATA_DIR)
    parser.add_argument("--ledger-path", type=Path, default=LEDGER)
    parser.add_argument("--schedule-path", type=Path, default=SCHEDULE)
    args = parser.parse_args()
    print(run(args.data_dir, args.ledger_path, args.schedule_path))
