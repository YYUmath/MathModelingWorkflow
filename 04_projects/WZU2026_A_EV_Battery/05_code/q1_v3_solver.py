"""Question 1 v3 solver for the WZU2026 A EV battery project.

This script is intentionally self-contained and does not reuse older project
figures or solver outputs. It implements the current Q1 model:

1. GB 36980.1-2025 energy-consumption compliance;
2. pack energy density, curb mass, and energy-consumption-limit coupling;
3. engineering factors for safety, range, experience and performance
   indicators in the composite compliance margin;
4. scenario-specific feasible sets for city commute and long trip;
5. Pareto screening and a reproducible single-scheme recommendation rule;
6. academic-style figures and traceable CSV/Markdown outputs.

All values that are not directly specified by the problem are kept as scenario
parameters. They are not treated as factual vehicle test data.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib import font_manager


# ---------------------------------------------------------------------------
# Paths
# ---------------------------------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[1]
FIG_DIR = PROJECT_ROOT / "06_figures"
TABLE_DIR = PROJECT_ROOT / "07_tables"
AUDIT_DIR = PROJECT_ROOT / "09_audit"


# ---------------------------------------------------------------------------
# Problem and scenario parameters
# ---------------------------------------------------------------------------

BASE_MASS_KG = 1800.0
BASE_CERT_CONSUMPTION = 12.0
BASE_X_KWH = 60.0
BASE_ALPHA_KG_PER_KWH = 6.0
BASE_ENERGY_DENSITY_WH_PER_KG = 1000.0 / BASE_ALPHA_KG_PER_KWH

GAMMA_KWH_PER_100KM_PER_100KG = 0.6
ETA_REFERENCE = 0.90
ETA_MIN = 0.86
ETA_MAX = 0.92
ETA_DENSITY_PENALTY = 0.060
ETA_CAPACITY_PENALTY = 0.012
BATTERY_COST_YUAN_PER_KWH = 800.0
LIGHTWEIGHT_COST_YUAN_PER_KG = 50.0

CAPACITY_MIN_KWH = 40.0
CAPACITY_MAX_KWH = 130.0
CAPACITY_STEP_KWH = 0.5
SPACE_CAPACITY_MAX_KWH = 125.0

ENERGY_DENSITY_MIN = 1000.0 / 7.0
ENERGY_DENSITY_MAX = 1000.0 / 5.0
ENERGY_DENSITY_POINTS = 29

BATTERY_MASS_STEP_KG = 5.0
BATTERY_MASS_MIN_KG = 180.0
BATTERY_MASS_MAX_KG = 760.0

CURB_MASS_MAX_KG = 2200.0
CURB_MASS_GROWTH_MAX = 0.18
THERMAL_DURABILITY_LIMIT = 2.80
THERMAL_DENSITY_EXPONENT = 1.30
THERMAL_MASS_COEFFICIENT = 0.0008

OTHER_CORRECTION_FACTOR = 1.0
PERFORMANCE_CORRECTION_FACTOR = 1.0

# Weights for the composite margin H. They express a policy-compliance-first
# manufacturer preference scenario, not an objective truth.
H_WEIGHTS = {
    "h_E": 0.30,
    "h_R": 0.25,
    "h_S": 0.20,
    "h_X": 0.15,
    "h_P": 0.10,
}

# Weights for choosing one representative design from a scenario Pareto set.
# Pareto sets are always saved; this score is only a reproducible reporting rule.
RECOMMEND_WEIGHTS = {
    "h_cost": 0.45,
    "h_range": 0.25,
    "H": 0.30,
}


@dataclass(frozen=True)
class Scenario:
    name: str
    label: str
    demand_km: float
    rho: float
    chi: float


@dataclass(frozen=True)
class LightweightPackage:
    name: str
    label: str
    reduction_kg: float
    components: tuple[str, ...]


SCENARIOS = (
    Scenario("city", "城市通勤", 350.0, 1.00, 0.99),
    Scenario("long", "长途出行", 600.0, 1.15, 0.98),
)

LIGHTWEIGHT_PACKAGES = (
    LightweightPackage("L0", "No lightweight", 0.0, ()),
    LightweightPackage("L100", "Integrated pack, 100 kg", 100.0, ("CTP", "CTB")),
    LightweightPackage("L150", "Integrated pack, 150 kg", 150.0, ("CTP", "CTB", "CTC")),
    LightweightPackage(
        "L200",
        "Integrated pack + aluminum body, 200 kg",
        200.0,
        ("CTP", "CTB", "CTC", "aluminum_body"),
    ),
)


# ---------------------------------------------------------------------------
# Core model formulas
# ---------------------------------------------------------------------------


def ensure_dirs() -> None:
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    TABLE_DIR.mkdir(parents=True, exist_ok=True)
    AUDIT_DIR.mkdir(parents=True, exist_ok=True)


def round_half_up(value: float, ndigits: int = 1) -> float:
    """Round with the common half-up rule used in standards reporting."""
    factor = 10**ndigits
    return math.floor(value * factor + 0.5) / factor


def ecl_base(cm_kg: float) -> float:
    """GB 36980.1-2025 ordinary BEV base limit ECL(CM)."""
    if cm_kg <= 1090.0:
        value = 10.1
    elif cm_kg <= 2710.0:
        value = 0.00556 * (cm_kg - 1780.0) + 13.92
    else:
        value = 19.1
    return round_half_up(value, 1)


def ecl_limit(cm_kg: float) -> float:
    """Corrected energy-consumption limit under ordinary vehicle assumptions."""
    after_other = round_half_up(OTHER_CORRECTION_FACTOR * ecl_base(cm_kg), 1)
    after_performance = round_half_up(PERFORMANCE_CORRECTION_FACTOR * after_other, 1)
    return round_half_up(after_performance, 1)


def battery_mass_kg(capacity_kwh: float, energy_density_wh_per_kg: float) -> float:
    """Battery pack mass m_b = 1000*x/e_b."""
    return 1000.0 * capacity_kwh / energy_density_wh_per_kg


def capacity_from_pack_mass(
    battery_mass: float,
    energy_density_wh_per_kg: float,
) -> float:
    """Capacity x = e_b*m_b/1000 under pack-level density."""
    return energy_density_wh_per_kg * battery_mass / 1000.0


def curb_mass_kg(
    capacity_kwh: float,
    energy_density_wh_per_kg: float,
    package: LightweightPackage,
) -> float:
    """Relative curb mass model around the baseline battery pack."""
    current_battery = battery_mass_kg(capacity_kwh, energy_density_wh_per_kg)
    baseline_battery = battery_mass_kg(BASE_X_KWH, BASE_ENERGY_DENSITY_WH_PER_KG)
    return BASE_MASS_KG + current_battery - baseline_battery - package.reduction_kg


def certified_consumption(cm_kg: float) -> float:
    """Certified consumption approximation from curb-mass change."""
    return BASE_CERT_CONSUMPTION + GAMMA_KWH_PER_100KM_PER_100KG * (
        cm_kg - BASE_MASS_KG
    ) / 100.0


def usable_energy_fraction(
    capacity_kwh: float,
    energy_density_wh_per_kg: float,
) -> float:
    """Usable-energy coefficient after durability and consistency reserve.

    The problem statement does not provide battery-life or thermal test data.
    We therefore use this as a scenario parameter: higher pack energy density
    leaves less engineering reserve for durability and cell consistency, and
    the penalty becomes slightly stronger for very large packs.
    """
    density_level = (energy_density_wh_per_kg - ENERGY_DENSITY_MIN) / (
        ENERGY_DENSITY_MAX - ENERGY_DENSITY_MIN
    )
    capacity_level = max(0.0, (capacity_kwh - BASE_X_KWH) / (CAPACITY_MAX_KWH - BASE_X_KWH))
    eta = (
        ETA_MAX
        - ETA_DENSITY_PENALTY * density_level**2
        - ETA_CAPACITY_PENALTY * capacity_level**2
    )
    return min(ETA_MAX, max(ETA_MIN, eta))


def thermal_durability_index(
    capacity_kwh: float,
    energy_density_wh_per_kg: float,
    battery_mass: float,
) -> float:
    """Dimensionless proxy for thermal/durability pressure in Ω_pack."""
    baseline_battery = battery_mass_kg(BASE_X_KWH, BASE_ENERGY_DENSITY_WH_PER_KG)
    mass_term = 1.0 + THERMAL_MASS_COEFFICIENT * max(0.0, battery_mass - baseline_battery)
    return (
        (capacity_kwh / BASE_X_KWH)
        * (energy_density_wh_per_kg / BASE_ENERGY_DENSITY_WH_PER_KG)
        ** THERMAL_DENSITY_EXPONENT
        * mass_term
    )


def engineering_indicator_flags(
    capacity_kwh: float,
    energy_density_wh_per_kg: float,
    battery_mass: float,
    cm_kg: float,
    eta: float,
) -> dict[str, bool]:
    """Record broad engineering states without using them as hard constraints."""
    mass_growth = (cm_kg - BASE_MASS_KG) / BASE_MASS_KG
    thermal_index = thermal_durability_index(
        capacity_kwh, energy_density_wh_per_kg, battery_mass
    )
    return {
        "space_ok": capacity_kwh <= SPACE_CAPACITY_MAX_KWH,
        "curb_mass_ok": cm_kg <= CURB_MASS_MAX_KG,
        "handling_ok": mass_growth <= CURB_MASS_GROWTH_MAX,
        "eta_ok": ETA_MIN <= eta <= ETA_MAX,
        "pack_mass_ok": BATTERY_MASS_MIN_KG <= battery_mass <= BATTERY_MASS_MAX_KG,
        "thermal_ok": thermal_index <= THERMAL_DURABILITY_LIMIT,
    }


def driving_range_km(
    capacity_kwh: float,
    consumption_kwh_per_100km: float,
    eta: float = ETA_REFERENCE,
) -> float:
    """Range = usable energy / scenario consumption."""
    return 100.0 * eta * capacity_kwh / consumption_kwh_per_100km


def total_cost_yuan(capacity_kwh: float, package: LightweightPackage) -> float:
    return (
        BATTERY_COST_YUAN_PER_KWH * capacity_kwh
        + LIGHTWEIGHT_COST_YUAN_PER_KG * package.reduction_kg
    )


def frange(start: float, stop: float, step: float) -> Iterable[float]:
    n = int(round((stop - start) / step))
    for i in range(n + 1):
        yield round(start + i * step, 6)


def normalize_positive(series: pd.Series) -> pd.Series:
    span = series.max() - series.min()
    if abs(span) < 1e-12:
        return pd.Series(np.ones(len(series)), index=series.index)
    return (series - series.min()) / span


def normalize_negative(series: pd.Series) -> pd.Series:
    span = series.max() - series.min()
    if abs(span) < 1e-12:
        return pd.Series(np.ones(len(series)), index=series.index)
    return (series.max() - series) / span


def build_policy_candidates() -> pd.DataFrame:
    """Enumerate pack mass, energy density, and lightweight scenarios."""
    records: list[dict[str, object]] = []
    energy_density_grid = np.linspace(
        ENERGY_DENSITY_MIN, ENERGY_DENSITY_MAX, ENERGY_DENSITY_POINTS
    )
    battery_mass_grid = np.arange(
        BATTERY_MASS_MIN_KG,
        BATTERY_MASS_MAX_KG + 0.5 * BATTERY_MASS_STEP_KG,
        BATTERY_MASS_STEP_KG,
    )

    base_range = driving_range_km(
        BASE_X_KWH, BASE_CERT_CONSUMPTION, eta=ETA_REFERENCE
    )
    reference_energy = base_range * BASE_CERT_CONSUMPTION / 100.0

    for battery_mass in battery_mass_grid:
        for energy_density in energy_density_grid:
            capacity = capacity_from_pack_mass(battery_mass, energy_density)
            if capacity < CAPACITY_MIN_KWH or capacity > CAPACITY_MAX_KWH:
                continue
            alpha = 1000.0 / energy_density
            eta = usable_energy_fraction(capacity, energy_density)
            for package in LIGHTWEIGHT_PACKAGES:
                cm = curb_mass_kg(capacity, energy_density, package)
                e_cert = certified_consumption(cm)
                e_lim = ecl_limit(cm)
                compliance_margin = e_lim - e_cert
                relative_margin = compliance_margin / e_lim
                base_range_now = driving_range_km(capacity, e_cert, eta=eta)
                range_margin_ratio = (base_range_now - base_range) / base_range
                thermal_index = thermal_durability_index(
                    capacity, energy_density, battery_mass
                )
                energy_reserve_ratio = (eta * capacity - reference_energy) / reference_energy
                engineering_reserve_penalty = max(0.0, thermal_index - 1.0)
                safety_margin_ratio = energy_reserve_ratio - 0.20 * engineering_reserve_penalty
                experience_ratio = (capacity - BASE_X_KWH) / BASE_X_KWH
                mass_penalty = (cm - BASE_MASS_KG) / BASE_MASS_KG
                engineering_flags = engineering_indicator_flags(
                    capacity, energy_density, battery_mass, cm, eta
                )

                records.append(
                    {
                        "capacity_kwh": capacity,
                        "battery_mass_kg": battery_mass,
                        "energy_density_wh_per_kg": energy_density,
                        "alpha_kg_per_kwh": alpha,
                        "package": package.name,
                        "package_label": package.label,
                        "components": "+".join(package.components)
                        if package.components
                        else "none",
                        "lightweight_kg": package.reduction_kg,
                        "curb_mass_kg": cm,
                        "cert_consumption_kwh_100km": e_cert,
                        "ecl_limit_kwh_100km": e_lim,
                        "compliance_margin_kwh_100km": compliance_margin,
                        "relative_compliance_margin": relative_margin,
                        "policy_ok": compliance_margin >= 0.0,
                        **engineering_flags,
                        "thermal_durability_index": thermal_index,
                        "eta_usable": eta,
                        "base_range_km": base_range_now,
                        "range_margin_ratio": range_margin_ratio,
                        "energy_reserve_ratio": energy_reserve_ratio,
                        "engineering_reserve_penalty": engineering_reserve_penalty,
                        "safety_margin_ratio": safety_margin_ratio,
                        "experience_ratio": experience_ratio,
                        "mass_penalty_ratio": mass_penalty,
                        "usable_energy_kwh": eta * capacity,
                        "usable_energy_per_mass": eta * capacity / cm,
                        "total_cost_yuan": total_cost_yuan(capacity, package),
                    }
                )

    df = pd.DataFrame.from_records(records)
    policy_df = df[df["policy_ok"]].copy()
    if policy_df.empty:
        raise RuntimeError("No policy-compliant candidate found.")

    # Standardize Q1 margin indicators on the policy-feasible candidate set.
    policy_df["h_E"] = normalize_positive(policy_df["relative_compliance_margin"])
    policy_df["h_R"] = normalize_positive(policy_df["range_margin_ratio"])
    policy_df["h_S"] = normalize_positive(policy_df["safety_margin_ratio"])
    policy_df["h_X"] = normalize_positive(policy_df["experience_ratio"])
    policy_df["h_P"] = normalize_negative(policy_df["mass_penalty_ratio"])
    policy_df["H"] = sum(policy_df[key] * weight for key, weight in H_WEIGHTS.items())
    return policy_df


def add_scenario_metrics(policy_df: pd.DataFrame) -> pd.DataFrame:
    """Create scenario-level rows from policy-feasible candidates."""
    scenario_rows = []
    for _, row in policy_df.iterrows():
        for scenario in SCENARIOS:
            scenario_consumption = scenario.rho * row["cert_consumption_kwh_100km"]
            ideal_range = driving_range_km(
                row["capacity_kwh"],
                scenario_consumption,
                eta=row["eta_usable"],
            )
            scenario_range = scenario.chi * ideal_range
            range_margin = scenario_range - scenario.demand_km
            scenario_rows.append(
                {
                    **row.to_dict(),
                    "scenario": scenario.name,
                    "scenario_label": scenario.label,
                    "demand_km": scenario.demand_km,
                    "rho": scenario.rho,
                    "chi": scenario.chi,
                    "scenario_consumption_kwh_100km": scenario_consumption,
                    "ideal_scenario_range_km": ideal_range,
                    "scenario_range_km": scenario_range,
                    "scenario_range_margin_km": range_margin,
                    "scenario_feasible": range_margin >= 0.0,
                }
            )
    return pd.DataFrame(scenario_rows)


def pareto_front(
    df: pd.DataFrame,
    minimize_cols: tuple[str, ...],
    maximize_cols: tuple[str, ...],
) -> pd.DataFrame:
    """Return non-dominated rows for mixed min/max objectives."""
    if df.empty:
        return df.copy()

    values = []
    for col in minimize_cols:
        values.append(df[col].to_numpy(dtype=float))
    for col in maximize_cols:
        values.append(-df[col].to_numpy(dtype=float))
    objective = np.vstack(values).T

    dominated = np.zeros(len(df), dtype=bool)
    for i in range(len(df)):
        if dominated[i]:
            continue
        no_worse = np.all(objective <= objective[i], axis=1)
        strictly_better = np.any(objective < objective[i], axis=1)
        dominated[i] = bool(np.any(no_worse & strictly_better))

    return df.loc[~dominated].copy()


def choose_recommendation(pareto_df: pd.DataFrame) -> pd.Series:
    """Choose one reproducible representative from a scenario Pareto set."""
    if pareto_df.empty:
        raise RuntimeError("Cannot choose a recommendation from an empty Pareto set.")

    scored = pareto_df.copy()
    scored["h_cost"] = normalize_negative(scored["total_cost_yuan"])
    scored["h_range_s"] = normalize_positive(scored["scenario_range_km"])
    scored["scenario_score"] = (
        RECOMMEND_WEIGHTS["h_cost"] * scored["h_cost"]
        + RECOMMEND_WEIGHTS["h_range"] * scored["h_range_s"]
        + RECOMMEND_WEIGHTS["H"] * scored["H"]
    )
    sort_cols = [
        "scenario_score",
        "H",
        "scenario_range_km",
        "total_cost_yuan",
        "capacity_kwh",
    ]
    ascending = [False, False, False, True, True]
    return scored.sort_values(sort_cols, ascending=ascending).iloc[0]


def solve_q1() -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame, dict[str, pd.DataFrame]]:
    policy_df = build_policy_candidates()
    scenario_df = add_scenario_metrics(policy_df)
    scenario_feasible = scenario_df[scenario_df["scenario_feasible"]].copy()

    pareto_sets: dict[str, pd.DataFrame] = {}
    recommendations = []
    for scenario in SCENARIOS:
        feasible_s = scenario_feasible[scenario_feasible["scenario"] == scenario.name]
        pareto_s = pareto_front(
            feasible_s,
            minimize_cols=("total_cost_yuan",),
            maximize_cols=("scenario_range_km", "H"),
        )
        pareto_s = pareto_s.sort_values(
            ["capacity_kwh", "energy_density_wh_per_kg", "lightweight_kg"]
        )
        pareto_sets[scenario.name] = pareto_s
        rec = choose_recommendation(pareto_s)
        recommendations.append(rec.to_dict())

    recommendation_df = pd.DataFrame(recommendations)
    return policy_df, scenario_feasible, recommendation_df, pareto_sets


# ---------------------------------------------------------------------------
# Tables and figures
# ---------------------------------------------------------------------------


def configure_matplotlib() -> None:
    """Use a clean, publication-oriented Matplotlib style."""
    preferred_fonts = ["Microsoft YaHei", "SimHei", "SimSun", "Arial", "DejaVu Sans"]
    available = {font.name for font in font_manager.fontManager.ttflist}
    for font_name in preferred_fonts:
        if font_name in available:
            plt.rcParams["font.family"] = font_name
            break
    plt.rcParams.update(
        {
            "axes.unicode_minus": False,
            "figure.dpi": 120,
            "savefig.dpi": 320,
            "axes.linewidth": 0.8,
            "axes.grid": True,
            "grid.alpha": 0.22,
            "grid.linewidth": 0.5,
            "legend.frameon": False,
            "axes.titlesize": 10,
            "axes.labelsize": 9,
            "xtick.labelsize": 8,
            "ytick.labelsize": 8,
            "legend.fontsize": 8,
        }
    )


def save_figure(fig: plt.Figure, stem: str) -> None:
    # Prefer constrained layout when possible. Some multi-axis colorbar figures
    # are not compatible with tight_layout, so we avoid forcing it here.
    fig.savefig(FIG_DIR / f"{stem}.png", bbox_inches="tight")
    fig.savefig(FIG_DIR / f"{stem}.svg", bbox_inches="tight")
    plt.close(fig)


def plot_gb_boundary(policy_df: pd.DataFrame) -> None:
    """Figure 1: GB limit curve and candidate certified-consumption cloud."""
    cm_grid = np.linspace(1000.0, 2900.0, 380)
    ecl_values = [ecl_limit(cm) for cm in cm_grid]

    sample = policy_df.sample(min(2500, len(policy_df)), random_state=20260509)
    fig, ax = plt.subplots(figsize=(6.2, 3.8))
    sc = ax.scatter(
        sample["curb_mass_kg"],
        sample["cert_consumption_kwh_100km"],
        c=sample["relative_compliance_margin"],
        cmap="YlGnBu",
        s=9,
        alpha=0.64,
        edgecolor="none",
        label="合规候选方案",
    )
    ax.plot(cm_grid, ecl_values, color="#1f2937", linewidth=1.8, label="GB 36980.1-2025 限值")
    ax.set_xlabel("整备质量 CM / kg")
    ax.set_ylabel("百公里电耗 / (kWh/100 km)")
    ax.legend(loc="upper left", bbox_to_anchor=(0.015, 0.985), handlelength=2.4)
    cbar = fig.colorbar(sc, ax=ax, pad=0.012, fraction=0.045)
    cbar.set_label("相对合规裕度")
    save_figure(fig, "q1_v3_fig1_gb_compliance_boundary")


def plot_coupling_heatmap(policy_df: pd.DataFrame) -> None:
    """Figure 2: nonlinear coupling among x, e_b, L and compliance margin."""
    fig, axes = plt.subplots(1, 2, figsize=(8.2, 3.7), sharey=True)
    packages = [0.0, 200.0]
    titles = ["无轻量化：L = 0 kg", "高轻量化：L = 200 kg"]
    capacity_grid = np.linspace(CAPACITY_MIN_KWH, SPACE_CAPACITY_MAX_KWH, 140)
    density_grid = np.linspace(ENERGY_DENSITY_MIN, ENERGY_DENSITY_MAX, 90)

    vmin = policy_df["relative_compliance_margin"].quantile(0.02)
    vmax = policy_df["relative_compliance_margin"].quantile(0.98)

    for ax, reduction, title in zip(axes, packages, titles):
        package = next(pkg for pkg in LIGHTWEIGHT_PACKAGES if np.isclose(pkg.reduction_kg, reduction))
        values = np.full((len(density_grid), len(capacity_grid)), np.nan)
        for i, density in enumerate(density_grid):
            for j, capacity in enumerate(capacity_grid):
                battery_mass = battery_mass_kg(capacity, density)
                eta = usable_energy_fraction(capacity, density)
                cm = curb_mass_kg(capacity, density, package)
                e_cert = certified_consumption(cm)
                e_lim = ecl_limit(cm)
                if e_cert <= e_lim:
                    values[i, j] = (e_lim - e_cert) / e_lim
        masked_values = np.ma.masked_invalid(values)
        image = ax.imshow(
            masked_values,
            origin="lower",
            aspect="auto",
            cmap="YlGnBu",
            vmin=vmin,
            vmax=vmax,
            extent=[
                capacity_grid.min(),
                capacity_grid.max(),
                density_grid.min(),
                density_grid.max(),
            ],
        )
        ax.set_title(title)
        ax.set_xlabel("电池容量 x / kWh")
        feasible_mask = np.isfinite(values).astype(float)
        ax.contour(
            capacity_grid,
            density_grid,
            feasible_mask,
            levels=[0.5],
            colors="#111827",
            linewidths=0.9,
        )
    axes[0].set_ylabel("包级能量密度 e_b / (Wh/kg)")
    cbar = fig.colorbar(image, ax=axes.ravel().tolist(), pad=0.012, fraction=0.045)
    cbar.set_label("相对合规裕度")
    save_figure(fig, "q1_v3_fig2_coupling_heatmap")


def plot_scenario_pareto(
    scenario_feasible: pd.DataFrame,
    pareto_sets: dict[str, pd.DataFrame],
    recommendation_df: pd.DataFrame,
) -> None:
    """Figure 3: cost-range-H trade-off for the two scenarios."""
    fig, axes = plt.subplots(1, 2, figsize=(9.0, 3.9), sharey=False)
    for ax, scenario in zip(axes, SCENARIOS):
        feasible = scenario_feasible[scenario_feasible["scenario"] == scenario.name]
        pareto = pareto_sets[scenario.name]
        rec = recommendation_df[recommendation_df["scenario"] == scenario.name].iloc[0]
        feasible_plot = feasible.sample(
            min(1800, len(feasible)),
            random_state=20260509 if scenario.name == "city" else 20260510,
        )
        pareto_plot = pareto.sample(
            min(260, len(pareto)),
            random_state=20260511 if scenario.name == "city" else 20260512,
        )

        sc = ax.scatter(
            feasible_plot["total_cost_yuan"] / 10000.0,
            feasible_plot["scenario_range_km"],
            c=feasible_plot["H"],
            cmap="YlOrRd",
            s=8,
            alpha=0.36,
            edgecolor="none",
            label="场景可行方案",
        )
        ax.scatter(
            pareto_plot["total_cost_yuan"] / 10000.0,
            pareto_plot["scenario_range_km"],
            facecolor="none",
            edgecolor="#0891b2",
            linewidth=0.7,
            s=20,
            label="Pareto 非支配解",
        )
        ax.scatter(
            rec["total_cost_yuan"] / 10000.0,
            rec["scenario_range_km"],
            marker="*",
            s=135,
            color="#facc15",
            edgecolor="#111827",
            linewidth=0.7,
            label="推荐方案",
            zorder=5,
        )
        ax.axhline(
            scenario.demand_km,
            color="#374151",
            linestyle="--",
            linewidth=1.0,
            label="续航需求下限" if scenario.name == "city" else None,
        )
        ax.set_title(scenario.label)
        ax.set_xlabel("直接成本 / 万元")
        ax.set_ylabel("场景续航 / km")
    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="upper center", ncol=4, bbox_to_anchor=(0.5, 1.025))
    cbar = fig.colorbar(sc, ax=axes.ravel().tolist(), pad=0.012, fraction=0.045)
    cbar.set_label("综合合规裕度 H")
    save_figure(fig, "q1_v3_fig3_scenario_pareto")


def plot_recommendation_comparison(recommendation_df: pd.DataFrame) -> None:
    """Figure 4: compare the two recommended capacities and margins."""
    rec = recommendation_df.sort_values("scenario")
    labels = rec["scenario_label"].to_list()
    x = np.arange(len(labels))
    width = 0.35

    fig, ax1 = plt.subplots(figsize=(6.4, 3.8))
    bars1 = ax1.bar(
        x - width / 2,
        rec["capacity_kwh"],
        width,
        color="#2563eb",
        label="推荐容量",
    )
    bars2 = ax1.bar(
        x + width / 2,
        rec["scenario_range_margin_km"],
        width,
        color="#16a34a",
        label="续航裕度",
    )
    ax1.set_xticks(x, labels)
    ax1.set_ylabel("容量 / kWh；续航裕度 / km")
    ax1.legend(loc="upper left")

    ax2 = ax1.twinx()
    ax2.plot(
        x,
        rec["relative_compliance_margin"],
        color="#dc2626",
        marker="o",
        linewidth=1.8,
        label="相对合规裕度",
    )
    ax2.set_ylabel("相对合规裕度")
    ax2.set_ylim(0, max(0.18, rec["relative_compliance_margin"].max() * 1.12))
    ax2.grid(False)

    for bars in (bars1, bars2):
        for bar in bars:
            height = bar.get_height()
            ax1.text(
                bar.get_x() + bar.get_width() / 2,
                height,
                f"{height:.1f}",
                ha="center",
                va="bottom",
                fontsize=8,
            )

    lines, line_labels = ax2.get_legend_handles_labels()
    ax1.legend(
        ax1.get_legend_handles_labels()[0] + lines,
        ax1.get_legend_handles_labels()[1] + line_labels,
        loc="upper left",
    )
    save_figure(fig, "q1_v3_fig4_recommended_capacity")


def write_tables(
    policy_df: pd.DataFrame,
    scenario_feasible: pd.DataFrame,
    recommendation_df: pd.DataFrame,
    pareto_sets: dict[str, pd.DataFrame],
) -> None:
    policy_df.to_csv(TABLE_DIR / "q1_v3_policy_feasible_candidates.csv", index=False)
    scenario_feasible.to_csv(TABLE_DIR / "q1_v3_scenario_feasible_candidates.csv", index=False)
    recommendation_df.to_csv(TABLE_DIR / "q1_v3_recommended_capacity.csv", index=False)
    for name, pareto_df in pareto_sets.items():
        pareto_df.to_csv(TABLE_DIR / f"q1_v3_pareto_{name}.csv", index=False)

    summary_cols = [
        "scenario",
        "scenario_label",
        "capacity_kwh",
        "battery_mass_kg",
        "energy_density_wh_per_kg",
        "alpha_kg_per_kwh",
        "eta_usable",
        "chi",
        "thermal_durability_index",
        "package",
        "lightweight_kg",
        "curb_mass_kg",
        "cert_consumption_kwh_100km",
        "ecl_limit_kwh_100km",
        "relative_compliance_margin",
        "ideal_scenario_range_km",
        "scenario_range_km",
        "scenario_range_margin_km",
        "H",
        "total_cost_yuan",
    ]
    write_markdown_table(
        recommendation_df[summary_cols],
        AUDIT_DIR / "q1_v3_recommended_capacity_summary.md",
    )
    write_density_constraint_diagnostics(policy_df, scenario_feasible, recommendation_df, pareto_sets)


def write_density_constraint_diagnostics(
    policy_df: pd.DataFrame,
    scenario_feasible: pd.DataFrame,
    recommendation_df: pd.DataFrame,
    pareto_sets: dict[str, pd.DataFrame],
) -> None:
    """Record whether the model still degenerates to maximum energy density."""
    eps = 1e-9
    rows: list[dict[str, object]] = []
    rows.append(
        {
            "scope": "policy_feasible",
            "count": len(policy_df),
            "max_energy_density": policy_df["energy_density_wh_per_kg"].max(),
            "share_at_upper_density": float(
                np.mean(policy_df["energy_density_wh_per_kg"] >= ENERGY_DENSITY_MAX - eps)
            ),
            "recommended_energy_density": np.nan,
            "recommended_at_upper_density": np.nan,
            "min_thermal_index": policy_df["thermal_durability_index"].min(),
            "max_thermal_index": policy_df["thermal_durability_index"].max(),
            "min_eta": policy_df["eta_usable"].min(),
            "max_eta": policy_df["eta_usable"].max(),
        }
    )
    for scenario in SCENARIOS:
        feasible = scenario_feasible[scenario_feasible["scenario"] == scenario.name]
        pareto = pareto_sets[scenario.name]
        rec = recommendation_df[recommendation_df["scenario"] == scenario.name].iloc[0]
        rows.append(
            {
                "scope": f"{scenario.name}_scenario_feasible",
                "count": len(feasible),
                "max_energy_density": feasible["energy_density_wh_per_kg"].max(),
                "share_at_upper_density": float(
                    np.mean(
                        feasible["energy_density_wh_per_kg"] >= ENERGY_DENSITY_MAX - eps
                    )
                ),
                "recommended_energy_density": rec["energy_density_wh_per_kg"],
                "recommended_at_upper_density": bool(
                    rec["energy_density_wh_per_kg"] >= ENERGY_DENSITY_MAX - eps
                ),
                "min_thermal_index": feasible["thermal_durability_index"].min(),
                "max_thermal_index": feasible["thermal_durability_index"].max(),
                "min_eta": feasible["eta_usable"].min(),
                "max_eta": feasible["eta_usable"].max(),
            }
        )
        rows.append(
            {
                "scope": f"{scenario.name}_pareto",
                "count": len(pareto),
                "max_energy_density": pareto["energy_density_wh_per_kg"].max(),
                "share_at_upper_density": float(
                    np.mean(
                        pareto["energy_density_wh_per_kg"] >= ENERGY_DENSITY_MAX - eps
                    )
                ),
                "recommended_energy_density": rec["energy_density_wh_per_kg"],
                "recommended_at_upper_density": bool(
                    rec["energy_density_wh_per_kg"] >= ENERGY_DENSITY_MAX - eps
                ),
                "min_thermal_index": pareto["thermal_durability_index"].min(),
                "max_thermal_index": pareto["thermal_durability_index"].max(),
                "min_eta": pareto["eta_usable"].min(),
                "max_eta": pareto["eta_usable"].max(),
            }
        )

    diag = pd.DataFrame(rows)
    diag.to_csv(TABLE_DIR / "q1_v3_density_constraint_diagnostic.csv", index=False)

    degenerate = bool(
        recommendation_df["energy_density_wh_per_kg"].ge(ENERGY_DENSITY_MAX - eps).all()
    )
    status = (
        "未退化：两类场景推荐方案并未同时贴住能量密度上界。"
        if not degenerate
        else "仍然退化：两类场景推荐方案均贴住能量密度上界，应继续修改工程指标或可用系数模型。"
    )
    report = f"""# 问题一能量密度退化诊断

本报告由 `05_code/q1_v3_solver.py` 自动生成，用于检查工程因素指标化后是否仍出现“电池包能量密度越大越好”的退化现象。

## 诊断结论

{status}

能量密度上界：{ENERGY_DENSITY_MAX:.2f} Wh/kg。

当前推荐方案：

{markdown_table_text(recommendation_df[["scenario_label", "capacity_kwh", "battery_mass_kg", "energy_density_wh_per_kg", "eta_usable", "thermal_durability_index", "lightweight_kg", "scenario_range_km", "H", "total_cost_yuan"]])}

## 代码中的硬性判定

- 政策合规硬判定：`E_cert <= E_lim`；
- 分场景容量筛选：`chi_s R_s >= D_s`；
- 容量、能量密度和电池包质量只作为枚举变量范围，不额外设置工程紧约束。

## 工程因素的指标化处理

- 可用系数 `eta` 控制在 `{ETA_MIN:.2f} <= eta <= {ETA_MAX:.2f}`，并随高能量密度和大容量包保守折减；
- 热管理、耐久性和电芯一致性压力通过 `I_th` 进入安全裕度代理指标；
- 整备质量增幅进入性能惩罚指标；
- 底盘布置、整车质量、操控性能等题目第三段因素用于解释安全、体验和性能指标的构造依据，不作为单独硬约束主导可行域。

## 诊断表

{markdown_table_text(diag)}
"""
    (AUDIT_DIR / "q1_v3_density_constraint_diagnostic.md").write_text(
        report, encoding="utf-8"
    )


def format_cell(value: object) -> str:
    """Format table cells without requiring pandas optional dependencies."""
    if isinstance(value, float):
        if abs(value) >= 1000:
            return f"{value:.1f}"
        return f"{value:.4g}"
    return str(value)


def write_markdown_table(df: pd.DataFrame, path: Path) -> None:
    """Write a small Markdown table without the optional tabulate package."""
    path.write_text(markdown_table_text(df), encoding="utf-8")


def markdown_table_text(df: pd.DataFrame) -> str:
    """Return a small Markdown table without optional dependencies."""
    headers = list(df.columns)
    lines = [
        "| " + " | ".join(headers) + " |",
        "| " + " | ".join(["---"] * len(headers)) + " |",
    ]
    for _, row in df.iterrows():
        lines.append("| " + " | ".join(format_cell(row[col]) for col in headers) + " |")
    return "\n".join(lines) + "\n"


def write_visual_interpretation(
    policy_df: pd.DataFrame,
    scenario_feasible: pd.DataFrame,
    recommendation_df: pd.DataFrame,
    pareto_sets: dict[str, pd.DataFrame],
) -> None:
    """Write a Chinese paper-oriented explanation of all generated Q1 figures."""
    city_rec = recommendation_df[recommendation_df["scenario"] == "city"].iloc[0]
    long_rec = recommendation_df[recommendation_df["scenario"] == "long"].iloc[0]
    text = f"""# 问题一可视化说明

生成脚本：`05_code/q1_v3_solver.py`。

## 图件清单与论文作用

1. `q1_v3_fig1_gb_compliance_boundary.png`
   - 图件作用：展示 GB 36980.1-2025 电耗限值曲线及枚举得到的政策可行候选方案。
   - 支撑结论：保留候选方案均满足 `E_cert <= E_lim`，整备质量变化会同时改变认证电耗和法规限值，是容量合规判定的核心边界条件。

2. `q1_v3_fig2_coupling_heatmap.png`
   - 图件作用：在不同容量扫描水平下，展示包级能量密度、整备质量变化与相对合规裕度之间的关系，并对比无轻量化与高轻量化两种状态。
   - 支撑结论：容量增大会通过整备质量压缩合规裕度，提高能量密度或采取轻量化措施能够降低质量压力，从而改善同容量下的合规空间。

3. `q1_v3_fig3_scenario_pareto.png`
   - 图件作用：在城市通勤和长途出行两类场景下，对比可行方案、Pareto 非支配解与推荐方案。
   - 支撑结论：长途出行场景的续航约束明显抬高可行域下界，因此推荐容量显著高于城市通勤场景。

4. `q1_v3_fig4_recommended_capacity.png`
   - 图件作用：汇总两类场景的推荐容量、续航裕度与相对合规裕度。
   - 支撑结论：两类场景的容量需求差异较大，若后续设计统一电池包，应在第二问中进一步引入用户需求与产品策略约束。

## 关键数值

- 政策合规候选方案数量：{len(policy_df)}
- 场景可行候选方案数量：{len(scenario_feasible)}
- 城市通勤 Pareto 非支配解数量：{len(pareto_sets['city'])}
- 长途出行 Pareto 非支配解数量：{len(pareto_sets['long'])}

城市通勤场景推荐方案：

- 电池容量：{city_rec['capacity_kwh']:.1f} kWh
- 包级能量密度：{city_rec['energy_density_wh_per_kg']:.2f} Wh/kg
- 轻量化水平：{city_rec['lightweight_kg']:.0f} kg
- 场景续航：{city_rec['scenario_range_km']:.1f} km
- 续航裕度：{city_rec['scenario_range_margin_km']:.1f} km
- 相对合规裕度：{city_rec['relative_compliance_margin']:.4f}
- 综合合规裕度：{city_rec['H']:.4f}

长途出行场景推荐方案：

- 电池容量：{long_rec['capacity_kwh']:.1f} kWh
- 包级能量密度：{long_rec['energy_density_wh_per_kg']:.2f} Wh/kg
- 轻量化水平：{long_rec['lightweight_kg']:.0f} kg
- 场景续航：{long_rec['scenario_range_km']:.1f} km
- 续航裕度：{long_rec['scenario_range_margin_km']:.1f} km
- 相对合规裕度：{long_rec['relative_compliance_margin']:.4f}
- 综合合规裕度：{long_rec['H']:.4f}

## 写作注意

- `rho_city` 与 `rho_long` 为场景修正参数，不应表述为实测工况数据。
- 安全、体验和性能指标采用代理变量刻画，原因是题目没有提供热安全、碰撞安全、电池寿命、动力系统或加速性能的直接观测数据。
- 推荐容量由 Pareto 非支配解集经综合评分筛选得到，论文中应同时说明 Pareto 解集与评分规则，避免把推荐方案表述成唯一最优。
"""
    (AUDIT_DIR / "q1_v3_visualization_interpretation.md").write_text(
        text, encoding="utf-8"
    )


def write_run_report() -> None:
    report = f"""# 问题一代码运行报告

运行脚本：`05_code/q1_v3_solver.py`

主要输出表：

- `07_tables/q1_v3_policy_feasible_candidates.csv`
- `07_tables/q1_v3_scenario_feasible_candidates.csv`
- `07_tables/q1_v3_pareto_city.csv`
- `07_tables/q1_v3_pareto_long.csv`
- `07_tables/q1_v3_recommended_capacity.csv`
- `09_audit/q1_v3_recommended_capacity_summary.md`

主要输出图：

- `06_figures/q1_v3_fig1_gb_compliance_boundary.png/.svg`
- `06_figures/q1_v3_fig2_coupling_heatmap.png/.svg`
- `06_figures/q1_v3_fig3_scenario_pareto.png/.svg`
- `06_figures/q1_v3_fig4_recommended_capacity.png/.svg`

重要假设与参数：

- `e_b` 取值范围由 `5--7 kg/kWh` 折算得到：[{ENERGY_DENSITY_MIN:.2f}, {ENERGY_DENSITY_MAX:.2f}] Wh/kg。
- 轻量化水平采用包级情景：0、100、150、200 kg。
- 城市通勤场景修正系数 `rho_city={SCENARIOS[0].rho:.2f}`，长途出行场景修正系数 `rho_long={SCENARIOS[1].rho:.2f}`。
- 推荐方案综合评分权重：{RECOMMEND_WEIGHTS}。
"""
    (AUDIT_DIR / "q1_v3_code_run_report.md").write_text(report, encoding="utf-8")


def main() -> None:
    ensure_dirs()
    configure_matplotlib()
    policy_df, scenario_feasible, recommendation_df, pareto_sets = solve_q1()
    write_tables(policy_df, scenario_feasible, recommendation_df, pareto_sets)
    plot_gb_boundary(policy_df)
    plot_coupling_heatmap(policy_df)
    plot_scenario_pareto(scenario_feasible, pareto_sets, recommendation_df)
    plot_recommendation_comparison(recommendation_df)
    write_visual_interpretation(policy_df, scenario_feasible, recommendation_df, pareto_sets)
    write_run_report()

    print("Q1 v3 solver completed.")
    print(
        recommendation_df[
            [
                "scenario",
                "capacity_kwh",
                "energy_density_wh_per_kg",
                "lightweight_kg",
                "scenario_range_km",
                "relative_compliance_margin",
                "H",
                "total_cost_yuan",
            ]
        ].to_string(index=False)
    )


if __name__ == "__main__":
    main()
