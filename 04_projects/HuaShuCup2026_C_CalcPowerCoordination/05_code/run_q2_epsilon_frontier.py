"""问题二 ε_C--ε_η 情景扫描与可观察非支配前沿输出。"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.font_manager as fm
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from run_q1_feasibility import DEFAULT_DATA_DIR, PROJECT_ROOT
from run_q2_full_carbon_heuristic import run as run_heuristic


TABLE_DIR = PROJECT_ROOT / "07_tables" / "q2_formal"
FIGURE_DIR = PROJECT_ROOT / "06_figures" / "q2"
AUDIT_DIR = PROJECT_ROOT / "09_audit"
SUMMARY_PATH = PROJECT_ROOT / "07_tables" / "q2_full_heuristic" / "q2_full_heuristic_summary.csv"


SCENARIOS = [
    ("S0_strict", 0.00, 0.000),
    ("S1_small_relaxation", 0.01, 0.005),
    ("S2_medium_relaxation", 0.03, 0.010),
    ("S3_large_relaxation", 0.05, 0.020),
]


def configure_plotting() -> None:
    font_path = Path(r"C:\Windows\Fonts\msyh.ttc")
    if font_path.exists():
        fm.fontManager.addfont(str(font_path))
        plt.rcParams["font.sans-serif"] = [fm.FontProperties(fname=str(font_path)).get_name(), "DejaVu Sans"]
    plt.rcParams["axes.unicode_minus"] = False


def run(data_dir: Path, reuse_existing: bool = False) -> dict[str, object]:
    for directory in (TABLE_DIR, FIGURE_DIR, AUDIT_DIR):
        directory.mkdir(parents=True, exist_ok=True)
    output_table = TABLE_DIR / "q2_epsilon_frontier.csv"
    if reuse_existing:
        if not output_table.exists():
            raise FileNotFoundError("不存在可复用的 epsilon 扫描表")
        frontier = pd.read_csv(output_table)
    else:
        rows: list[dict[str, object]] = []
        for name, epsilon_cost, epsilon_eta in SCENARIOS:
            audit = run_heuristic(data_dir, max_options=4, cost_epsilon=epsilon_cost, renewable_loss_epsilon=epsilon_eta)
            summary = pd.read_csv(SUMMARY_PATH)
            final = summary.loc[summary["Scenario"] == "Carbon_aware_full_heuristic"].iloc[0]
            rows.append({
                "Scenario": name, "EpsilonCost": epsilon_cost, "EpsilonRenewableLoss": epsilon_eta,
                "Cost_CNY": final.Cost_CNY, "Carbon_tCO2": final.Carbon_tCO2,
                "RenewableUtilization": final.RenewableUtilization,
                "D_H": final.D_H, "D_M": final.D_M, "D_L": final.D_L,
                "Wait_M_hour": final.Wait_M_hour, "Wait_L_hour": final.Wait_L_hour,
                "MigrationCount": final.MigrationCount,
                "CostGuardPass": audit["cost_guard_pass"], "RenewableGuardPass": audit["renewable_guard_pass"],
            })
        frontier = pd.DataFrame(rows)
    metric_columns = ["Cost_CNY", "Carbon_tCO2", "RenewableUtilization"]
    frontier["UniqueObservedSolution"] = ~frontier.duplicated(subset=metric_columns, keep="first")
    nondominated: list[bool] = []
    for i, row in frontier.iterrows():
        if not row["UniqueObservedSolution"]:
            nondominated.append(False)
            continue
        other = frontier.drop(index=i)
        dominates = (
            (other["Carbon_tCO2"] <= row.Carbon_tCO2 + 1e-8)
            & (other["Cost_CNY"] <= row.Cost_CNY + 1e-8)
            & (other["RenewableUtilization"] >= row.RenewableUtilization - 1e-12)
            & ((other["Carbon_tCO2"] < row.Carbon_tCO2 - 1e-8)
               | (other["Cost_CNY"] < row.Cost_CNY - 1e-8)
               | (other["RenewableUtilization"] > row.RenewableUtilization + 1e-12))
        ).any()
        nondominated.append(not bool(dominates))
    frontier["ObservedNondominated"] = nondominated
    frontier.to_csv(output_table, index=False, encoding="utf-8-sig")

    configure_plotting()
    fig, ax = plt.subplots(figsize=(6.3, 4.2), dpi=130)
    unique = frontier[frontier["UniqueObservedSolution"]]
    scatter = ax.scatter(unique["Cost_CNY"] / 1e8, unique["Carbon_tCO2"] / 1e4,
                         c=unique["RenewableUtilization"] * 100, cmap="viridis", s=70)
    if len(unique) == 1:
        row = unique.iloc[0]
        ax.annotate("S0--S3 重合\n当前候选集内无新增权衡点", (row.Cost_CNY / 1e8, row.Carbon_tCO2 / 1e4),
                    xytext=(8, 8), textcoords="offset points", fontsize=9)
        ax.set_title("问题二：epsilon情景均收敛至同一方案")
    else:
        for _, row in unique.iterrows():
            ax.annotate(row["Scenario"].split("_")[0], (row["Cost_CNY"] / 1e8, row["Carbon_tCO2"] / 1e4),
                        xytext=(4, 4), textcoords="offset points")
        ax.set_title("问题二：epsilon约束情景的可观察方案集")
    ax.set_xlabel("运行成本（亿元）")
    ax.set_ylabel("碳排放（万吨 CO2）")
    colorbar = fig.colorbar(scatter, ax=ax)
    colorbar.set_label("新能源利用率（%）")
    fig.tight_layout()
    figure = FIGURE_DIR / "q2_epsilon_frontier.png"
    fig.savefig(figure, bbox_inches="tight")
    plt.close(fig)

    # 将主方案恢复为严格 epsilon=0，以保证后续正式输出引用同一口径。
    if not reuse_existing:
        run_heuristic(data_dir, max_options=4, cost_epsilon=0.0, renewable_loss_epsilon=0.0)
    audit = {
        "scenarios": len(frontier), "all_guard_pass": bool(frontier.CostGuardPass.all() and frontier.RenewableGuardPass.all()),
        "observed_nondominated_count": int(frontier.ObservedNondominated.sum()),
        "interpretation_boundary": "这是在同一全量有限候选启发式下对 epsilon_C 与 epsilon_eta 的实际重复求解；若不同 epsilon 给出相同结果，应如实说明候选集内主方案已同时满足更宽松守护条件，而非虚构权衡。",
        "outputs": {"table": str(output_table), "figure": str(figure)},
    }
    with (AUDIT_DIR / "q2_epsilon_frontier_audit.json").open("w", encoding="utf-8") as handle:
        json.dump(audit, handle, ensure_ascii=False, indent=2)
    return audit


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="问题二 epsilon 情景扫描")
    parser.add_argument("--reuse-existing", action="store_true", help="只重新生成表的判定和图，不重复求解")
    parser.add_argument("--data-dir", type=Path, default=DEFAULT_DATA_DIR)
    args = parser.parse_args()
    print(json.dumps(run(args.data_dir, reuse_existing=args.reuse_existing), ensure_ascii=False, indent=2))
