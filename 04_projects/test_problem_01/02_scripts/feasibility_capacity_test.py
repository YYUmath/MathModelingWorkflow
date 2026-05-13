"""Minimal feasibility tests for EV battery capacity policy adaptation.

This script intentionally keeps the model small:
- E1: energy-consumption limit function smoke test
- E2: feasible capacity interval for the given SUV
- E3: simple multi-objective recommendation inside the feasible interval
- E4: Pareto front smoke test
- E5: one-factor sensitivity smoke test
- E6: simulated vehicle batch smoke test

Inputs are taken from the OCR-based first reading of the problem statement.
The GB36980.1-2025 formula should be checked manually before formal use.
"""

from __future__ import annotations

import csv
from dataclasses import dataclass
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
TABLE_DIR = PROJECT_ROOT / "03_outputs" / "tables"


@dataclass(frozen=True)
class Scenario:
    name: str
    min_range_km: float


@dataclass(frozen=True)
class Candidate:
    scenario: str
    capacity_kwh: float
    curb_mass_kg: float
    consumption_kwh_per_100km: float
    limit_kwh_per_100km: float
    range_km: float
    cost_yuan: float
    compliance_margin: float
    feasible: bool
    score: float | None = None


@dataclass(frozen=True)
class VehicleCase:
    vehicle_id: str
    segment: str
    base_mass_kg: float
    base_consumption_kwh_per_100km: float
    lightweight_reduction_kg: float


def energy_limit_kwh_per_100km(curb_mass_kg: float) -> float:
    """OCR-based GB36980.1-2025 limit for a common BEV passenger car.

    Assumes the base case: less than three rows of seats and not AWD.
    """
    if curb_mass_kg <= 1090:
        value = 10.1
    elif curb_mass_kg <= 2710:
        value = 0.00556 * (curb_mass_kg - 1780) + 13.92
    else:
        value = 19.1
    return round(value, 1)


def evaluate_candidate(
    scenario: Scenario,
    capacity_kwh: float,
    base_mass_kg: float = 1800.0,
    base_consumption_kwh_per_100km: float = 12.0,
    base_capacity_kwh: float = 0.0,
    battery_mass_per_kwh: float = 6.0,
    consumption_increase_per_100kg: float = 0.6,
    lightweight_reduction_kg: float = 150.0,
    battery_price_yuan_per_kwh: float = 800.0,
    lightweight_cost_yuan_per_kg: float = 50.0,
    limit_multiplier: float = 1.0,
) -> Candidate:
    added_battery_mass = (capacity_kwh - base_capacity_kwh) * battery_mass_per_kwh
    curb_mass = base_mass_kg + added_battery_mass - lightweight_reduction_kg
    delta_mass_100kg = (curb_mass - base_mass_kg) / 100.0
    consumption = base_consumption_kwh_per_100km + delta_mass_100kg * consumption_increase_per_100kg
    consumption = max(consumption, 1e-6)
    limit = energy_limit_kwh_per_100km(curb_mass) * limit_multiplier
    vehicle_range = capacity_kwh / consumption * 100.0
    cost = (
        capacity_kwh * battery_price_yuan_per_kwh
        + lightweight_reduction_kg * lightweight_cost_yuan_per_kg
    )
    margin = limit - consumption
    feasible = vehicle_range >= scenario.min_range_km and margin >= 0
    return Candidate(
        scenario=scenario.name,
        capacity_kwh=capacity_kwh,
        curb_mass_kg=curb_mass,
        consumption_kwh_per_100km=consumption,
        limit_kwh_per_100km=limit,
        range_km=vehicle_range,
        cost_yuan=cost,
        compliance_margin=margin,
        feasible=feasible,
    )


def normalize(value: float, low: float, high: float) -> float:
    if abs(high - low) < 1e-12:
        return 0.0
    return (value - low) / (high - low)


def recommend(candidates: list[Candidate]) -> Candidate | None:
    feasible = [c for c in candidates if c.feasible]
    if not feasible:
        return None

    min_cost = min(c.cost_yuan for c in feasible)
    max_cost = max(c.cost_yuan for c in feasible)
    min_range = min(c.range_km for c in feasible)
    max_range = max(c.range_km for c in feasible)
    min_margin = min(c.compliance_margin for c in feasible)
    max_margin = max(c.compliance_margin for c in feasible)

    scored: list[Candidate] = []
    for c in feasible:
        cost_score = 1.0 - normalize(c.cost_yuan, min_cost, max_cost)
        range_score = normalize(c.range_km, min_range, max_range)
        margin_score = normalize(c.compliance_margin, min_margin, max_margin)
        score = 0.45 * cost_score + 0.30 * range_score + 0.25 * margin_score
        scored.append(Candidate(**{**c.__dict__, "score": score}))
    return max(scored, key=lambda c: c.score if c.score is not None else -1.0)


def is_dominated(candidate: Candidate, others: list[Candidate]) -> bool:
    """Check Pareto dominance with cost minimized, range and margin maximized."""
    for other in others:
        no_worse = (
            other.cost_yuan <= candidate.cost_yuan
            and other.range_km >= candidate.range_km
            and other.compliance_margin >= candidate.compliance_margin
        )
        strictly_better = (
            other.cost_yuan < candidate.cost_yuan
            or other.range_km > candidate.range_km
            or other.compliance_margin > candidate.compliance_margin
        )
        if no_worse and strictly_better:
            return True
    return False


def pareto_front(candidates: list[Candidate]) -> list[Candidate]:
    feasible = [c for c in candidates if c.feasible]
    return [c for c in feasible if not is_dominated(c, feasible)]


def capacity_grid(start: float = 20.0, stop: float = 120.0, step: float = 1.0) -> list[float]:
    count = int(round((stop - start) / step))
    return [round(start + i * step, 3) for i in range(count + 1)]


def write_csv(path: Path, rows: list[dict[str, object]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


def summarize_scenario(scenario: Scenario, candidates: list[Candidate]) -> dict[str, object]:
    scenario_candidates = [c for c in candidates if c.scenario == scenario.name]
    feasible = [c for c in scenario_candidates if c.feasible]
    best = recommend(scenario_candidates)
    return {
        "scenario": scenario.name,
        "min_required_range_km": scenario.min_range_km,
        "feasible_count": len(feasible),
        "min_feasible_capacity_kwh": round(min((c.capacity_kwh for c in feasible), default=0), 3),
        "max_feasible_capacity_kwh": round(max((c.capacity_kwh for c in feasible), default=0), 3),
        "recommended_capacity_kwh": round(best.capacity_kwh, 3) if best else "",
        "recommended_range_km": round(best.range_km, 3) if best else "",
        "recommended_consumption_kwh_per_100km": round(best.consumption_kwh_per_100km, 3) if best else "",
        "recommended_limit_kwh_per_100km": round(best.limit_kwh_per_100km, 3) if best else "",
        "recommended_margin": round(best.compliance_margin, 3) if best else "",
        "recommended_cost_yuan": round(best.cost_yuan, 3) if best else "",
        "recommended_score": round(best.score, 6) if best and best.score is not None else "",
    }


def build_candidates_for_params(
    scenarios: list[Scenario],
    capacities: list[float],
    **params: float,
) -> list[Candidate]:
    return [
        evaluate_candidate(scenario, capacity, **params)
        for scenario in scenarios
        for capacity in capacities
    ]


def sensitivity_rows(scenarios: list[Scenario], capacities: list[float]) -> list[dict[str, object]]:
    tests = [
        ("baseline", "baseline", 0, {}),
        ("battery_mass_per_kwh", "low", 5.0, {"battery_mass_per_kwh": 5.0}),
        ("battery_mass_per_kwh", "high", 7.0, {"battery_mass_per_kwh": 7.0}),
        ("lightweight_reduction_kg", "low", 100.0, {"lightweight_reduction_kg": 100.0}),
        ("lightweight_reduction_kg", "high", 200.0, {"lightweight_reduction_kg": 200.0}),
        (
            "consumption_increase_per_100kg",
            "low",
            0.5,
            {"consumption_increase_per_100kg": 0.5},
        ),
        (
            "consumption_increase_per_100kg",
            "high",
            0.7,
            {"consumption_increase_per_100kg": 0.7},
        ),
        ("battery_price_yuan_per_kwh", "low", 640.0, {"battery_price_yuan_per_kwh": 640.0}),
        ("battery_price_yuan_per_kwh", "high", 960.0, {"battery_price_yuan_per_kwh": 960.0}),
        ("limit_multiplier", "strict", 0.95, {"limit_multiplier": 0.95}),
        ("limit_multiplier", "loose", 1.05, {"limit_multiplier": 1.05}),
    ]

    rows: list[dict[str, object]] = []
    for parameter, level, value, params in tests:
        candidates = build_candidates_for_params(scenarios, capacities, **params)
        for scenario in scenarios:
            summary = summarize_scenario(scenario, candidates)
            rows.append(
                {
                    "parameter": parameter,
                    "level": level,
                    "value": value,
                    **summary,
                }
            )
    return rows


def simulated_vehicle_cases() -> list[VehicleCase]:
    return [
        VehicleCase("compact_01", "compact", 1450, 10.8, 100),
        VehicleCase("compact_02", "compact", 1550, 11.2, 120),
        VehicleCase("sedan_01", "sedan", 1650, 11.6, 130),
        VehicleCase("sedan_02", "sedan", 1750, 12.0, 150),
        VehicleCase("suv_mid_01", "mid_suv", 1800, 12.0, 150),
        VehicleCase("suv_mid_02", "mid_suv", 1950, 12.8, 160),
        VehicleCase("suv_large_01", "large_suv", 2150, 13.8, 180),
        VehicleCase("suv_large_02", "large_suv", 2300, 14.6, 200),
        VehicleCase("performance_01", "performance", 2100, 15.2, 160),
        VehicleCase("performance_02", "performance", 2450, 16.0, 200),
    ]


def batch_rows(scenarios: list[Scenario], capacities: list[float]) -> list[dict[str, object]]:
    rows: list[dict[str, object]] = []
    for vehicle in simulated_vehicle_cases():
        candidates = [
            evaluate_candidate(
                scenario,
                capacity,
                base_mass_kg=vehicle.base_mass_kg,
                base_consumption_kwh_per_100km=vehicle.base_consumption_kwh_per_100km,
                lightweight_reduction_kg=vehicle.lightweight_reduction_kg,
            )
            for scenario in scenarios
            for capacity in capacities
        ]
        for scenario in scenarios:
            summary = summarize_scenario(scenario, candidates)
            rows.append(
                {
                    "vehicle_id": vehicle.vehicle_id,
                    "segment": vehicle.segment,
                    "base_mass_kg": vehicle.base_mass_kg,
                    "base_consumption_kwh_per_100km": vehicle.base_consumption_kwh_per_100km,
                    "lightweight_reduction_kg": vehicle.lightweight_reduction_kg,
                    **summary,
                }
            )
    return rows


def main() -> None:
    scenarios = [
        Scenario("city_commute", 350.0),
        Scenario("long_distance", 600.0),
    ]
    capacities = capacity_grid()

    limit_rows = [
        {
            "test_mass_kg": mass,
            "limit_kwh_per_100km": energy_limit_kwh_per_100km(mass),
        }
        for mass in [1000, 1090, 1800, 2500, 2710, 2800]
    ]

    all_candidates = [
        evaluate_candidate(scenario, capacity)
        for scenario in scenarios
        for capacity in capacities
    ]

    candidate_rows = [
        {
            "scenario": c.scenario,
            "capacity_kwh": round(c.capacity_kwh, 3),
            "curb_mass_kg": round(c.curb_mass_kg, 3),
            "consumption_kwh_per_100km": round(c.consumption_kwh_per_100km, 3),
            "limit_kwh_per_100km": round(c.limit_kwh_per_100km, 3),
            "range_km": round(c.range_km, 3),
            "cost_yuan": round(c.cost_yuan, 3),
            "compliance_margin": round(c.compliance_margin, 3),
            "feasible": c.feasible,
        }
        for c in all_candidates
    ]

    summary_rows = [summarize_scenario(scenario, all_candidates) for scenario in scenarios]

    pareto_rows: list[dict[str, object]] = []
    for scenario in scenarios:
        scenario_candidates = [c for c in all_candidates if c.scenario == scenario.name]
        for c in pareto_front(scenario_candidates):
            pareto_rows.append(
                {
                    "scenario": c.scenario,
                    "capacity_kwh": round(c.capacity_kwh, 3),
                    "range_km": round(c.range_km, 3),
                    "cost_yuan": round(c.cost_yuan, 3),
                    "compliance_margin": round(c.compliance_margin, 3),
                    "consumption_kwh_per_100km": round(c.consumption_kwh_per_100km, 3),
                    "limit_kwh_per_100km": round(c.limit_kwh_per_100km, 3),
                }
            )

    sensitivity = sensitivity_rows(scenarios, capacities)
    batch = batch_rows(scenarios, capacities)

    write_csv(TABLE_DIR / "policy_limit_smoke_test.csv", limit_rows)
    write_csv(TABLE_DIR / "capacity_candidate_grid.csv", candidate_rows)
    write_csv(TABLE_DIR / "feasibility_summary.csv", summary_rows)
    write_csv(TABLE_DIR / "pareto_front_smoke_test.csv", pareto_rows)
    write_csv(TABLE_DIR / "parameter_sensitivity_smoke_test.csv", sensitivity)
    write_csv(TABLE_DIR / "simulated_vehicle_batch_test.csv", batch)

    print("Wrote:")
    print(TABLE_DIR / "policy_limit_smoke_test.csv")
    print(TABLE_DIR / "capacity_candidate_grid.csv")
    print(TABLE_DIR / "feasibility_summary.csv")
    print(TABLE_DIR / "pareto_front_smoke_test.csv")
    print(TABLE_DIR / "parameter_sensitivity_smoke_test.csv")
    print(TABLE_DIR / "simulated_vehicle_batch_test.csv")
    print("Summary:")
    for row in summary_rows:
        print(row)


if __name__ == "__main__":
    main()
