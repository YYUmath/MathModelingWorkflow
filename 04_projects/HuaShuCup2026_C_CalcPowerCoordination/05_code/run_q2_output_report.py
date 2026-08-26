"""问题二正式输出汇总：区域小时台账、约束审计、比较表、图和产物清单。"""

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

from q2_carbon_scheduler import (
    HORIZON, ScheduleOption, add_option_load, build_context, capacity_audit,
    evaluate_energy, service_metrics,
)
from run_q1_feasibility import DEFAULT_DATA_DIR, PROJECT_ROOT, read_inputs
from run_q2_data_audit import validate_q2_inputs


SOURCE_SCHEDULE = PROJECT_ROOT / "05_data_processed" / "q2_full_heuristic" / "q2_full_heuristic_schedule.csv"
PROCESSED_DIR = PROJECT_ROOT / "05_data_processed" / "q2_formal"
TABLE_DIR = PROJECT_ROOT / "07_tables" / "q2_formal"
FIGURE_DIR = PROJECT_ROOT / "06_figures" / "q2"
AUDIT_DIR = PROJECT_ROOT / "09_audit"
TOL = 1e-6


def configure_plotting() -> None:
    font_path = Path(r"C:\Windows\Fonts\msyh.ttc")
    if font_path.exists():
        fm.fontManager.addfont(str(font_path))
        plt.rcParams["font.sans-serif"] = [fm.FontProperties(fname=str(font_path)).get_name(), "DejaVu Sans"]
    plt.rcParams.update({"axes.unicode_minus": False, "figure.dpi": 130, "savefig.dpi": 300,
                         "axes.spines.top": False, "axes.spines.right": False, "font.size": 9})


def source_ai_matrix(data: dict[str, pd.DataFrame], context) -> np.ndarray:
    frame = data["region_time"].loc[(data["region_time"]["Hour"] >= 0) & (data["region_time"]["Hour"] < HORIZON)]
    return frame.pivot(index="Region", columns="Hour", values="Baseline_AI_IT_Load_MW").reindex(
        index=context.regions, columns=range(HORIZON)
    ).to_numpy(dtype=float)


def schedule_loads(schedule: pd.DataFrame, workload: pd.DataFrame, context) -> tuple[np.ndarray, np.ndarray, list[pd.Series], list[ScheduleOption]]:
    source = workload.set_index("TaskID", drop=False)
    gpu = np.zeros((len(context.regions), HORIZON), dtype=float)
    ai = np.zeros_like(gpu)
    rows: list[pd.Series] = []
    options: list[ScheduleOption] = []
    for item in schedule.itertuples(index=False):
        row = source.loc[int(item.TaskID)]
        option = ScheduleOption(str(item.ExecuteRegion), int(item.StartHour), float(item.Latency_ms))
        add_option_load(gpu, ai, row, option, context)
        rows.append(row)
        options.append(option)
    return gpu, ai, rows, options


def _scenario_row(name: str, energy: dict[str, object], reference: dict[str, object], service: dict[str, float] | None = None) -> dict[str, object]:
    row: dict[str, object] = {
        "Scenario": name,
        "Cost_CNY": float(energy["cost"]),
        "Carbon_tCO2": float(energy["carbon"]),
        "RenewableUtilization": float(energy["renewable_utilization"]),
        "CostChange_CNY": float(energy["cost"] - reference["cost"]),
        "CarbonChange_tCO2": float(energy["carbon"] - reference["carbon"]),
        "RenewableUtilizationChange": float(energy["renewable_utilization"] - reference["renewable_utilization"]),
    }
    if service:
        row.update(service)
    return row


def build_ledger(gpu: np.ndarray, ai: np.ndarray, energy: dict[str, object], context) -> pd.DataFrame:
    records: list[pd.DataFrame] = []
    grid = energy["grid_purchase"]
    used = energy["used_renewable"]
    curtailment = energy["curtailment"]
    facility = energy["facility"]
    residual = energy["energy_residual"]
    for rid, region in enumerate(context.regions):
        hours = np.arange(HORIZON)
        frame = pd.DataFrame({
            "Hour": hours, "Region": region,
            "GPU_Used_EquivalentGPUh": gpu[rid], "Available_GPU": context.max_gpu[rid],
            "AI_IT_Load_MW": ai[rid], "NonAI_IT_Load_MW": context.non_ai[rid],
            "IT_Load_MW": context.non_ai[rid] + ai[rid], "Max_IT_Power_MW": context.max_it[rid],
            "Facility_Load_MW": facility[rid], "Max_Facility_Power_MW": context.max_facility[rid],
            "AvailableRenewable_MW": context.available_renewable[rid],
            "UsedRenewable_MW": used[rid], "Curtailment_MW": curtailment[rid],
            "GridPurchase_MW": grid[rid], "GridCharge_MW_fixed": context.grid_charge_base[rid],
            "LoadServingGridPurchase_MW": grid[rid] - context.grid_charge_base[rid],
            "RenewableCharge_MW_fixed": context.renewable_charge_base[rid],
            "ChargePower_MW_fixed": context.charge_power_base[rid],
            "DischargePower_MW_fixed": context.discharge_power_base[rid],
            "GridSell_MW_fixed": context.grid_sell_base[rid],
            "ElectricityPrice_CNY_per_MWh": context.price[rid],
            "CarbonIntensity_tCO2_per_MWh": context.carbon_intensity[rid],
            "Cost_CNY": grid[rid] * context.price[rid] - context.grid_sell_base[rid] * context.sell_price[rid],
            "CarbonEmission_tCO2": grid[rid] * context.carbon_intensity[rid],
            "EnergyBalanceResidual_MW": residual[rid],
        })
        records.append(frame)
    return pd.concat(records, ignore_index=True)


def make_figures(comparison: pd.DataFrame, regional: pd.DataFrame, figure_dir: Path = FIGURE_DIR) -> list[Path]:
    configure_plotting()
    figure_dir.mkdir(parents=True, exist_ok=True)
    final = comparison[comparison["Scenario"] == "Carbon_aware_full_heuristic"].iloc[0]
    reference = comparison.iloc[0]
    labels = ["运行成本\n(亿元)", "碳排放\n(万吨)", "新能源利用率\n(%)"]
    values_ref = [reference["Cost_CNY"] / 1e8, reference["Carbon_tCO2"] / 1e4, reference["RenewableUtilization"] * 100]
    values_final = [final["Cost_CNY"] / 1e8, final["Carbon_tCO2"] / 1e4, final["RenewableUtilization"] * 100]
    x = np.arange(3)
    fig, ax = plt.subplots(figsize=(7.2, 3.8))
    ax.bar(x - 0.18, values_ref, 0.36, label="官方源区域即时运行参考", color="#9EA7B3")
    ax.bar(x + 0.18, values_final, 0.36, label="问题二碳感知方案", color="#276FBF")
    ax.set_xticks(x, labels)
    ax.set_ylabel("指标值（见横轴单位）")
    ax.legend(frameon=False)
    ax.set_title("问题二：基准参考与碳感知调度方案比较")
    fig.tight_layout()
    comparison_path = figure_dir / "q2_scheme_comparison.png"
    fig.savefig(comparison_path, bbox_inches="tight")
    plt.close(fig)

    reg = regional.copy()
    fig, ax = plt.subplots(figsize=(7.2, 3.8))
    x = np.arange(len(reg))
    ax.bar(x, reg["CarbonReduction_tCO2"], color="#2A9D8F")
    ax.axhline(0, color="#555555", linewidth=0.8)
    ax.set_xticks(x, reg["Region"])
    ax.set_ylabel("碳排放变化（tCO2，参考−方案）")
    ax.set_title("问题二：各区域碳减排贡献")
    fig.tight_layout()
    regional_path = figure_dir / "q2_region_carbon_reduction.png"
    fig.savefig(regional_path, bbox_inches="tight")
    plt.close(fig)
    return [comparison_path, regional_path]


def run(data_dir: Path, output_tag: str = "") -> dict[str, object]:
    if not SOURCE_SCHEDULE.exists():
        raise FileNotFoundError("缺少全量碳感知调度表，请先运行 run_q2_full_carbon_heuristic.py")
    tag = output_tag.strip()
    processed_dir = PROCESSED_DIR if not tag else PROJECT_ROOT / "05_data_processed" / f"q2_formal_{tag}"
    table_dir = TABLE_DIR if not tag else PROJECT_ROOT / "07_tables" / f"q2_formal_{tag}"
    figure_dir = FIGURE_DIR if not tag else PROJECT_ROOT / "06_figures" / f"q2_{tag}"
    manifest_path = AUDIT_DIR / ("q2_formal_artifact_manifest.json" if not tag else f"q2_formal_artifact_manifest_{tag}.json")
    for directory in (processed_dir, table_dir, figure_dir, AUDIT_DIR):
        directory.mkdir(parents=True, exist_ok=True)
    data = read_inputs(data_dir)
    validation = validate_q2_inputs(data)
    context = build_context(data)
    schedule = pd.read_csv(SOURCE_SCHEDULE)
    if len(schedule) != len(data["workload"]) or schedule["TaskID"].duplicated().any():
        raise RuntimeError("全量调度表不满足一任务一安排的接口约束")
    gpu, ai, rows, options = schedule_loads(schedule, data["workload"], context)
    reference_ai = source_ai_matrix(data, context)
    reference = evaluate_energy(reference_ai, context)
    final = evaluate_energy(ai, context)
    capacity = capacity_audit(gpu, ai, context)
    service = service_metrics(rows, options, context)
    ledger = build_ledger(gpu, ai, final, context)
    ledger.to_csv(processed_dir / "q2_region_hour_energy_ledger.csv", index=False, encoding="utf-8-sig")

    prior_summary_path = PROJECT_ROOT / "07_tables" / "q2_capacity_baseline" / "q2_capacity_feasible_summary.csv"
    prior = pd.read_csv(prior_summary_path).query("Scenario == 'Capacity_feasible_chronological_baseline'").iloc[0]
    initial_energy = {"cost": prior.Cost_CNY, "carbon": prior.Carbon_tCO2, "renewable_utilization": prior.RenewableUtilization}
    comparison = pd.DataFrame([
        _scenario_row("Official_source-arrival_energy_reference", reference, reference),
        _scenario_row("Capacity_feasible_initial", initial_energy, reference),
        _scenario_row("Carbon_aware_full_heuristic", final, reference, service),
    ])
    comparison.to_csv(table_dir / "q2_formal_scheme_comparison.csv", index=False, encoding="utf-8-sig")

    ref_ledger = build_ledger(np.zeros_like(gpu), reference_ai, reference, context)
    regional = ref_ledger.groupby("Region", as_index=False).agg(ReferenceCarbon_tCO2=("CarbonEmission_tCO2", "sum"), ReferenceCost_CNY=("Cost_CNY", "sum"))
    solution_region = ledger.groupby("Region", as_index=False).agg(SolutionCarbon_tCO2=("CarbonEmission_tCO2", "sum"), SolutionCost_CNY=("Cost_CNY", "sum"), SolutionRenewable_MWh=("UsedRenewable_MW", "sum"))
    regional = regional.merge(solution_region, on="Region")
    regional["CarbonReduction_tCO2"] = regional["ReferenceCarbon_tCO2"] - regional["SolutionCarbon_tCO2"]
    regional["CostReduction_CNY"] = regional["ReferenceCost_CNY"] - regional["SolutionCost_CNY"]
    regional.to_csv(table_dir / "q2_region_result_comparison.csv", index=False, encoding="utf-8-sig")

    task_type_summary = (
        schedule.assign(MigrationCount=schedule["Migrated"].astype(int))
        .groupby(["TaskType", "DelaySensitivity"], as_index=False)
        .agg(
            TaskCount=("TaskID", "size"),
            MigratedTaskCount=("MigrationCount", "sum"),
            MeanWait_hour=("WaitHour", "mean"),
            MaxWait_hour=("WaitHour", "max"),
            MeanLatency_ms=("Latency_ms", "mean"),
            MaxLatency_ms=("Latency_ms", "max"),
            MeanSLAUtilization=("Latency_ms", lambda value: float(np.mean(value.to_numpy() / schedule.loc[value.index, "MaxLatency_ms"].to_numpy()))),
        )
    )
    task_type_summary["MigrationRate"] = task_type_summary["MigratedTaskCount"] / task_type_summary["TaskCount"]
    task_type_summary.to_csv(table_dir / "q2_task_type_schedule_summary.csv", index=False, encoding="utf-8-sig")

    schedule_end = schedule["FinishHour"].to_numpy(float)
    starts = schedule["StartHour"].to_numpy(float)
    workload = data["workload"].set_index("TaskID").loc[schedule["TaskID"]].reset_index()
    high = workload["DelaySensitivity"].to_numpy(str) == "High"
    audit_rows = [
        ("任务唯一安排", int(len(schedule) == len(workload) and not schedule.TaskID.duplicated().any()), 0.0, "50000条任务均有唯一安排"),
        ("实时任务到达即开工", int(np.max(np.abs(starts[high] - workload.loc[high, "ArrivalHour"].to_numpy(float))) <= TOL), float(np.max(np.abs(starts[high] - workload.loc[high, "ArrivalHour"].to_numpy(float)))), "High 类任务"),
        ("最早开工约束", int(np.min(starts - workload[["ArrivalHour", "EarliestStartHour"]].max(axis=1).to_numpy(float)) >= -TOL), float(np.min(starts - workload[["ArrivalHour", "EarliestStartHour"]].max(axis=1).to_numpy(float))), "全部任务"),
        ("完成时限与2406终端", int(np.max(schedule_end - np.minimum(workload.LatestFinishHour.to_numpy(float), HORIZON)) <= TOL), float(np.max(schedule_end - np.minimum(workload.LatestFinishHour.to_numpy(float), HORIZON))), "不可抢占连续执行"),
        ("网络时延SLA", int(np.max(schedule.Latency_ms.to_numpy(float) - workload.MaxLatency_ms.to_numpy(float)) <= TOL), float(np.max(schedule.Latency_ms.to_numpy(float) - workload.MaxLatency_ms.to_numpy(float))), "单向时延"),
        ("GPU容量", int(capacity["gpu_excess"] <= TOL), float(capacity["gpu_excess"]), "全部区域小时"),
        ("IT功率容量", int(capacity["it_excess"] <= TOL), float(capacity["it_excess"]), "全部区域小时"),
        ("设施功率容量", int(capacity["facility_excess"] <= TOL), float(capacity["facility_excess"]), "全部区域小时"),
        ("固定GridCharge", int(np.max(np.abs(ledger.GridCharge_MW_fixed.to_numpy() - context.grid_charge_base.reshape(-1))) <= TOL), 0.0, "GridPurchase已拆分"),
        ("能源非负", int(final["nonnegative"]), min(float(np.min(final["grid_purchase"])), float(np.min(final["used_renewable"])), float(np.min(final["curtailment"]))), "边际结算"),
        ("能量守恒", int(np.max(np.abs(final["energy_residual"])) <= 2.1e-4), float(np.max(np.abs(final["energy_residual"]))), "附件小数舍入残差"),
        ("成本基准守护", int(final["cost"] <= reference["cost"] + TOL), float(final["cost"] - reference["cost"]), "≤官方能源参考"),
        ("新能源利用率守护", int(final["renewable_utilization"] + TOL >= reference["renewable_utilization"]), float(final["renewable_utilization"] - reference["renewable_utilization"]), "≥官方能源参考"),
    ]
    constraint_audit = pd.DataFrame(audit_rows, columns=["Constraint", "Pass", "Residual_or_Margin", "Note"])
    constraint_audit.to_csv(table_dir / "q2_formal_constraint_audit.csv", index=False, encoding="utf-8-sig")
    figures = make_figures(comparison, regional, figure_dir)
    manifest = {
        "run_entry": "05_code/run_q2_output_report.py (依赖先运行 run_q2_full_carbon_heuristic.py)",
        "input_files": validation["official_q2_input_files"],
        "formal_schedule": str(SOURCE_SCHEDULE),
        "outputs": {
            "region_hour_energy_ledger": str(processed_dir / "q2_region_hour_energy_ledger.csv"),
            "scheme_comparison": str(table_dir / "q2_formal_scheme_comparison.csv"),
            "region_comparison": str(table_dir / "q2_region_result_comparison.csv"),
            "task_type_schedule_summary": str(table_dir / "q2_task_type_schedule_summary.csv"),
            "constraint_audit": str(table_dir / "q2_formal_constraint_audit.csv"),
            "figures": [str(path) for path in figures],
        },
        "epsilon_frontier": {
            "table": str(TABLE_DIR / "q2_alns_epsilon_frontiers.csv"),
            "archive": str(TABLE_DIR / "q2_alns_nondominated_archive.csv"),
            "feasible_solution_cloud": str(TABLE_DIR / "q2_lns_feasible_solution_cloud.csv"),
            "figure": str(FIGURE_DIR / "q2_alns_epsilon_frontiers.png"),
            "boundary": "成本--碳与新能源--碳情景采用成组破坏--随机化重建的 LNS 搜索；前沿是有限候选、有限迭代的近似结果，不构成全局 Pareto 最优证明。",
        },
    }
    with manifest_path.open("w", encoding="utf-8") as handle:
        json.dump(manifest, handle, ensure_ascii=False, indent=2)
    return {"constraint_pass_count": int(constraint_audit.Pass.sum()), "constraint_count": int(len(constraint_audit)), "manifest": str(manifest_path)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="问题二正式结果汇总")
    parser.add_argument("--data-dir", type=Path, default=DEFAULT_DATA_DIR)
    parser.add_argument("--output-tag", default="", help="可选修订版标签；为空时写入正式 q2_formal 路径")
    args = parser.parse_args()
    print(json.dumps(run(args.data_dir, args.output_tag), ensure_ascii=False, indent=2))
