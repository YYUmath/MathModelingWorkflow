"""Coupling model + binary lightweight technology solver.

This script implements the paper section:

1. energy-density / curb-mass / energy-limit nonlinear coupling model;
2. binary lightweight technology selection model;
3. integrated multi-objective screening and representative-solution selection;
4. comparison with previous q1/q2/q3 result tables.

The lightweight technology parameters are scenario parameters. They express an
equivalent binary-technology structure for numerical testing; they are not
claimed as measured CTP/CTB/CTC/all-aluminum reductions.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from pathlib import Path

import numpy as np
import pandas as pd


# =============================================================================
# Paths
# =============================================================================

PROJECT_ROOT = Path(__file__).resolve().parents[1]
TABLE_DIR = PROJECT_ROOT / "07_tables"
AUDIT_DIR = PROJECT_ROOT / "09_audit"


# =============================================================================
# Base parameters
# =============================================================================

BASE_MASS_KG = 1800.0
BASE_CERT_CONSUMPTION = 12.0
BASE_CAPACITY_KWH = 60.0
BASE_ALPHA_KG_PER_KWH = 6.0
BASE_DENSITY_WH_PER_KG = 1000.0 / BASE_ALPHA_KG_PER_KWH
BASE_BATTERY_MASS_KG = BASE_ALPHA_KG_PER_KWH * BASE_CAPACITY_KWH
VEHICLE_MASS_LIMIT_KG = 3500.0

GAMMA_KWH_PER_100KM_PER_100KG = 0.6
OTHER_CORRECTION_FACTOR = 1.0
PERFORMANCE_CORRECTION_FACTOR = 1.0

ENERGY_DENSITY_MIN = 1000.0 / 7.0
ENERGY_DENSITY_MAX = 1000.0 / 5.0
ENERGY_DENSITY_POINTS = 29
BATTERY_MASS_MIN_KG = 180.0
BATTERY_MASS_MAX_KG = 760.0
CAPACITY_MIN_KWH = ENERGY_DENSITY_MIN * BATTERY_MASS_MIN_KG / 1000.0
CAPACITY_MAX_KWH = ENERGY_DENSITY_MAX * BATTERY_MASS_MAX_KG / 1000.0
CAPACITY_STEP_KWH = 0.5

ETA_MIN = 0.86
ETA_MAX = 0.92
ETA_DENSITY_PENALTY = 0.060
ETA_CAPACITY_PENALTY = 0.012
THERMAL_DENSITY_EXPONENT = 1.30
THERMAL_MASS_COEFFICIENT = 0.0008
SAFETY_PRESSURE_PENALTY = 0.20

BATTERY_COST_YUAN_PER_KWH = 800.0
LIGHTWEIGHT_COST_YUAN_PER_KG = 50.0

H_WEIGHTS = {
    "h_E": 0.30,
    "h_R": 0.25,
    "h_S": 0.20,
    "h_X": 0.15,
    "h_P": 0.10,
}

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
class LightweightTechnology:
    name: str
    label: str
    reduction_kg: float
    cost_yuan: float


SCENARIOS = (
    Scenario("city", "城市通勤", demand_km=350.0, rho=1.00, chi=0.99),
    Scenario("long", "长途出行", demand_km=600.0, rho=1.15, chi=0.98),
)

# Equivalent scenario parameters for binary technology tests.
TECHNOLOGIES = (
    LightweightTechnology("CTP", "CTP", 100.0, 100.0 * LIGHTWEIGHT_COST_YUAN_PER_KG),
    LightweightTechnology("CTB", "CTB", 125.0, 125.0 * LIGHTWEIGHT_COST_YUAN_PER_KG),
    LightweightTechnology("CTC", "CTC", 150.0, 150.0 * LIGHTWEIGHT_COST_YUAN_PER_KG),
    LightweightTechnology("AL", "全铝车身", 50.0, 50.0 * LIGHTWEIGHT_COST_YUAN_PER_KG),
)


# =============================================================================
# Utility functions
# =============================================================================


def ensure_dirs() -> None:
    TABLE_DIR.mkdir(parents=True, exist_ok=True)
    AUDIT_DIR.mkdir(parents=True, exist_ok=True)


def round_half_up(value: float, ndigits: int = 1) -> float:
    factor = 10**ndigits
    return math.floor(value * factor + 0.5) / factor


def normalize_positive(values: pd.Series) -> pd.Series:
    span = values.max() - values.min()
    if span <= 1e-12:
        return pd.Series(np.ones(len(values)), index=values.index)
    return (values - values.min()) / span


def normalize_negative(values: pd.Series) -> pd.Series:
    span = values.max() - values.min()
    if span <= 1e-12:
        return pd.Series(np.ones(len(values)), index=values.index)
    return (values.max() - values) / span


def markdown_table(df: pd.DataFrame, float_digits: int = 3) -> str:
    if df.empty:
        return "（无记录）"
    out = df.copy()
    for col in out.columns:
        if pd.api.types.is_float_dtype(out[col]):
            out[col] = out[col].map(lambda x: f"{x:.{float_digits}f}")
        else:
            out[col] = out[col].astype(str)
    lines = [
        "| " + " | ".join(out.columns) + " |",
        "| " + " | ".join(["---"] * len(out.columns)) + " |",
    ]
    for _, row in out.iterrows():
        lines.append("| " + " | ".join(str(item) for item in row.tolist()) + " |")
    return "\n".join(lines)


# =============================================================================
# GB limit and coupling model
# =============================================================================


def gb_base_limit(cm_kg: float) -> float:
    if cm_kg <= 1090.0:
        value = 10.1
    elif cm_kg <= 2710.0:
        value = 0.00556 * (cm_kg - 1780.0) + 13.92
    else:
        value = 19.1
    return round_half_up(value, 1)


def gb_limit(cm_kg: float) -> float:
    after_other = round_half_up(OTHER_CORRECTION_FACTOR * gb_base_limit(cm_kg), 1)
    after_performance = round_half_up(PERFORMANCE_CORRECTION_FACTOR * after_other, 1)
    return round_half_up(after_performance, 1)


def battery_mass_from_capacity(capacity_kwh: float, density_wh_per_kg: float) -> float:
    return 1000.0 * capacity_kwh / density_wh_per_kg


def curb_mass(capacity_kwh: float, density_wh_per_kg: float, lightweight_kg: float) -> float:
    battery_mass = battery_mass_from_capacity(capacity_kwh, density_wh_per_kg)
    return BASE_MASS_KG + battery_mass - BASE_BATTERY_MASS_KG - lightweight_kg


def certified_consumption(cm_kg: float) -> float:
    return BASE_CERT_CONSUMPTION + GAMMA_KWH_PER_100KM_PER_100KG * (
        cm_kg - BASE_MASS_KG
    ) / 100.0


def usable_energy_fraction(capacity_kwh: float, density_wh_per_kg: float) -> float:
    density_level = (density_wh_per_kg - ENERGY_DENSITY_MIN) / (
        ENERGY_DENSITY_MAX - ENERGY_DENSITY_MIN
    )
    capacity_level = max(0.0, (capacity_kwh - BASE_CAPACITY_KWH) / (CAPACITY_MAX_KWH - BASE_CAPACITY_KWH))
    eta = ETA_MAX - ETA_DENSITY_PENALTY * density_level**2 - ETA_CAPACITY_PENALTY * capacity_level**2
    return float(np.clip(eta, ETA_MIN, ETA_MAX))


def thermal_pressure_index(capacity_kwh: float, density_wh_per_kg: float) -> float:
    battery_mass = battery_mass_from_capacity(capacity_kwh, density_wh_per_kg)
    density_ratio = density_wh_per_kg / BASE_DENSITY_WH_PER_KG
    mass_excess = max(0.0, battery_mass - BASE_BATTERY_MASS_KG)
    return density_ratio**THERMAL_DENSITY_EXPONENT * (
        1.0 + THERMAL_MASS_COEFFICIENT * mass_excess
    )


def reference_range_km(capacity_kwh: float, eta: float, e_cert: float) -> float:
    return 100.0 * eta * capacity_kwh / e_cert


# =============================================================================
# Binary lightweight model
# =============================================================================


def build_lightweight_combinations() -> pd.DataFrame:
    """Enumerate valid binary lightweight technology combinations.

    CTP/CTB/CTC are mutually exclusive routes. AL can be combined with one
    battery-integration route. Nonzero reductions below 100 kg are excluded
    because the problem statement only gives a 100-200 kg comprehensive range.
    """

    rows: list[dict[str, object]] = []
    tech_names = [tech.name for tech in TECHNOLOGIES]
    tech_by_name = {tech.name: tech for tech in TECHNOLOGIES}

    for bits in range(2 ** len(TECHNOLOGIES)):
        z = {name: int(bool(bits & (1 << idx))) for idx, name in enumerate(tech_names)}
        if z["CTP"] + z["CTB"] + z["CTC"] > 1:
            continue

        reduction = sum(tech_by_name[name].reduction_kg * z[name] for name in tech_names)
        cost = sum(tech_by_name[name].cost_yuan * z[name] for name in tech_names)
        if reduction != 0.0 and not (100.0 <= reduction <= 200.0):
            continue

        selected = [tech_by_name[name].label for name in tech_names if z[name] == 1]
        rows.append(
            {
                **{f"z_{name}": z[name] for name in tech_names},
                "lightweight_kg": reduction,
                "lightweight_cost_yuan": cost,
                "tech_label": "+".join(selected) if selected else "无轻量化",
            }
        )

    combos = pd.DataFrame(rows).sort_values(
        ["lightweight_kg", "z_CTP", "z_CTB", "z_CTC", "z_AL"]
    )
    return combos.reset_index(drop=True)


# =============================================================================
# Solving
# =============================================================================


def composite_margin(df: pd.DataFrame) -> pd.DataFrame:
    scored = df.copy()
    scored["g_E"] = (scored["E_lim"] - scored["E_cert"]) / scored["E_lim"]
    scored["g_R"] = (scored["R_ref_km"] - scored["R_base_km"]) / scored["R_base_km"]
    scored["g_S"] = (
        (scored["usable_kwh"] - scored["BASE_USABLE_KWH"]) / scored["BASE_USABLE_KWH"]
        - SAFETY_PRESSURE_PENALTY * np.maximum(scored["thermal_pressure"] - 1.0, 0.0)
    )
    scored["g_X"] = (scored["capacity_kwh"] - BASE_CAPACITY_KWH) / BASE_CAPACITY_KWH
    scored["g_P"] = (scored["curb_mass_kg"] - BASE_MASS_KG) / BASE_MASS_KG

    scored["h_E"] = normalize_positive(scored["g_E"])
    scored["h_R"] = normalize_positive(scored["g_R"])
    scored["h_S"] = normalize_positive(scored["g_S"])
    scored["h_X"] = normalize_positive(scored["g_X"])
    scored["h_P"] = normalize_negative(scored["g_P"])
    scored["H"] = sum(scored[key] * weight for key, weight in H_WEIGHTS.items())
    return scored


def enumerate_policy_candidates() -> pd.DataFrame:
    densities = np.linspace(ENERGY_DENSITY_MIN, ENERGY_DENSITY_MAX, ENERGY_DENSITY_POINTS)
    capacities = np.arange(
        CAPACITY_MIN_KWH,
        CAPACITY_MAX_KWH + 0.5 * CAPACITY_STEP_KWH,
        CAPACITY_STEP_KWH,
    )
    combos = build_lightweight_combinations()
    records: list[dict[str, object]] = []

    base_eta = usable_energy_fraction(BASE_CAPACITY_KWH, BASE_DENSITY_WH_PER_KG)
    base_range = reference_range_km(BASE_CAPACITY_KWH, base_eta, BASE_CERT_CONSUMPTION)
    base_usable = base_eta * BASE_CAPACITY_KWH

    for density in densities:
        for capacity in capacities:
            battery_mass = battery_mass_from_capacity(capacity, density)
            if battery_mass < BATTERY_MASS_MIN_KG:
                continue
            for _, combo in combos.iterrows():
                cm = curb_mass(capacity, density, float(combo["lightweight_kg"]))
                if cm >= VEHICLE_MASS_LIMIT_KG:
                    continue
                e_cert = certified_consumption(cm)
                e_lim = gb_limit(cm)
                m_e = e_lim - e_cert
                if m_e < -1e-12:
                    continue
                eta = usable_energy_fraction(capacity, density)
                r_ref = reference_range_km(capacity, eta, e_cert)
                cost_yuan = BATTERY_COST_YUAN_PER_KWH * capacity + float(combo["lightweight_cost_yuan"])
                records.append(
                    {
                        "density_wh_per_kg": density,
                        "capacity_kwh": capacity,
                        "battery_mass_kg": battery_mass,
                        "curb_mass_kg": cm,
                        "E_cert": e_cert,
                        "E_lim": e_lim,
                        "m_E": m_e,
                        "eta": eta,
                        "usable_kwh": eta * capacity,
                        "thermal_pressure": thermal_pressure_index(capacity, density),
                        "R_ref_km": r_ref,
                        "R_base_km": base_range,
                        "BASE_USABLE_KWH": base_usable,
                        "cost_yuan": cost_yuan,
                        **combo.to_dict(),
                    }
                )
    policy = pd.DataFrame.from_records(records)
    if policy.empty:
        raise RuntimeError("No policy-feasible candidates.")
    return composite_margin(policy)


def add_scenario_metrics(policy_df: pd.DataFrame, scenario: Scenario) -> pd.DataFrame:
    df = policy_df.copy()
    df["scenario"] = scenario.name
    df["scenario_label"] = scenario.label
    df["scenario_consumption"] = scenario.rho * df["E_cert"]
    df["scenario_range_km"] = (
        scenario.chi * 100.0 * df["eta"] * df["capacity_kwh"] / df["scenario_consumption"]
    )
    df["range_surplus_km"] = df["scenario_range_km"] - scenario.demand_km
    return df[df["range_surplus_km"] >= -1e-12].reset_index(drop=True)


def pareto_front(df: pd.DataFrame, minimize_cols: tuple[str, ...], maximize_cols: tuple[str, ...]) -> pd.DataFrame:
    if df.empty:
        return df.copy()
    values = df[list(minimize_cols + maximize_cols)].to_numpy(dtype=float)
    signs = np.array([1.0] * len(minimize_cols) + [-1.0] * len(maximize_cols))
    objective = values * signs
    dominated = np.zeros(len(df), dtype=bool)
    for i in range(len(df)):
        if dominated[i]:
            continue
        better_or_equal = np.all(objective <= objective[i] + 1e-12, axis=1)
        strictly_better = np.any(objective < objective[i] - 1e-12, axis=1)
        dominated[i] = bool(np.any(better_or_equal & strictly_better))
    return df.loc[~dominated].reset_index(drop=True)


def choose_representative(pareto_df: pd.DataFrame) -> pd.Series:
    if pareto_df.empty:
        raise RuntimeError("Pareto front is empty.")
    scored = pareto_df.copy()
    scored["h_cost"] = normalize_negative(scored["cost_yuan"])
    scored["h_range_score"] = normalize_positive(scored["scenario_range_km"])
    scored["recommend_score"] = (
        RECOMMEND_WEIGHTS["h_cost"] * scored["h_cost"]
        + RECOMMEND_WEIGHTS["h_range"] * scored["h_range_score"]
        + RECOMMEND_WEIGHTS["H"] * scored["H"]
    )
    return scored.sort_values(
        ["recommend_score", "H", "scenario_range_km", "cost_yuan", "capacity_kwh"],
        ascending=[False, False, False, True, True],
    ).iloc[0]


def solve_problem() -> tuple[pd.DataFrame, pd.DataFrame, dict[str, pd.DataFrame], pd.DataFrame]:
    policy = enumerate_policy_candidates()
    scenario_frames: list[pd.DataFrame] = []
    pareto_sets: dict[str, pd.DataFrame] = {}
    recommendations: list[pd.Series] = []

    for scenario in SCENARIOS:
        feasible = add_scenario_metrics(policy, scenario)
        scenario_frames.append(feasible)
        front = pareto_front(
            feasible,
            minimize_cols=("cost_yuan",),
            maximize_cols=("scenario_range_km", "H"),
        )
        front = front.sort_values(["cost_yuan", "scenario_range_km"]).reset_index(drop=True)
        pareto_sets[scenario.name] = front
        best = choose_representative(front).copy()
        best["scenario"] = scenario.name
        best["scenario_label"] = scenario.label
        best["scenario_demand_km"] = scenario.demand_km
        recommendations.append(best)

    return (
        policy,
        pd.concat(scenario_frames, ignore_index=True),
        pareto_sets,
        pd.DataFrame(recommendations).reset_index(drop=True),
    )


# =============================================================================
# Comparison with previous outputs
# =============================================================================


def load_previous_recommendations() -> pd.DataFrame:
    frames: list[pd.DataFrame] = []
    q1_path = TABLE_DIR / "q1_clean_recommendations.csv"
    q2_path = TABLE_DIR / "q2_clean_optimal_capacities.csv"
    q3_path = TABLE_DIR / "q3_final_base_optima.csv"

    if q1_path.exists():
        q1 = pd.read_csv(q1_path)
        frames.append(
            q1.assign(source="q1_clean")[
                [
                    "source",
                    "scenario",
                    "scenario_label",
                    "capacity_kwh",
                    "density_wh_per_kg",
                    "battery_mass_kg",
                    "lightweight_kg",
                    "curb_mass_kg",
                    "E_cert",
                    "E_lim",
                    "m_E",
                    "scenario_range_km",
                    "cost_yuan",
                ]
            ]
        )
    if q2_path.exists():
        q2 = pd.read_csv(q2_path)
        frames.append(
            q2.assign(source="q2_clean")[
                [
                    "source",
                    "scenario",
                    "scenario_label",
                    "capacity_kwh",
                    "density_wh_per_kg",
                    "battery_mass_kg",
                    "lightweight_kg",
                    "curb_mass_kg",
                    "E_cert",
                    "E_lim",
                    "m_E",
                    "scenario_range_km",
                    "cost_yuan",
                ]
            ]
        )
    if q3_path.exists():
        q3 = pd.read_csv(q3_path)
        rename = {
            "lightweight_short_label": "tech_label",
        }
        q3 = q3.rename(columns=rename)
        # q3 final base optima uses q2-style result columns.
        keep = [
            "scenario",
            "scenario_label",
            "capacity_kwh",
            "density_wh_per_kg",
            "battery_mass_kg",
            "scenario_range_km",
            "cost_yuan",
        ]
        available = [col for col in keep if col in q3.columns]
        q3_base = q3.assign(source="q3_final")[available + ["source"]]
        for missing in [
            "lightweight_kg",
            "curb_mass_kg",
            "E_cert",
            "E_lim",
            "m_E",
        ]:
            if missing not in q3_base.columns:
                q3_base[missing] = np.nan
        frames.append(
            q3_base[
                [
                    "source",
                    "scenario",
                    "scenario_label",
                    "capacity_kwh",
                    "density_wh_per_kg",
                    "battery_mass_kg",
                    "lightweight_kg",
                    "curb_mass_kg",
                    "E_cert",
                    "E_lim",
                    "m_E",
                    "scenario_range_km",
                    "cost_yuan",
                ]
            ]
        )

    if not frames:
        return pd.DataFrame()
    return pd.concat(frames, ignore_index=True)


def build_comparison(new_recommendations: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    previous = load_previous_recommendations()
    new_view = new_recommendations.assign(source="binary_coupling")[
        [
            "source",
            "scenario",
            "scenario_label",
            "capacity_kwh",
            "density_wh_per_kg",
            "battery_mass_kg",
            "lightweight_kg",
            "curb_mass_kg",
            "E_cert",
            "E_lim",
            "m_E",
            "scenario_range_km",
            "cost_yuan",
            "tech_label",
        ]
    ]
    all_view = pd.concat([new_view, previous], ignore_index=True, sort=False)

    rows: list[dict[str, object]] = []
    for _, new_row in new_view.iterrows():
        scenario = new_row["scenario"]
        for source in ["q1_clean", "q2_clean", "q3_final"]:
            old = previous[(previous["source"] == source) & (previous["scenario"] == scenario)]
            if old.empty:
                continue
            old_row = old.iloc[0]
            rows.append(
                {
                    "compare_to": source,
                    "scenario": scenario,
                    "scenario_label": new_row["scenario_label"],
                    "capacity_delta_kwh": new_row["capacity_kwh"] - old_row["capacity_kwh"],
                    "density_delta_wh_per_kg": new_row["density_wh_per_kg"] - old_row["density_wh_per_kg"],
                    "battery_mass_delta_kg": new_row["battery_mass_kg"] - old_row["battery_mass_kg"],
                    "lightweight_delta_kg": new_row["lightweight_kg"] - old_row["lightweight_kg"]
                    if pd.notna(old_row["lightweight_kg"])
                    else np.nan,
                    "range_delta_km": new_row["scenario_range_km"] - old_row["scenario_range_km"],
                    "cost_delta_yuan": new_row["cost_yuan"] - old_row["cost_yuan"],
                    "m_E_delta": new_row["m_E"] - old_row["m_E"] if pd.notna(old_row["m_E"]) else np.nan,
                }
            )
    return all_view, pd.DataFrame(rows)


def export_outputs(
    policy: pd.DataFrame,
    scenario_all: pd.DataFrame,
    pareto_sets: dict[str, pd.DataFrame],
    recommendations: pd.DataFrame,
    all_view: pd.DataFrame,
    delta_view: pd.DataFrame,
) -> None:
    safe_to_csv(policy, TABLE_DIR / "binary_coupling_policy_candidates.csv")
    safe_to_csv(scenario_all, TABLE_DIR / "binary_coupling_scenario_candidates.csv")
    safe_to_csv(recommendations, TABLE_DIR / "binary_coupling_recommendations.csv")
    safe_to_csv(all_view, TABLE_DIR / "binary_coupling_previous_comparison.csv")
    safe_to_csv(delta_view, TABLE_DIR / "binary_coupling_delta_comparison.csv")
    safe_to_csv(
        build_lightweight_combinations(),
        TABLE_DIR / "binary_coupling_lightweight_combinations.csv",
    )
    for scenario_name, front in pareto_sets.items():
        safe_to_csv(front, TABLE_DIR / f"binary_coupling_pareto_{scenario_name}.csv")


def safe_to_csv(df: pd.DataFrame, path: Path) -> Path:
    """Write a CSV, falling back to a rerun file if Windows refuses overwrite."""

    try:
        df.to_csv(path, index=False, encoding="utf-8-sig")
        return path
    except OSError:
        fallback = path.with_name(f"{path.stem}_rerun{path.suffix}")
        df.to_csv(fallback, index=False, encoding="utf-8-sig")
        return fallback


def write_report(
    policy: pd.DataFrame,
    scenario_all: pd.DataFrame,
    pareto_sets: dict[str, pd.DataFrame],
    recommendations: pd.DataFrame,
    all_view: pd.DataFrame,
    delta_view: pd.DataFrame,
) -> None:
    rec_cols = [
        "scenario_label",
        "capacity_kwh",
        "density_wh_per_kg",
        "battery_mass_kg",
        "tech_label",
        "lightweight_kg",
        "curb_mass_kg",
        "E_cert",
        "E_lim",
        "m_E",
        "scenario_range_km",
        "cost_yuan",
    ]
    combo_cols = ["tech_label", "z_CTP", "z_CTB", "z_CTC", "z_AL", "lightweight_kg", "lightweight_cost_yuan"]
    report = [
        "# 耦合-轻量化 0-1 模型代码运行与旧结果比较报告",
        "",
        "## 1. 运行入口",
        "",
        "- 新脚本：`05_code/coupling_lightweight_binary_solver.py`",
        "- 运行命令：`python 04_projects/WZU2026_A_EV_Battery/05_code/coupling_lightweight_binary_solver.py`",
        "",
        "## 2. 轻量化 0-1 组合",
        "",
        markdown_table(build_lightweight_combinations()[combo_cols]),
        "",
        "说明：这些减重值是等效情景参数，不是单项技术实测值。CTP/CTB/CTC 互斥，全铝车身可与其中一种电池集成路线组合；非零减重低于 100 kg 的组合不进入正式可行集。",
        "",
        "## 3. 求解规模",
        "",
        f"- 整车质量硬约束：`CM < {VEHICLE_MASS_LIMIT_KG:.0f} kg`。",
        f"- 政策合规候选解：{len(policy)} 个。",
        f"- 城市通勤场景可行解：{len(scenario_all[scenario_all['scenario'] == 'city'])} 个，Pareto 解：{len(pareto_sets['city'])} 个。",
        f"- 长途出行场景可行解：{len(scenario_all[scenario_all['scenario'] == 'long'])} 个，Pareto 解：{len(pareto_sets['long'])} 个。",
        "",
        "## 4. 新模型推荐结果",
        "",
        markdown_table(recommendations[rec_cols]),
        "",
        "## 5. 新旧结果汇总",
        "",
        markdown_table(
            all_view[
                [
                    "source",
                    "scenario_label",
                    "capacity_kwh",
                    "density_wh_per_kg",
                    "battery_mass_kg",
                    "lightweight_kg",
                    "scenario_range_km",
                    "cost_yuan",
                    "m_E",
                    "tech_label",
                ]
            ],
        ),
        "",
        "## 6. 与原先结果的差值",
        "",
        markdown_table(delta_view),
        "",
        "## 7. 解释",
        "",
        "新脚本采用容量 `x` 与能量密度 `e_b` 直接枚举，电池质量由 `m_b=1000x/e_b` 计算；原 Q1 clean 代码采用 `e_b,m_b` 枚举再派生容量。由于网格不同、轻量化组合从减重包改为 0-1 技术组合，推荐值允许出现小幅差异。",
        "",
        "与 Q2/Q3 的差异还来自目标函数不同：Q2/Q3 使用第一问三目标加续航适配、政策合规和轻量化的六目标综合得分；本脚本使用成本、续航和综合合规裕度 `H` 的 Pareto 筛选后代表方案规则。因此 Q2/Q3 的代表性容量不要求与本脚本完全一致。",
        "",
        "本次代码验证同步更新了新 0-1 耦合模型代码、结果表和比较报告；旧 Q1/Q2/Q3 结果仅作为对照读取。",
    ]
    (AUDIT_DIR / "binary_coupling_comparison_report.md").write_text("\n".join(report), encoding="utf-8")


def main() -> None:
    ensure_dirs()
    policy, scenario_all, pareto_sets, recommendations = solve_problem()
    all_view, delta_view = build_comparison(recommendations)
    export_outputs(policy, scenario_all, pareto_sets, recommendations, all_view, delta_view)
    write_report(policy, scenario_all, pareto_sets, recommendations, all_view, delta_view)
    print("Binary coupling solver completed.")
    print(markdown_table(recommendations[["scenario_label", "capacity_kwh", "density_wh_per_kg", "battery_mass_kg", "tech_label", "lightweight_kg", "scenario_range_km", "cost_yuan"]]))
    print("Report:", AUDIT_DIR / "binary_coupling_comparison_report.md")


if __name__ == "__main__":
    main()
