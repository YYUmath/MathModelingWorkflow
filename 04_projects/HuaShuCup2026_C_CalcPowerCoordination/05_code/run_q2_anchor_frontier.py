"""以严格主方案为锚点的成本--碳与新能源--碳前沿。"""

from __future__ import annotations

import argparse
import json
import shutil
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.font_manager as fm
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from run_q1_feasibility import DEFAULT_DATA_DIR, PROJECT_ROOT
from run_q2_full_carbon_heuristic import run as run_heuristic


HEURISTIC_DIR = PROJECT_ROOT / "05_data_processed" / "q2_full_heuristic"
HEURISTIC_TABLE_DIR = PROJECT_ROOT / "07_tables" / "q2_full_heuristic"
AUDIT_DIR = PROJECT_ROOT / "09_audit"
ANCHOR_DIR = PROJECT_ROOT / "05_data_processed" / "q2_anchor_frontier"
TABLE_DIR = PROJECT_ROOT / "07_tables" / "q2_formal"
FIGURE_DIR = PROJECT_ROOT / "06_figures" / "q2"
SCHEDULE = HEURISTIC_DIR / "q2_full_heuristic_schedule.csv"
SUMMARY = HEURISTIC_TABLE_DIR / "q2_full_heuristic_summary.csv"
AUDIT = AUDIT_DIR / "q2_full_heuristic_audit.json"

COST_EPS = [0.0, 0.005, 0.015, 0.030]
RENEWABLE_LOSS = [0.0, 0.002, 0.007, 0.015]


def configure_plotting() -> None:
    font_path = Path(r"C:\Windows\Fonts\msyh.ttc")
    if font_path.exists():
        fm.fontManager.addfont(str(font_path))
        plt.rcParams["font.sans-serif"] = [fm.FontProperties(fname=str(font_path)).get_name(), "DejaVu Sans"]
    plt.rcParams["axes.unicode_minus"] = False


def result_row(label: str, family: str, value: float) -> dict[str, object]:
    final = pd.read_csv(SUMMARY).query("Scenario == 'Carbon_aware_full_heuristic'").iloc[0]
    return {
        "FrontierFamily": family, "Scenario": label, "Epsilon": value,
        "Cost_CNY": final.Cost_CNY, "Carbon_tCO2": final.Carbon_tCO2,
        "RenewableUtilization": final.RenewableUtilization,
        "D_H": final.D_H, "D_M": final.D_M, "D_L": final.D_L,
        "Wait_M_hour": final.Wait_M_hour, "Wait_L_hour": final.Wait_L_hour,
        "MigrationCount": final.MigrationCount,
    }


def run(data_dir: Path, reuse_existing: bool = False) -> dict[str, object]:
    for directory in (ANCHOR_DIR, TABLE_DIR, FIGURE_DIR, AUDIT_DIR):
        directory.mkdir(parents=True, exist_ok=True)
    if not (SCHEDULE.exists() and SUMMARY.exists() and AUDIT.exists()):
        raise FileNotFoundError("请先运行 --max-options 8 --local-passes 2 的严格主方案")
    anchor_schedule = ANCHOR_DIR / "q2_strict_anchor_schedule.csv"
    anchor_summary = ANCHOR_DIR / "q2_strict_anchor_summary.csv"
    anchor_audit = ANCHOR_DIR / "q2_strict_anchor_audit.json"
    if reuse_existing:
        table = TABLE_DIR / "q2_anchor_epsilon_frontiers.csv"
        if not table.exists():
            raise FileNotFoundError("不存在可复用的严格锚点前沿表")
        frontier = pd.read_csv(table)
        strict = frontier.loc[frontier["FrontierFamily"] == "strict_anchor"].iloc[0]
    else:
        shutil.copy2(SCHEDULE, anchor_schedule)
        shutil.copy2(SUMMARY, anchor_summary)
        shutil.copy2(AUDIT, anchor_audit)
        strict = pd.read_csv(anchor_summary).query("Scenario == 'Carbon_aware_full_heuristic'").iloc[0]
    c_star, eta_star = float(strict.Cost_CNY), float(strict.RenewableUtilization)
    table = TABLE_DIR / "q2_anchor_epsilon_frontiers.csv"
    if not reuse_existing:
        records = [result_row("A0_strict_anchor", "strict_anchor", 0.0)]

        # 成本--碳前沿：保持严格方案的新能源利用率，逐步放宽成本上限。
        for epsilon in COST_EPS[1:]:
            run_heuristic(
                data_dir, max_options=8, initial_schedule=anchor_schedule,
                cost_cap=(1.0 + epsilon) * c_star, renewable_floor=eta_star,
                local_passes=1, output_label="CostCarbonFrontier",
            )
            records.append(result_row(f"C{epsilon:.3f}", "cost_carbon", epsilon))

        # 新能源--碳前沿：保持严格方案成本上限，逐步放宽新能源利用率下限。
        for epsilon in RENEWABLE_LOSS[1:]:
            run_heuristic(
                data_dir, max_options=8, initial_schedule=anchor_schedule,
                cost_cap=c_star, renewable_floor=eta_star - epsilon,
                local_passes=1, output_label="RenewableCarbonFrontier",
            )
            records.append(result_row(f"R{epsilon:.3f}", "renewable_carbon", epsilon))

        # 恢复严格主方案，保证正式调度表和后续报告始终引用主方案。
        shutil.copy2(anchor_schedule, SCHEDULE)
        shutil.copy2(anchor_summary, SUMMARY)
        shutil.copy2(anchor_audit, AUDIT)
        frontier = pd.DataFrame(records)
        frontier["CostChangeFromStrict_CNY"] = frontier.Cost_CNY - c_star
        frontier["CarbonChangeFromStrict_tCO2"] = frontier.Carbon_tCO2 - float(strict.Carbon_tCO2)
        frontier["RenewableChangeFromStrict"] = frontier.RenewableUtilization - eta_star
        frontier.to_csv(table, index=False, encoding="utf-8-sig")

    configure_plotting()
    fig, axes = plt.subplots(1, 2, figsize=(10.0, 4.0), dpi=130)
    cost = frontier[frontier.FrontierFamily.isin(["strict_anchor", "cost_carbon"])]
    renew = frontier[frontier.FrontierFamily.isin(["strict_anchor", "renewable_carbon"])]
    if cost[["Cost_CNY", "Carbon_tCO2"]].drop_duplicates().shape[0] == 1:
        axes[0].scatter(cost.Cost_CNY.iloc[0] / 1e8, cost.Carbon_tCO2.iloc[0] / 1e4, color="#276FBF", s=55)
        axes[0].annotate("各成本 epsilon 同解", (cost.Cost_CNY.iloc[0] / 1e8, cost.Carbon_tCO2.iloc[0] / 1e4),
                         xytext=(7, 7), textcoords="offset points")
    else:
        axes[0].plot(cost.Cost_CNY / 1e8, cost.Carbon_tCO2 / 1e4, marker="o", color="#276FBF")
    axes[0].set_xlabel("运行成本（亿元）")
    axes[0].set_ylabel("碳排放（万 tCO2）")
    axes[0].set_title("成本--碳前沿")
    if renew[["RenewableUtilization", "Carbon_tCO2"]].drop_duplicates().shape[0] == 1:
        axes[1].scatter(renew.RenewableUtilization.iloc[0] * 100, renew.Carbon_tCO2.iloc[0] / 1e4, color="#2A9D8F", s=55)
        axes[1].annotate("各新能源 epsilon 同解", (renew.RenewableUtilization.iloc[0] * 100, renew.Carbon_tCO2.iloc[0] / 1e4),
                         xytext=(7, 7), textcoords="offset points")
    else:
        axes[1].plot(renew.RenewableUtilization * 100, renew.Carbon_tCO2 / 1e4, marker="o", color="#2A9D8F")
    axes[1].set_xlabel("新能源利用率（%）")
    axes[1].set_ylabel("碳排放（万 tCO2）")
    axes[1].set_title("新能源--碳前沿")
    for ax in axes:
        ax.grid(alpha=0.2)
    fig.tight_layout()
    figure = FIGURE_DIR / "q2_anchor_epsilon_frontiers.png"
    fig.savefig(figure, bbox_inches="tight")
    plt.close(fig)
    audit = {
        "anchor": {"cost_cny": c_star, "carbon_tco2": float(strict.Carbon_tCO2), "renewable_utilization": eta_star},
        "cost_epsilons": COST_EPS, "renewable_loss_epsilons": RENEWABLE_LOSS,
        "candidate_options_per_flexible_task": 8, "strict_solution_local_passes": 10,
        "frontier_solution_local_passes": 1,
        "scope_boundary": "前沿以严格主方案为锚点，在有限候选、局部改进搜索内重复求解；不构成全局 Pareto 最优证明。",
        "outputs": {"table": str(table), "figure": str(figure), "anchor_schedule": str(anchor_schedule)},
    }
    with (AUDIT_DIR / "q2_anchor_epsilon_frontier_audit.json").open("w", encoding="utf-8") as handle:
        json.dump(audit, handle, ensure_ascii=False, indent=2)
    return audit


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="问题二严格方案锚点 epsilon 前沿")
    parser.add_argument("--data-dir", type=Path, default=DEFAULT_DATA_DIR)
    parser.add_argument("--reuse-existing", action="store_true")
    args = parser.parse_args()
    print(json.dumps(run(args.data_dir, reuse_existing=args.reuse_existing), ensure_ascii=False, indent=2))
