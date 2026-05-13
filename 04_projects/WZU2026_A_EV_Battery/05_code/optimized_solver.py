"""Formal solver for WZU2026 A EV battery capacity modeling.

The script extends the minimal feasibility check into a reproducible solver:
- capacity interval search for city and long-trip scenarios;
- scenario analysis for xb = 55, 60, 65 kWh;
- configurable CTP/CTB/CTC/aluminum lightweight-combination comparison;
- epsilon/Pareto-style feasible design screening;
- one-at-a-time sensitivity analysis;
- robustness sampling;
- CSV tables, PNG figures, and a run report.

All technology split values that are not explicitly stated by the problem are
kept in the parameter configuration section and reported as scenario
assumptions, not facts.
"""

from __future__ import annotations

import csv
import math
import random
from dataclasses import dataclass
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path
from statistics import mean


# =============================================================================
# Parameter configuration
# =============================================================================

PROJECT_ROOT = Path(__file__).resolve().parents[1]
FIG_DIR = PROJECT_ROOT / "06_figures"
TABLE_DIR = PROJECT_ROOT / "07_tables"
AUDIT_DIR = PROJECT_ROOT / "09_audit"
RUN_REPORT_PATH = AUDIT_DIR / "optimized_code_run_report.md"

RANDOM_SEED = 20260507

BASE_MASS_KG = 1800.0
BASE_CERT_CONSUMPTION = 12.0
BASE_ALPHA_KG_PER_KWH = 6.0
BASE_GAMMA_KWH_PER_100KM_PER_100KG = 0.6
BASE_ETA = 0.90
BASE_BATTERY_COST = 800.0
BASE_LIGHTWEIGHT_COST = 50.0

XB_VALUES = [55.0, 60.0, 65.0]
CAPACITY_MIN = 40.0
CAPACITY_MAX = 130.0
CAPACITY_STEP = 1.0

ORDINARY_OTHER_FACTOR = 1.0
ORDINARY_PERFORMANCE_FACTOR = 1.0
BASE_ECL_TAU = 1.0

# Scenario assumptions. rho maps certified-consumption to user-scenario
# consumption. These are not problem-stated facts.
SCENARIOS = {
    "city_commute": {"demand_km": 350.0, "rho": 1.00},
    "long_trip": {"demand_km": 600.0, "rho": 1.15},
}

# Lightweight package scenarios for combination comparison.
# The problem states that battery integration and lightweight technologies can
# reduce 100--200 kg in total, but does not provide separate reductions for
# CTP, CTB, CTC, or aluminum body. Therefore the main solver uses package-level
# scenario reductions inside the stated range instead of fabricating component
# reductions.
LIGHTWEIGHT_PACKAGES = [
    ("none", tuple(), 0.0),
    ("CTP+CTB_mid_100kg", ("CTP", "CTB"), 100.0),
    ("CTP+CTB+CTC_high_150kg", ("CTP", "CTB", "CTC"), 150.0),
    (
        "CTP+CTB+CTC+aluminum_body_full_200kg",
        ("CTP", "CTB", "CTC", "aluminum_body"),
        200.0,
    ),
]
MAX_LIGHTWEIGHT_REDUCTION = 200.0

SENSITIVITY_GRID = {
    "alpha": [5.0, 6.0, 7.0],
    "gamma": [0.5, 0.6, 0.7],
    "eta": [0.85, 0.90, 0.95],
    "rho_city": [0.95, 1.00, 1.05],
    "rho_long": [1.05, 1.15, 1.25],
    "battery_cost": [700.0, 800.0, 900.0],
    "lightweight_cost": [40.0, 50.0, 60.0],
    "ecl_tau": [0.90, 0.95, 1.00, 1.05],
}

ROBUST_SAMPLES = 300


# =============================================================================
# Data classes
# =============================================================================


@dataclass(frozen=True)
class TechCombo:
    name: str
    components: tuple[str, ...]
    reduction_kg: float


@dataclass(frozen=True)
class EvalParams:
    alpha: float = BASE_ALPHA_KG_PER_KWH
    gamma: float = BASE_GAMMA_KWH_PER_100KM_PER_100KG
    eta: float = BASE_ETA
    battery_cost: float = BASE_BATTERY_COST
    lightweight_cost: float = BASE_LIGHTWEIGHT_COST
    ecl_tau: float = BASE_ECL_TAU
    rho_city: float = SCENARIOS["city_commute"]["rho"]
    rho_long: float = SCENARIOS["long_trip"]["rho"]
    base_mass: float = BASE_MASS_KG
    base_cert_consumption: float = BASE_CERT_CONSUMPTION
    other_factor: float = ORDINARY_OTHER_FACTOR
    performance_factor: float = ORDINARY_PERFORMANCE_FACTOR


# =============================================================================
# Core model functions
# =============================================================================


def round_half_up(value: float, ndigits: int = 1) -> float:
    quant = Decimal("1").scaleb(-ndigits)
    return float(Decimal(str(value)).quantize(quant, rounding=ROUND_HALF_UP))


def ecl_base(cm: float) -> float:
    """GB 36980.1-2025 6.1 base ECL for ordinary passenger cars."""
    if cm <= 1090:
        value = 10.1
    elif cm <= 2710:
        value = 0.00556 * (cm - 1780) + 13.92
    else:
        value = 19.1
    return round_half_up(value, 1)


def ecl_limit(
    cm: float,
    other_factor: float = ORDINARY_OTHER_FACTOR,
    performance_factor: float = ORDINARY_PERFORMANCE_FACTOR,
    tau: float = BASE_ECL_TAU,
) -> float:
    """Corrected ECL limit.

    Default factors correspond to ordinary vehicle assumptions. tau is a
    scenario multiplier for sensitivity analysis, not a regulation fact.
    """
    after_other = round_half_up(other_factor * ecl_base(cm), 1)
    after_performance = round_half_up(performance_factor * after_other, 1)
    return round_half_up(tau * after_performance, 1)


def curb_mass(capacity: float, xb: float, reduction_kg: float, params: EvalParams) -> float:
    return params.base_mass + params.alpha * (capacity - xb) - reduction_kg


def certified_consumption(cm: float, params: EvalParams) -> float:
    return params.base_cert_consumption + params.gamma * (cm - params.base_mass) / 100.0


def user_consumption(e_cert: float, scenario_name: str, params: EvalParams) -> float:
    if scenario_name == "city_commute":
        rho = params.rho_city
    elif scenario_name == "long_trip":
        rho = params.rho_long
    else:
        raise ValueError(f"Unknown scenario: {scenario_name}")
    return rho * e_cert


def driving_range(capacity: float, e_use: float, params: EvalParams) -> float:
    if e_use <= 0:
        return math.nan
    return 100.0 * params.eta * capacity / e_use


def compliance_margin(cm: float, e_cert: float, params: EvalParams) -> float:
    return ecl_limit(cm, params.other_factor, params.performance_factor, params.ecl_tau) - e_cert


def total_cost(capacity: float, combo: TechCombo, params: EvalParams) -> float:
    return params.battery_cost * capacity + params.lightweight_cost * combo.reduction_kg


def incremental_cost(capacity: float, xb: float, combo: TechCombo, params: EvalParams) -> float:
    return params.battery_cost * (capacity - xb) + params.lightweight_cost * combo.reduction_kg


def evaluate_design(
    capacity: float,
    xb: float,
    combo: TechCombo,
    scenario_name: str,
    params: EvalParams,
) -> dict[str, float | str | bool]:
    demand = SCENARIOS[scenario_name]["demand_km"]
    cm = curb_mass(capacity, xb, combo.reduction_kg, params)
    e_cert = certified_consumption(cm, params)
    e_use = user_consumption(e_cert, scenario_name, params)
    rng = driving_range(capacity, e_use, params)
    ecl = ecl_limit(cm, params.other_factor, params.performance_factor, params.ecl_tau)
    margin = ecl - e_cert
    range_margin = rng - demand
    return {
        "xb": xb,
        "scenario": scenario_name,
        "combo": combo.name,
        "components": "+".join(combo.components) if combo.components else "none",
        "reduction_kg": combo.reduction_kg,
        "capacity_kwh": capacity,
        "cm_kg": cm,
        "e_cert": e_cert,
        "e_use": e_use,
        "range_km": rng,
        "range_margin_km": range_margin,
        "ecl": ecl,
        "compliance_margin": margin,
        "total_cost": total_cost(capacity, combo, params),
        "incremental_cost": incremental_cost(capacity, xb, combo, params),
        "range_ok": range_margin >= 0,
        "compliance_ok": margin >= 0,
        "feasible": range_margin >= 0 and margin >= 0,
    }


# =============================================================================
# Solver utilities
# =============================================================================


def capacity_grid() -> list[float]:
    n = int(round((CAPACITY_MAX - CAPACITY_MIN) / CAPACITY_STEP))
    return [round(CAPACITY_MIN + i * CAPACITY_STEP, 6) for i in range(n + 1)]


def build_tech_combos() -> list[TechCombo]:
    combos = [
        TechCombo(name, components, reduction)
        for name, components, reduction in LIGHTWEIGHT_PACKAGES
        if reduction <= MAX_LIGHTWEIGHT_REDUCTION
    ]
    return sorted(combos, key=lambda combo: (combo.reduction_kg, combo.name))


def find_capacity_interval(
    xb: float,
    combo: TechCombo,
    scenario_name: str,
    params: EvalParams,
) -> dict[str, float | str | bool | None]:
    feasible_rows = [
        evaluate_design(capacity, xb, combo, scenario_name, params)
        for capacity in capacity_grid()
    ]
    feasible_rows = [row for row in feasible_rows if row["feasible"]]
    if not feasible_rows:
        return {
            "xb": xb,
            "scenario": scenario_name,
            "combo": combo.name,
            "components": "+".join(combo.components) if combo.components else "none",
            "reduction_kg": combo.reduction_kg,
            "x_min": None,
            "x_max": None,
            "best_x_by_total_cost": None,
            "best_total_cost": None,
            "best_margin": None,
            "best_range": None,
            "feasible": False,
        }

    best = min(feasible_rows, key=lambda row: row["total_cost"])
    return {
        "xb": xb,
        "scenario": scenario_name,
        "combo": combo.name,
        "components": "+".join(combo.components) if combo.components else "none",
        "reduction_kg": combo.reduction_kg,
        "x_min": min(float(row["capacity_kwh"]) for row in feasible_rows),
        "x_max": max(float(row["capacity_kwh"]) for row in feasible_rows),
        "best_x_by_total_cost": best["capacity_kwh"],
        "best_total_cost": best["total_cost"],
        "best_margin": best["compliance_margin"],
        "best_range": best["range_km"],
        "feasible": True,
    }


def evaluate_combined_design(
    capacity: float,
    xb: float,
    combo: TechCombo,
    params: EvalParams,
) -> dict[str, float | str | bool]:
    city = evaluate_design(capacity, xb, combo, "city_commute", params)
    long_trip = evaluate_design(capacity, xb, combo, "long_trip", params)
    min_range_margin = min(float(city["range_margin_km"]), float(long_trip["range_margin_km"]))
    min_compliance_margin = min(float(city["compliance_margin"]), float(long_trip["compliance_margin"]))
    feasible = bool(city["feasible"] and long_trip["feasible"])
    return {
        "xb": xb,
        "combo": combo.name,
        "components": "+".join(combo.components) if combo.components else "none",
        "reduction_kg": combo.reduction_kg,
        "capacity_kwh": capacity,
        "city_range": city["range_km"],
        "long_range": long_trip["range_km"],
        "min_range_margin": min_range_margin,
        "compliance_margin": min_compliance_margin,
        "total_cost": total_cost(capacity, combo, params),
        "incremental_cost": incremental_cost(capacity, xb, combo, params),
        "feasible": feasible,
    }


def non_dominated(rows: list[dict[str, float | str | bool]]) -> list[dict[str, float | str | bool]]:
    feasible = [row for row in rows if row["feasible"]]
    front: list[dict[str, float | str | bool]] = []
    for row in feasible:
        dominated = False
        for other in feasible:
            if row is other:
                continue
            better_or_equal = (
                float(other["total_cost"]) <= float(row["total_cost"])
                and float(other["min_range_margin"]) >= float(row["min_range_margin"])
                and float(other["compliance_margin"]) >= float(row["compliance_margin"])
            )
            strictly_better = (
                float(other["total_cost"]) < float(row["total_cost"])
                or float(other["min_range_margin"]) > float(row["min_range_margin"])
                or float(other["compliance_margin"]) > float(row["compliance_margin"])
            )
            if better_or_equal and strictly_better:
                dominated = True
                break
        if not dominated:
            front.append(row)
    return sorted(front, key=lambda row: (float(row["total_cost"]), float(row["capacity_kwh"])))


def best_combined_design(
    xb: float,
    combos: list[TechCombo],
    params: EvalParams,
    epsilon_range: float = 0.0,
    epsilon_margin: float = 0.0,
) -> dict[str, float | str | bool] | None:
    candidates = [
        evaluate_combined_design(capacity, xb, combo, params)
        for combo in combos
        for capacity in capacity_grid()
    ]
    feasible = [
        row
        for row in candidates
        if row["feasible"]
        and float(row["min_range_margin"]) >= epsilon_range
        and float(row["compliance_margin"]) >= epsilon_margin
    ]
    if not feasible:
        return None
    return min(feasible, key=lambda row: (float(row["total_cost"]), float(row["capacity_kwh"])))


def sensitivity_analysis(combos: list[TechCombo]) -> list[dict[str, float | str | bool]]:
    base = EvalParams()
    rows: list[dict[str, float | str | bool]] = []
    base_best = best_combined_design(60.0, combos, base)
    base_cost = float(base_best["total_cost"]) if base_best else math.nan
    base_x = float(base_best["capacity_kwh"]) if base_best else math.nan

    for parameter, values in SENSITIVITY_GRID.items():
        for value in values:
            kwargs = base.__dict__.copy()
            if parameter == "rho_city":
                kwargs["rho_city"] = value
            elif parameter == "rho_long":
                kwargs["rho_long"] = value
            elif parameter == "ecl_tau":
                kwargs["ecl_tau"] = value
            else:
                kwargs[parameter] = value
            params = EvalParams(**kwargs)
            best = best_combined_design(60.0, combos, params)
            if best is None:
                rows.append({
                    "parameter": parameter,
                    "value": value,
                    "best_capacity": math.nan,
                    "best_combo": "none",
                    "best_cost": math.nan,
                    "cost_delta_from_base": math.nan,
                    "capacity_delta_from_base": math.nan,
                    "feasible": False,
                })
            else:
                rows.append({
                    "parameter": parameter,
                    "value": value,
                    "best_capacity": best["capacity_kwh"],
                    "best_combo": best["combo"],
                    "best_cost": best["total_cost"],
                    "cost_delta_from_base": float(best["total_cost"]) - base_cost,
                    "capacity_delta_from_base": float(best["capacity_kwh"]) - base_x,
                    "feasible": True,
                })
    return rows


def robustness_sampling(combos: list[TechCombo]) -> tuple[list[dict[str, float | str | bool]], dict[str, float | str]]:
    random.seed(RANDOM_SEED)
    rows: list[dict[str, float | str | bool]] = []
    for sample_id in range(1, ROBUST_SAMPLES + 1):
        params = EvalParams(
            alpha=random.uniform(5.0, 7.0),
            gamma=random.uniform(0.5, 0.7),
            eta=random.uniform(0.85, 0.95),
            rho_city=random.uniform(0.95, 1.05),
            rho_long=random.uniform(1.05, 1.25),
            battery_cost=random.uniform(700.0, 900.0),
            lightweight_cost=random.uniform(40.0, 60.0),
            ecl_tau=random.uniform(0.90, 1.05),
        )
        xb = random.choice(XB_VALUES)
        best = best_combined_design(xb, combos, params)
        row = {
            "sample_id": sample_id,
            "xb": xb,
            "alpha": params.alpha,
            "gamma": params.gamma,
            "eta": params.eta,
            "rho_city": params.rho_city,
            "rho_long": params.rho_long,
            "battery_cost": params.battery_cost,
            "lightweight_cost": params.lightweight_cost,
            "ecl_tau": params.ecl_tau,
            "feasible": best is not None,
            "best_capacity": math.nan if best is None else best["capacity_kwh"],
            "best_combo": "none" if best is None else best["combo"],
            "best_cost": math.nan if best is None else best["total_cost"],
            "compliance_margin": math.nan if best is None else best["compliance_margin"],
        }
        rows.append(row)

    feasible_rows = [row for row in rows if row["feasible"]]
    summary = {
        "samples": ROBUST_SAMPLES,
        "feasible_samples": len(feasible_rows),
        "feasible_rate": len(feasible_rows) / ROBUST_SAMPLES,
        "mean_best_capacity": mean(float(row["best_capacity"]) for row in feasible_rows) if feasible_rows else math.nan,
        "min_best_capacity": min(float(row["best_capacity"]) for row in feasible_rows) if feasible_rows else math.nan,
        "max_best_capacity": max(float(row["best_capacity"]) for row in feasible_rows) if feasible_rows else math.nan,
        "mean_best_cost": mean(float(row["best_cost"]) for row in feasible_rows) if feasible_rows else math.nan,
    }
    return rows, summary


# =============================================================================
# Output helpers
# =============================================================================


def ensure_dirs() -> None:
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    TABLE_DIR.mkdir(parents=True, exist_ok=True)
    AUDIT_DIR.mkdir(parents=True, exist_ok=True)


def write_csv(path: Path, rows: list[dict[str, object]]) -> None:
    if not rows:
        path.write_text("", encoding="utf-8")
        return
    headers = list(rows[0].keys())
    with path.open("w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=headers)
        writer.writeheader()
        writer.writerows(rows)


def fmt(value: object, ndigits: int = 2) -> str:
    if isinstance(value, bool):
        return "yes" if value else "no"
    if isinstance(value, float):
        if math.isnan(value):
            return "-"
        return f"{value:.{ndigits}f}"
    return str(value)


def markdown_table(headers: list[str], rows: list[list[object]]) -> str:
    lines = [
        "| " + " | ".join(headers) + " |",
        "| " + " | ".join("---" for _ in headers) + " |",
    ]
    for row in rows:
        lines.append("| " + " | ".join(fmt(item) for item in row) + " |")
    return "\n".join(lines)


def create_figures(
    intervals: list[dict[str, object]],
    pareto_rows: list[dict[str, object]],
    sensitivity_rows: list[dict[str, object]],
    robustness_rows: list[dict[str, object]],
) -> list[Path]:
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    figure_paths: list[Path] = []

    cms = [1200 + 10 * i for i in range(171)]
    ecls = [ecl_limit(float(cm)) for cm in cms]
    plt.figure(figsize=(7, 4))
    plt.plot(cms, ecls, linewidth=2)
    plt.xlabel("Curb mass CM (kg)")
    plt.ylabel("ECL (kWh/100 km)")
    plt.title("GB 36980.1-2025 ECL(CM)")
    plt.grid(alpha=0.3)
    path = FIG_DIR / "ecl_curve.png"
    plt.tight_layout()
    plt.savefig(path, dpi=160)
    plt.close()
    figure_paths.append(path)

    subset = [
        row for row in intervals
        if row["xb"] == 60.0 and row["combo"] in {"none", "CTP+CTB+CTC+aluminum_body"}
    ]
    labels = [f"{row['scenario']}\n{row['combo']}" for row in subset]
    values = [float(row["x_min"]) if row["x_min"] == row["x_min"] else 0.0 for row in subset]
    plt.figure(figsize=(8, 4))
    plt.bar(labels, values)
    plt.ylabel("Minimum feasible capacity (kWh)")
    plt.title("Capacity intervals, xb=60 scenario")
    plt.xticks(rotation=30, ha="right")
    plt.tight_layout()
    path = FIG_DIR / "capacity_interval_summary.png"
    plt.savefig(path, dpi=160)
    plt.close()
    figure_paths.append(path)

    if pareto_rows:
        plt.figure(figsize=(7, 4))
        plt.scatter(
            [float(row["total_cost"]) for row in pareto_rows],
            [float(row["compliance_margin"]) for row in pareto_rows],
            c=[float(row["reduction_kg"]) for row in pareto_rows],
            cmap="viridis",
        )
        plt.colorbar(label="Lightweight reduction (kg)")
        plt.xlabel("Total direct cost (yuan)")
        plt.ylabel("Compliance margin (kWh/100 km)")
        plt.title("Pareto front: cost vs compliance margin")
        plt.grid(alpha=0.3)
        plt.tight_layout()
        path = FIG_DIR / "pareto_cost_compliance.png"
        plt.savefig(path, dpi=160)
        plt.close()
        figure_paths.append(path)

    sens_summary = {}
    for row in sensitivity_rows:
        parameter = str(row["parameter"])
        delta = row["cost_delta_from_base"]
        if isinstance(delta, float) and not math.isnan(delta):
            sens_summary.setdefault(parameter, 0.0)
            sens_summary[parameter] = max(sens_summary[parameter], abs(delta))
    if sens_summary:
        ordered = sorted(sens_summary.items(), key=lambda item: item[1])
        plt.figure(figsize=(7, 4))
        plt.barh([item[0] for item in ordered], [item[1] for item in ordered])
        plt.xlabel("Max absolute cost delta from base (yuan)")
        plt.title("One-at-a-time sensitivity")
        plt.tight_layout()
        path = FIG_DIR / "sensitivity_cost_tornado.png"
        plt.savefig(path, dpi=160)
        plt.close()
        figure_paths.append(path)

    feasible_best = [
        float(row["best_capacity"])
        for row in robustness_rows
        if row["feasible"] and not math.isnan(float(row["best_capacity"]))
    ]
    if feasible_best:
        plt.figure(figsize=(7, 4))
        plt.hist(feasible_best, bins=15, edgecolor="white")
        plt.xlabel("Best combined capacity (kWh)")
        plt.ylabel("Frequency")
        plt.title("Robustness sampling: best capacity distribution")
        plt.tight_layout()
        path = FIG_DIR / "robustness_best_capacity_hist.png"
        plt.savefig(path, dpi=160)
        plt.close()
        figure_paths.append(path)

    return figure_paths


def build_run_report(
    table_paths: list[Path],
    figure_paths: list[Path],
    best_rows: list[dict[str, object]],
    pareto_rows: list[dict[str, object]],
    robustness_summary: dict[str, object],
    missing_reference_files: list[str],
) -> str:
    top_best = best_rows[:8]
    top_pareto = pareto_rows[:8]

    lines = [
        "# 优化求解代码运行报告",
        "",
        "项目：`WZU2026_A_EV_Battery`",
        "",
        "脚本：`05_code/optimized_solver.py`",
        "",
        "定位：本报告记录正式求解脚本主流程运行结果。结果仍依赖情景参数，不是未经人工审核的最终论文结论。",
        "",
        "## 1. 参考文件状态",
        "",
    ]
    if missing_reference_files:
        lines.extend([f"- 缺失：`{item}`" for item in missing_reference_files])
        lines.append("- 已基于 `feasibility_check.py`、`feasibility_check_report.md` 和前序确认的路线逻辑继续实现。")
    else:
        lines.append("- 用户列出的参考文件均存在。")

    lines.extend([
        "",
        "## 2. 参数边界说明",
        "",
        "- `CM_b=1800 kg`、`E_b=12.0 kWh/100 km`、`alpha in [5,7]`、`gamma in [0.5,0.7]`、成本参数来自题面整理。",
        "- `x_b=55,60,65 kWh`、`eta`、`rho_city`、`rho_long` 是情景参数。",
        "- 轻量化技术包采用 0/100/150/200 kg 的情景减重；题面只给 100--200 kg 总减重范围，未拆分 CTP、CTB、CTC、全铝车身单项贡献。",
        "- 默认按普通车型口径计算 ECL，未擅自触发 1.03 或 1.20 修正。",
        "",
        "## 3. 主要输出表格",
        "",
    ])
    lines.extend([f"- `{path.relative_to(PROJECT_ROOT)}`" for path in table_paths])

    lines.extend([
        "",
        "## 4. 主要输出图表",
        "",
    ])
    lines.extend([f"- `{path.relative_to(PROJECT_ROOT)}`" for path in figure_paths])

    lines.extend([
        "",
        "## 5. 成本最低的代表性组合结果",
        "",
        markdown_table(
            ["xb", "combo", "x", "cost", "range_margin", "compliance_margin"],
            [
                [
                    row["xb"],
                    row["combo"],
                    row["capacity_kwh"],
                    row["total_cost"],
                    row["min_range_margin"],
                    row["compliance_margin"],
                ]
                for row in top_best
            ],
        ),
        "",
        "## 6. Pareto 前沿样例",
        "",
        markdown_table(
            ["xb", "combo", "x", "cost", "range_margin", "compliance_margin"],
            [
                [
                    row["xb"],
                    row["combo"],
                    row["capacity_kwh"],
                    row["total_cost"],
                    row["min_range_margin"],
                    row["compliance_margin"],
                ]
                for row in top_pareto
            ],
        ),
        "",
        "## 7. 鲁棒性抽样摘要",
        "",
        markdown_table(
            ["Metric", "Value"],
            [[key, value] for key, value in robustness_summary.items()],
        ),
        "",
        "## 8. 运行结论",
        "",
        "- 主流程已跑通，生成了容量区间、技术组合比较、Pareto、敏感性和鲁棒性输出。",
        "- 当前结果可用于人工审核模型方向和结果形态。",
        "- 进入论文结果前，仍需人工确认 `eta`、`rho_s`、`x_b`、轻量化技术包情景和车型分类边界。",
        "",
    ])
    return "\n".join(lines)


# =============================================================================
# Main workflow
# =============================================================================


def main() -> None:
    ensure_dirs()
    combos = build_tech_combos()
    params = EvalParams()

    missing_reference_files = []
    for rel_path in [
        "04_models/optimized_model_formula_version.md",
        "03_notes/final_optimized_route.md",
    ]:
        if not (PROJECT_ROOT / rel_path).exists():
            missing_reference_files.append(rel_path)

    all_rows: list[dict[str, object]] = []
    intervals: list[dict[str, object]] = []
    for xb in XB_VALUES:
        for combo in combos:
            for scenario_name in SCENARIOS:
                intervals.append(find_capacity_interval(xb, combo, scenario_name, params))
                for capacity in capacity_grid():
                    all_rows.append(evaluate_design(capacity, xb, combo, scenario_name, params))

    combined_rows = [
        evaluate_combined_design(capacity, xb, combo, params)
        for xb in XB_VALUES
        for combo in combos
        for capacity in capacity_grid()
    ]
    feasible_combined = [row for row in combined_rows if row["feasible"]]
    best_by_xb = []
    for xb in XB_VALUES:
        candidates = [row for row in feasible_combined if row["xb"] == xb]
        if candidates:
            best_by_xb.append(min(candidates, key=lambda row: (float(row["total_cost"]), float(row["capacity_kwh"]))))

    pareto_rows = non_dominated([row for row in combined_rows if row["xb"] == 60.0])
    sensitivity_rows = sensitivity_analysis(combos)
    robustness_rows, robustness_summary = robustness_sampling(combos)

    table_paths = [
        TABLE_DIR / "optimized_all_designs.csv",
        TABLE_DIR / "capacity_intervals.csv",
        TABLE_DIR / "combined_designs.csv",
        TABLE_DIR / "best_combined_by_xb.csv",
        TABLE_DIR / "pareto_front_xb60.csv",
        TABLE_DIR / "sensitivity_analysis.csv",
        TABLE_DIR / "robustness_samples.csv",
        TABLE_DIR / "robustness_summary.csv",
    ]
    write_csv(table_paths[0], all_rows)
    write_csv(table_paths[1], intervals)
    write_csv(table_paths[2], combined_rows)
    write_csv(table_paths[3], best_by_xb)
    write_csv(table_paths[4], pareto_rows)
    write_csv(table_paths[5], sensitivity_rows)
    write_csv(table_paths[6], robustness_rows)
    write_csv(table_paths[7], [robustness_summary])

    figure_paths = create_figures(intervals, pareto_rows, sensitivity_rows, robustness_rows)
    report = build_run_report(
        table_paths,
        figure_paths,
        best_by_xb,
        pareto_rows,
        robustness_summary,
        missing_reference_files,
    )
    RUN_REPORT_PATH.write_text(report, encoding="utf-8")
    print(f"Optimized solver completed. Report written to: {RUN_REPORT_PATH}")


if __name__ == "__main__":
    main()
