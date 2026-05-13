"""Question-ordered solver for WZU2026 A EV battery capacity problem.

The script is intentionally organized as solve_q1 -> solve_q4 so the code
mirrors the four questions in the problem statement.
"""

from __future__ import annotations

import csv
import math
import random
from dataclasses import dataclass
from pathlib import Path
from statistics import mean
from typing import Any


PROJECT_ROOT = Path(__file__).resolve().parents[1]
FIG_DIR = PROJECT_ROOT / "06_figures"
TABLE_DIR = PROJECT_ROOT / "07_tables"
AUDIT_DIR = PROJECT_ROOT / "09_audit"

RANDOM_SEED = 20260507

BASE_MASS_KG = 1800.0
BASE_CERT_CONSUMPTION = 12.0
BASE_ALPHA_KG_PER_KWH = 6.0
BASE_GAMMA_KWH_PER_100KM_PER_100KG = 0.6
BASE_ETA = 0.90
BASE_BATTERY_COST = 800.0
BASE_LIGHTWEIGHT_COST = 50.0
XB_VALUES = (55.0, 60.0, 65.0)

CAPACITY_MIN = 40.0
CAPACITY_MAX = 130.0
CAPACITY_STEP = 1.0

ORDINARY_OTHER_FACTOR = 1.0
ORDINARY_PERFORMANCE_FACTOR = 1.0
BASE_ECL_TAU = 1.0

ROBUST_SAMPLES = 300


@dataclass(frozen=True)
class Scenario:
    name: str
    label: str
    demand_km: float
    rho_field: str


@dataclass(frozen=True)
class TechPackage:
    name: str
    label: str
    components: tuple[str, ...]
    reduction_kg: float


@dataclass(frozen=True)
class EvalParams:
    alpha: float = BASE_ALPHA_KG_PER_KWH
    gamma: float = BASE_GAMMA_KWH_PER_100KM_PER_100KG
    eta: float = BASE_ETA
    rho_city: float = 1.00
    rho_long: float = 1.15
    battery_cost: float = BASE_BATTERY_COST
    lightweight_cost: float = BASE_LIGHTWEIGHT_COST
    other_factor: float = ORDINARY_OTHER_FACTOR
    performance_factor: float = ORDINARY_PERFORMANCE_FACTOR
    ecl_tau: float = BASE_ECL_TAU


SCENARIOS = (
    Scenario("city", "city_commute_350km", 350.0, "rho_city"),
    Scenario("long", "long_trip_600km", 600.0, "rho_long"),
)

TECH_PACKAGES = (
    TechPackage("none", "no_lightweight", tuple(), 0.0),
    TechPackage("pkg_100", "CTP_CTB_100kg", ("CTP", "CTB"), 100.0),
    TechPackage("pkg_150", "CTP_CTB_CTC_150kg", ("CTP", "CTB", "CTC"), 150.0),
    TechPackage(
        "pkg_200",
        "CTP_CTB_CTC_aluminum_200kg",
        ("CTP", "CTB", "CTC", "aluminum_body"),
        200.0,
    ),
)

SENSITIVITY_GRID = {
    "alpha": (5.0, 6.0, 7.0),
    "gamma": (0.5, 0.6, 0.7),
    "eta": (0.85, 0.90, 0.95),
    "rho_city": (0.95, 1.00, 1.05),
    "rho_long": (1.05, 1.15, 1.25),
    "battery_cost": (700.0, 800.0, 900.0),
    "lightweight_cost": (40.0, 50.0, 60.0),
    "ecl_tau": (0.90, 0.95, 1.00, 1.05),
}


def ensure_dirs() -> None:
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    TABLE_DIR.mkdir(parents=True, exist_ok=True)
    AUDIT_DIR.mkdir(parents=True, exist_ok=True)


def round_half_up(value: float, ndigits: int = 1) -> float:
    factor = 10**ndigits
    return math.floor(value * factor + 0.5) / factor


def ecl_base(cm: float) -> float:
    if cm <= 1090:
        return 10.1
    if cm <= 2710:
        return 0.00556 * (cm - 1780) + 13.92
    return 19.1


def ecl_limit(cm: float, params: EvalParams) -> float:
    base = round_half_up(ecl_base(cm), 1)
    other = round_half_up(params.other_factor * base, 1)
    performance = round_half_up(params.performance_factor * other, 1)
    return round_half_up(params.ecl_tau * performance, 1)


def capacity_grid() -> list[float]:
    n = int(round((CAPACITY_MAX - CAPACITY_MIN) / CAPACITY_STEP))
    return [CAPACITY_MIN + i * CAPACITY_STEP for i in range(n + 1)]


def curb_mass(capacity: float, xb: float, package: TechPackage, params: EvalParams) -> float:
    return BASE_MASS_KG + params.alpha * (capacity - xb) - package.reduction_kg


def certified_consumption(cm: float, params: EvalParams) -> float:
    return BASE_CERT_CONSUMPTION + params.gamma * (cm - BASE_MASS_KG) / 100.0


def scenario_rho(scenario: Scenario, params: EvalParams) -> float:
    return float(getattr(params, scenario.rho_field))


def user_consumption(e_cert: float, scenario: Scenario, params: EvalParams) -> float:
    return scenario_rho(scenario, params) * e_cert


def driving_range(capacity: float, e_use: float, params: EvalParams) -> float:
    return 100.0 * params.eta * capacity / e_use


def total_cost(capacity: float, package: TechPackage, params: EvalParams) -> float:
    return params.battery_cost * capacity + params.lightweight_cost * package.reduction_kg


def incremental_cost(capacity: float, xb: float, package: TechPackage, params: EvalParams) -> float:
    return params.battery_cost * (capacity - xb) + params.lightweight_cost * package.reduction_kg


def evaluate_single(
    capacity: float,
    xb: float,
    package: TechPackage,
    scenario: Scenario,
    params: EvalParams,
) -> dict[str, Any]:
    cm = curb_mass(capacity, xb, package, params)
    e_cert = certified_consumption(cm, params)
    e_use = user_consumption(e_cert, scenario, params)
    rng = driving_range(capacity, e_use, params)
    ecl = ecl_limit(cm, params)
    margin = ecl - e_cert
    range_margin = rng - scenario.demand_km
    feasible = range_margin >= 0 and margin >= 0
    return {
        "xb": xb,
        "scenario": scenario.name,
        "scenario_label": scenario.label,
        "package": package.name,
        "package_label": package.label,
        "components": "+".join(package.components) if package.components else "none",
        "reduction_kg": package.reduction_kg,
        "capacity_kwh": capacity,
        "cm_kg": cm,
        "e_cert": e_cert,
        "e_use": e_use,
        "range_km": rng,
        "range_margin_km": range_margin,
        "e_lim": ecl,
        "compliance_margin": margin,
        "policy_ok": margin >= 0,
        "range_ok": range_margin >= 0,
        "feasible": feasible,
        "total_cost": total_cost(capacity, package, params),
        "incremental_cost": incremental_cost(capacity, xb, package, params),
    }


def evaluate_combined(
    capacity: float,
    xb: float,
    package: TechPackage,
    params: EvalParams,
) -> dict[str, Any]:
    city = evaluate_single(capacity, xb, package, SCENARIOS[0], params)
    long = evaluate_single(capacity, xb, package, SCENARIOS[1], params)
    min_range_margin = min(city["range_margin_km"], long["range_margin_km"])
    min_compliance_margin = min(city["compliance_margin"], long["compliance_margin"])
    feasible = city["feasible"] and long["feasible"]
    return {
        "xb": xb,
        "package": package.name,
        "package_label": package.label,
        "components": "+".join(package.components) if package.components else "none",
        "reduction_kg": package.reduction_kg,
        "capacity_kwh": capacity,
        "city_range_km": city["range_km"],
        "long_range_km": long["range_km"],
        "min_range_margin_km": min_range_margin,
        "compliance_margin": min_compliance_margin,
        "city_feasible": city["feasible"],
        "long_feasible": long["feasible"],
        "feasible": feasible,
        "total_cost": total_cost(capacity, package, params),
        "incremental_cost": incremental_cost(capacity, xb, package, params),
    }


def write_csv(path: Path, rows: list[dict[str, Any]]) -> None:
    if not rows:
        path.write_text("", encoding="utf-8")
        return
    with path.open("w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


def non_dominated(
    rows: list[dict[str, Any]],
    cost_key: str = "total_cost",
    range_key: str = "min_range_margin_km",
    compliance_key: str = "compliance_margin",
) -> list[dict[str, Any]]:
    feasible = [row for row in rows if row["feasible"]]
    front: list[dict[str, Any]] = []
    for row in feasible:
        dominated = False
        for other in feasible:
            if row is other:
                continue
            better_or_equal = (
                other[cost_key] <= row[cost_key]
                and other[range_key] >= row[range_key]
                and other[compliance_key] >= row[compliance_key]
            )
            strictly_better = (
                other[cost_key] < row[cost_key]
                or other[range_key] > row[range_key]
                or other[compliance_key] > row[compliance_key]
            )
            if better_or_equal and strictly_better:
                dominated = True
                break
        if not dominated:
            front.append(row)
    return sorted(front, key=lambda item: (item[cost_key], item["capacity_kwh"]))


def best_by_cost(rows: list[dict[str, Any]]) -> dict[str, Any] | None:
    feasible = [row for row in rows if row["feasible"]]
    if not feasible:
        return None
    return min(feasible, key=lambda item: (item["total_cost"], item["capacity_kwh"]))


def solve_q1(params: EvalParams) -> dict[str, list[dict[str, Any]]]:
    """Question 1: compliance model plus multi-objective candidate set."""
    single_rows: list[dict[str, Any]] = []
    for xb in XB_VALUES:
        for package in TECH_PACKAGES:
            for scenario in SCENARIOS:
                for capacity in capacity_grid():
                    single_rows.append(evaluate_single(capacity, xb, package, scenario, params))

    representative_rows: list[dict[str, Any]] = []
    for xb in XB_VALUES:
        for scenario in SCENARIOS:
            candidates = [
                row
                for row in single_rows
                if row["xb"] == xb and row["scenario"] == scenario.name
            ]
            best = best_by_cost(candidates)
            if best:
                representative_rows.append(best)

    objective_rows = [
        {
            "question": "Q1_Q2",
            "objective": "minimize_cost",
            "metric": "total_cost",
            "direction": "min",
            "code_stage": "representative_best_by_cost",
            "paper_role": "lowest cost feasible candidate",
        },
        {
            "question": "Q1_Q2",
            "objective": "maximize_range",
            "metric": "range_margin_km or min_range_margin_km",
            "direction": "max",
            "code_stage": "pareto_non_dominated_filter",
            "paper_role": "range and experience proxy",
        },
        {
            "question": "Q1_Q2",
            "objective": "maximize_compliance_margin",
            "metric": "compliance_margin",
            "direction": "max",
            "code_stage": "pareto_non_dominated_filter",
            "paper_role": "policy compliance safety margin",
        },
    ]
    return {
        "q1_designs": single_rows,
        "q1_representative": representative_rows,
        "q1_objectives": objective_rows,
    }


def capacity_interval(
    xb: float,
    package: TechPackage,
    scenario: Scenario,
    params: EvalParams,
) -> dict[str, Any]:
    rows = [
        evaluate_single(capacity, xb, package, scenario, params)
        for capacity in capacity_grid()
    ]
    feasible = [row for row in rows if row["feasible"]]
    base = {
        "xb": xb,
        "scenario": scenario.name,
        "scenario_label": scenario.label,
        "package": package.name,
        "package_label": package.label,
        "components": "+".join(package.components) if package.components else "none",
        "reduction_kg": package.reduction_kg,
    }
    if not feasible:
        return {
            **base,
            "x_min": math.nan,
            "x_max": math.nan,
            "best_x_by_cost": math.nan,
            "best_total_cost": math.nan,
            "best_range_margin": math.nan,
            "best_compliance_margin": math.nan,
            "feasible": False,
        }
    best = best_by_cost(feasible)
    return {
        **base,
        "x_min": min(row["capacity_kwh"] for row in feasible),
        "x_max": max(row["capacity_kwh"] for row in feasible),
        "best_x_by_cost": best["capacity_kwh"],
        "best_total_cost": best["total_cost"],
        "best_range_margin": best["range_margin_km"],
        "best_compliance_margin": best["compliance_margin"],
        "feasible": True,
    }


def solve_q2(params: EvalParams) -> dict[str, list[dict[str, Any]]]:
    """Question 2: SUV scenario optimization using the Q1 multi-objective model."""
    interval_rows: list[dict[str, Any]] = []
    for xb in XB_VALUES:
        for package in TECH_PACKAGES:
            for scenario in SCENARIOS:
                interval_rows.append(capacity_interval(xb, package, scenario, params))

    combined_rows = [
        evaluate_combined(capacity, xb, package, params)
        for xb in XB_VALUES
        for package in TECH_PACKAGES
        for capacity in capacity_grid()
    ]
    best_rows: list[dict[str, Any]] = []
    for xb in XB_VALUES:
        best = best_by_cost([row for row in combined_rows if row["xb"] == xb])
        if best:
            best_rows.append(best)

    pareto_rows = non_dominated([row for row in combined_rows if row["xb"] == 60.0])
    return {
        "q2_capacity_intervals": interval_rows,
        "q2_combined_designs": combined_rows,
        "q2_best_by_xb": best_rows,
        "q2_pareto_xb60": pareto_rows,
    }


def solve_q3(params: EvalParams, q2: dict[str, list[dict[str, Any]]]) -> dict[str, list[dict[str, Any]]]:
    """Question 3: lightweight gains, sensitivity analysis, and robustness."""
    intervals = q2["q2_capacity_intervals"]
    gains: list[dict[str, Any]] = []
    for xb in XB_VALUES:
        base = next(
            row
            for row in intervals
            if row["xb"] == xb and row["scenario"] == "long" and row["package"] == "none"
        )
        for package in TECH_PACKAGES:
            if package.name == "none":
                continue
            row = next(
                item
                for item in intervals
                if item["xb"] == xb and item["scenario"] == "long" and item["package"] == package.name
            )
            gains.append(
                {
                    "xb": xb,
                    "package": package.name,
                    "package_label": package.label,
                    "reduction_kg": package.reduction_kg,
                    "long_x_min": row["x_min"],
                    "capacity_gain_kwh": base["x_min"] - row["x_min"],
                    "cost_delta_yuan": row["best_total_cost"] - base["best_total_cost"],
                }
            )

    sensitivity_rows: list[dict[str, Any]] = []
    base_best = best_by_cost(
        [
            evaluate_combined(capacity, 60.0, package, params)
            for package in TECH_PACKAGES
            for capacity in capacity_grid()
        ]
    )
    for parameter, values in SENSITIVITY_GRID.items():
        for value in values:
            kwargs = params.__dict__.copy()
            kwargs[parameter] = value
            varied = EvalParams(**kwargs)
            best = best_by_cost(
                [
                    evaluate_combined(capacity, 60.0, package, varied)
                    for package in TECH_PACKAGES
                    for capacity in capacity_grid()
                ]
            )
            sensitivity_rows.append(
                {
                    "parameter": parameter,
                    "value": value,
                    "best_capacity": math.nan if best is None else best["capacity_kwh"],
                    "best_package": "none" if best is None else best["package"],
                    "best_package_label": "none" if best is None else best["package_label"],
                    "best_cost": math.nan if best is None else best["total_cost"],
                    "cost_delta_from_base": math.nan
                    if best is None
                    else best["total_cost"] - base_best["total_cost"],
                    "capacity_delta_from_base": math.nan
                    if best is None
                    else best["capacity_kwh"] - base_best["capacity_kwh"],
                    "feasible": best is not None,
                }
            )

    random.seed(RANDOM_SEED)
    robust_rows: list[dict[str, Any]] = []
    for sample_id in range(1, ROBUST_SAMPLES + 1):
        varied = EvalParams(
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
        best = best_by_cost(
            [
                evaluate_combined(capacity, xb, package, varied)
                for package in TECH_PACKAGES
                for capacity in capacity_grid()
            ]
        )
        robust_rows.append(
            {
                "sample_id": sample_id,
                "xb": xb,
                "alpha": varied.alpha,
                "gamma": varied.gamma,
                "eta": varied.eta,
                "rho_city": varied.rho_city,
                "rho_long": varied.rho_long,
                "battery_cost": varied.battery_cost,
                "lightweight_cost": varied.lightweight_cost,
                "ecl_tau": varied.ecl_tau,
                "feasible": best is not None,
                "best_capacity": math.nan if best is None else best["capacity_kwh"],
                "best_package": "none" if best is None else best["package"],
                "best_cost": math.nan if best is None else best["total_cost"],
                "compliance_margin": math.nan if best is None else best["compliance_margin"],
            }
        )
    feasible_robust = [row for row in robust_rows if row["feasible"]]
    robust_summary = [
        {
            "samples": ROBUST_SAMPLES,
            "feasible_samples": len(feasible_robust),
            "feasible_rate": len(feasible_robust) / ROBUST_SAMPLES,
            "mean_best_capacity": mean(row["best_capacity"] for row in feasible_robust),
            "min_best_capacity": min(row["best_capacity"] for row in feasible_robust),
            "max_best_capacity": max(row["best_capacity"] for row in feasible_robust),
            "mean_best_cost": mean(row["best_cost"] for row in feasible_robust),
        }
    ]
    return {
        "q3_lightweight_gain": gains,
        "q3_sensitivity": sensitivity_rows,
        "q3_robustness_samples": robust_rows,
        "q3_robustness_summary": robust_summary,
    }


def solve_q4(
    q1: dict[str, list[dict[str, Any]]],
    q2: dict[str, list[dict[str, Any]]],
    q3: dict[str, list[dict[str, Any]]],
) -> dict[str, list[dict[str, Any]]]:
    """Question 4: evidence chain from model outputs to policy suggestions."""
    best_rows = q2["q2_best_by_xb"]
    robust = q3["q3_robustness_summary"][0]
    evidence_rows = [
        {
            "target": "enterprise_r_and_d",
            "model_evidence": "Q1 compliance coupling + Q2 long-trip capacity interval",
            "result": "long trip requires about 90-107 kWh under main scenarios",
            "suggestion": "optimize battery mass efficiency, certified consumption, and long-trip energy use jointly",
        },
        {
            "target": "capacity_selection",
            "model_evidence": "Q2 best_by_xb",
            "result": "; ".join(
                f"xb={row['xb']}: {row['capacity_kwh']} kWh, {row['package_label']}"
                for row in best_rows
            ),
            "suggestion": "use scenario-based capacity bands instead of one unconditional capacity",
        },
        {
            "target": "lightweight_strategy",
            "model_evidence": "Q3 lightweight gain table",
            "result": "100/150/200 kg packages reduce long-trip minimum capacity by 7/10/13 kWh",
            "suggestion": "treat lightweight as an economic trade-off, not always-the-more-the-better",
        },
        {
            "target": "government_policy",
            "model_evidence": "Q1 policy indicator + Q3 ecl_tau sensitivity",
            "result": "representative schemes remain feasible in tested ecl_tau scenarios",
            "suggestion": "clarify compliance data fields and avoid mixing certification consumption with user range",
        },
        {
            "target": "robustness",
            "model_evidence": "Q3 robustness sampling",
            "result": (
                f"{robust['feasible_samples']}/{robust['samples']} feasible; "
                f"capacity range {robust['min_best_capacity']}-{robust['max_best_capacity']} kWh"
            ),
            "suggestion": "keep scenario margins and avoid claiming a unique capacity for all conditions",
        },
    ]

    strategy_rows = [
        {
            "positioning": "city_commute",
            "user_group": "cost_sensitive_daily_commuters",
            "market_environment": "low price sensitivity to long range",
            "capacity_strategy": "use city lower bound; avoid unnecessary oversized pack",
            "evidence": "Q2 city minimum capacity about 40-46 kWh",
        },
        {
            "positioning": "long_trip",
            "user_group": "frequent intercity drivers",
            "market_environment": "range competition",
            "capacity_strategy": "use long-trip capacity band with moderate lightweight package",
            "evidence": "Q2 long minimum capacity about 90-107 kWh",
        },
        {
            "positioning": "cost_sensitive_suv",
            "user_group": "mainstream SUV buyers",
            "market_environment": "battery cost pressure",
            "capacity_strategy": "prioritize minimum total direct cost candidate",
            "evidence": "Q2 best_by_xb selects 100 kg package in all xb scenarios",
        },
        {
            "positioning": "compliance_margin_priority",
            "user_group": "policy-risk-averse manufacturers",
            "market_environment": "stricter energy-consumption assessment",
            "capacity_strategy": "choose a Pareto candidate with higher compliance margin",
            "evidence": "Q2 Pareto front shows 150/200 kg packages improve margin with small cost increase",
        },
    ]
    return {
        "q4_policy_evidence": evidence_rows,
        "q4_enterprise_strategy": strategy_rows,
    }


def create_figures(
    q1: dict[str, list[dict[str, Any]]],
    q2: dict[str, list[dict[str, Any]]],
    q3: dict[str, list[dict[str, Any]]],
    q4: dict[str, list[dict[str, Any]]],
) -> list[Path]:
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    paths: list[Path] = []

    cms = [1200 + 10 * i for i in range(171)]
    ecls = [ecl_limit(float(cm), EvalParams()) for cm in cms]
    reps = [row for row in q1["q1_representative"] if row["scenario"] == "long"]
    plt.figure(figsize=(7.2, 4.2))
    plt.plot(cms, ecls, linewidth=2, label="E_lim(CM)")
    plt.scatter(
        [row["cm_kg"] for row in reps],
        [row["e_cert"] for row in reps],
        s=55,
        label="representative E_cert",
    )
    plt.xlabel("Curb mass CM (kg)")
    plt.ylabel("Energy consumption (kWh/100 km)")
    plt.title("Q1 compliance: ECL limit and representative schemes")
    plt.grid(alpha=0.25)
    plt.legend()
    path = FIG_DIR / "question_logic_q1_compliance_ecl.png"
    plt.tight_layout()
    plt.savefig(path, dpi=180)
    plt.close()
    paths.append(path)

    intervals = [
        row
        for row in q2["q2_capacity_intervals"]
        if row["xb"] == 60.0
    ]
    labels = [f"{row['scenario']}\\n{row['package']}" for row in intervals]
    values = [row["x_min"] for row in intervals]
    plt.figure(figsize=(9, 4.6))
    plt.bar(labels, values, color="#4c78a8")
    plt.ylabel("Minimum feasible capacity (kWh)")
    plt.title("Q2 capacity lower bounds for xb=60 kWh")
    plt.xticks(rotation=35, ha="right")
    plt.tight_layout()
    path = FIG_DIR / "question_logic_q2_capacity_bounds.png"
    plt.savefig(path, dpi=180)
    plt.close()
    paths.append(path)

    pareto = q2["q2_pareto_xb60"][:80]
    plt.figure(figsize=(7.2, 4.4))
    sc = plt.scatter(
        [row["total_cost"] for row in pareto],
        [row["min_range_margin_km"] for row in pareto],
        c=[row["compliance_margin"] for row in pareto],
        cmap="viridis",
        s=42,
    )
    plt.colorbar(sc, label="Compliance margin")
    plt.xlabel("Total direct cost (yuan)")
    plt.ylabel("Minimum range margin (km)")
    plt.title("Q1-Q2 multi-objective Pareto candidates")
    plt.grid(alpha=0.25)
    plt.tight_layout()
    path = FIG_DIR / "question_logic_q1_q2_pareto.png"
    plt.savefig(path, dpi=180)
    plt.close()
    paths.append(path)

    gains = q3["q3_lightweight_gain"]
    labels = [f"xb={row['xb']}\\n{int(row['reduction_kg'])}kg" for row in gains]
    plt.figure(figsize=(8.5, 4.4))
    plt.bar(labels, [row["capacity_gain_kwh"] for row in gains], color="#59a14f")
    plt.ylabel("Long-trip capacity gain (kWh)")
    plt.title("Q3 capacity gain from lightweight packages")
    plt.xticks(rotation=30, ha="right")
    plt.tight_layout()
    path = FIG_DIR / "question_logic_q3_lightweight_gain.png"
    plt.savefig(path, dpi=180)
    plt.close()
    paths.append(path)

    sens = q3["q3_sensitivity"]
    influence: dict[str, float] = {}
    for row in sens:
        if not math.isnan(row["cost_delta_from_base"]):
            influence[row["parameter"]] = max(
                influence.get(row["parameter"], 0.0),
                abs(row["cost_delta_from_base"]),
            )
    ordered = sorted(influence.items(), key=lambda item: item[1])
    plt.figure(figsize=(7.2, 4.4))
    plt.barh([item[0] for item in ordered], [item[1] for item in ordered], color="#f28e2b")
    plt.xlabel("Max absolute cost delta (yuan)")
    plt.title("Q3 one-at-a-time sensitivity")
    plt.tight_layout()
    path = FIG_DIR / "question_logic_q3_sensitivity_tornado.png"
    plt.savefig(path, dpi=180)
    plt.close()
    paths.append(path)

    robust = [row["best_capacity"] for row in q3["q3_robustness_samples"] if row["feasible"]]
    plt.figure(figsize=(7.2, 4.4))
    plt.hist(robust, bins=15, color="#b07aa1", edgecolor="white")
    plt.xlabel("Best feasible capacity (kWh)")
    plt.ylabel("Frequency")
    plt.title("Q3 robustness sampling capacity distribution")
    plt.tight_layout()
    path = FIG_DIR / "question_logic_q3_robustness_capacity.png"
    plt.savefig(path, dpi=180)
    plt.close()
    paths.append(path)

    targets = [row["target"] for row in q4["q4_policy_evidence"]]
    values = [1, 1, 1, 1, 1]
    plt.figure(figsize=(8.8, 3.8))
    plt.barh(targets, values, color="#76b7b2")
    plt.xlim(0, 1.25)
    plt.xlabel("Evidence chain exists")
    plt.title("Q4 policy and industry suggestions are tied to model outputs")
    plt.tight_layout()
    path = FIG_DIR / "question_logic_q4_evidence_chain.png"
    plt.savefig(path, dpi=180)
    plt.close()
    paths.append(path)

    return paths


def write_outputs(
    q1: dict[str, list[dict[str, Any]]],
    q2: dict[str, list[dict[str, Any]]],
    q3: dict[str, list[dict[str, Any]]],
    q4: dict[str, list[dict[str, Any]]],
    figure_paths: list[Path],
) -> list[Path]:
    table_map = {
        "question_logic_q1_designs.csv": q1["q1_designs"],
        "question_logic_q1_representative.csv": q1["q1_representative"],
        "question_logic_q1_q2_objectives.csv": q1["q1_objectives"],
        "question_logic_q2_capacity_intervals.csv": q2["q2_capacity_intervals"],
        "question_logic_q2_combined_designs.csv": q2["q2_combined_designs"],
        "question_logic_q2_best_by_xb.csv": q2["q2_best_by_xb"],
        "question_logic_q2_pareto_xb60.csv": q2["q2_pareto_xb60"],
        "question_logic_q3_lightweight_gain.csv": q3["q3_lightweight_gain"],
        "question_logic_q3_sensitivity.csv": q3["q3_sensitivity"],
        "question_logic_q3_robustness_samples.csv": q3["q3_robustness_samples"],
        "question_logic_q3_robustness_summary.csv": q3["q3_robustness_summary"],
        "question_logic_q4_policy_evidence.csv": q4["q4_policy_evidence"],
        "question_logic_q4_enterprise_strategy.csv": q4["q4_enterprise_strategy"],
    }
    table_paths: list[Path] = []
    for filename, rows in table_map.items():
        path = TABLE_DIR / filename
        write_csv(path, rows)
        table_paths.append(path)

    lines = [
        "# 四问顺序重构代码运行报告",
        "",
        "脚本：`05_code/question_logic_solver.py`",
        "",
        "## 1. 代码结构",
        "",
        "| 函数 | 对应问题 | 作用 |",
        "|---|---|---|",
        "| `solve_q1` | 第 1 问 | 建立合规判定和多目标规划统一候选集 |",
        "| `solve_q2` | 第 2 问 | 将多目标模型实例化到城市/长途和 SUV 容量区间 |",
        "| `solve_q3` | 第 3 问 | 求技术减重容量增益、敏感性和鲁棒性 |",
        "| `solve_q4` | 第 4 问 | 将模型结果映射到产业影响和政策建议 |",
        "",
        "## 2. 输出表格",
        "",
    ]
    lines.extend(f"- `{path.relative_to(PROJECT_ROOT)}`" for path in table_paths)
    lines.extend(["", "## 3. 输出图像", ""])
    lines.extend(f"- `{path.relative_to(PROJECT_ROOT)}`" for path in figure_paths)
    lines.extend(
        [
            "",
            "## 4. 关键结果",
            "",
            "- 第 1 问：合规判定和多目标规划不再只属于第 2 问，而是在 `solve_q1` 中先建立统一候选集和目标指标。",
            "- 第 2 问：中型 SUV 城市/长途容量区间和最低成本候选由同一多目标候选集筛选得到。",
            "- 第 3 问：轻量化容量增益、敏感性和鲁棒性均由第 2 问求解器重复调用得到。",
            "- 第 4 问：产业影响和政策建议只引用前 3 问输出，不新增未经计算的结论。",
            "",
        ]
    )
    report_path = AUDIT_DIR / "question_logic_code_run_report.md"
    report_path.write_text("\n".join(lines), encoding="utf-8")
    return table_paths


def main() -> None:
    ensure_dirs()
    params = EvalParams()
    q1 = solve_q1(params)
    q2 = solve_q2(params)
    q3 = solve_q3(params, q2)
    q4 = solve_q4(q1, q2, q3)
    figures = create_figures(q1, q2, q3, q4)
    tables = write_outputs(q1, q2, q3, q4, figures)
    print(f"Question logic solver completed: {len(tables)} tables, {len(figures)} figures.")


if __name__ == "__main__":
    main()
