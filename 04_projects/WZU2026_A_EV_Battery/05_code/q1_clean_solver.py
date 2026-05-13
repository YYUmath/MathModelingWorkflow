"""问题一独立求解脚本。

本脚本重新实现问题一，不导入旧版 `q1_v3_solver.py`，并将全部结果
保存为 `q1_clean_*` 前缀，避免与此前多轮试算文件发生冲突。

模型结构：
1. 政策合规性判定模型：GB 36980.1-2025 电耗限值 + 综合合规裕度；
2. 三者耦合模型：电池包能量密度 -> 整备质量 -> 电耗限值/认证电耗；
3. 分场景多目标规划：城市通勤与长途出行采用不同续航需求，形成不同可行域。

说明：题目未给出的工程参数均作为情景参数处理，不把它们伪装为真实车企测试数据。
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib import font_manager


# =============================================================================
# 路径配置
# =============================================================================

PROJECT_ROOT = Path(__file__).resolve().parents[1]
FIG_DIR = PROJECT_ROOT / "06_figures"
TABLE_DIR = PROJECT_ROOT / "07_tables"
AUDIT_DIR = PROJECT_ROOT / "09_audit"


# =============================================================================
# 基准参数与情景参数
# =============================================================================

# 基准车：用于构造相对变化模型，不代表某一具体车型公告数据。
BASE_MASS_KG = 1800.0
BASE_CERT_CONSUMPTION = 12.0
BASE_CAPACITY_KWH = 60.0
BASE_ALPHA_KG_PER_KWH = 6.0
BASE_DENSITY_WH_PER_KG = 1000.0 / BASE_ALPHA_KG_PER_KWH
BASE_BATTERY_MASS_KG = BASE_ALPHA_KG_PER_KWH * BASE_CAPACITY_KWH
VEHICLE_MASS_LIMIT_KG = 3500.0

# GB 36980.1-2025 合规判定中的电耗随整备质量变化系数。
GAMMA_KWH_PER_100KM_PER_100KG = 0.6
OTHER_CORRECTION_FACTOR = 1.0
PERFORMANCE_CORRECTION_FACTOR = 1.0

# 决策变量取值范围：电池包能量密度、动力电池质量、轻量化水平。
ENERGY_DENSITY_MIN = 1000.0 / 7.0
ENERGY_DENSITY_MAX = 1000.0 / 5.0
ENERGY_DENSITY_POINTS = 29
BATTERY_MASS_MIN_KG = 180.0
BATTERY_MASS_STEP_KG = 5.0
BATTERY_MASS_MAX_KG = 760.0
# 容量边界由包级能量密度范围和电池质量范围导出，避免人为搜索窗截断可行域。
CAPACITY_MIN_KWH = ENERGY_DENSITY_MIN * BATTERY_MASS_MIN_KG / 1000.0
CAPACITY_MAX_KWH = ENERGY_DENSITY_MAX * BATTERY_MASS_MAX_KG / 1000.0

# 综合合规裕度中的工程代理参数。
ETA_MIN = 0.86
ETA_MAX = 0.92
ETA_DENSITY_PENALTY = 0.060
ETA_CAPACITY_PENALTY = 0.012
THERMAL_DENSITY_EXPONENT = 1.30
THERMAL_MASS_COEFFICIENT = 0.0008
SAFETY_PRESSURE_PENALTY = 0.20

# 成本只作为问题一基础多目标中的经济性代理，不在耦合模型中解释为题目第三段重点。
BATTERY_COST_YUAN_PER_KWH = 800.0
LIGHTWEIGHT_COST_YUAN_PER_KG = 50.0

# 综合合规裕度权重：法规合规和续航潜力优先，其余工程因素作为辅助评价。
H_WEIGHTS = {
    "h_E": 0.30,
    "h_R": 0.25,
    "h_S": 0.20,
    "h_X": 0.15,
    "h_P": 0.10,
}

# 从 Pareto 集中选一个代表性容量时使用的报告规则，不替代 Pareto 结果。
RECOMMEND_WEIGHTS = {
    "h_cost": 0.45,
    "h_range": 0.25,
    "H": 0.30,
}


@dataclass(frozen=True)
class Scenario:
    """分场景续航需求。"""

    name: str
    label: str
    demand_km: float
    rho: float
    chi: float


@dataclass(frozen=True)
class LightweightLevel:
    """轻量化水平。"""

    name: str
    label: str
    reduction_kg: float


SCENARIOS = (
    Scenario("city", "城市通勤", demand_km=350.0, rho=1.00, chi=0.99),
    Scenario("long", "长途出行", demand_km=600.0, rho=1.15, chi=0.98),
)

LIGHTWEIGHT_LEVELS = (
    LightweightLevel("L0", "无轻量化", 0.0),
    LightweightLevel("L100", "包体集成减重100 kg", 100.0),
    LightweightLevel("L150", "车身-电池集成减重150 kg", 150.0),
    LightweightLevel("L200", "集成化+全铝车身减重200 kg", 200.0),
)


# =============================================================================
# 基础工具函数
# =============================================================================


def ensure_dirs() -> None:
    """创建项目输出目录。"""

    FIG_DIR.mkdir(parents=True, exist_ok=True)
    TABLE_DIR.mkdir(parents=True, exist_ok=True)
    AUDIT_DIR.mkdir(parents=True, exist_ok=True)


def set_chinese_style() -> None:
    """设置适合中文论文图的 Matplotlib 字体和线条风格。"""

    candidates = [
        "Microsoft YaHei",
        "SimHei",
        "Noto Sans CJK SC",
        "Source Han Sans SC",
        "Arial Unicode MS",
    ]
    available = {font.name for font in font_manager.fontManager.ttflist}
    chosen = next((font for font in candidates if font in available), "DejaVu Sans")
    plt.rcParams.update(
        {
            "font.family": chosen,
            "axes.unicode_minus": False,
            "figure.dpi": 160,
            "savefig.dpi": 300,
            "axes.linewidth": 0.8,
            "axes.edgecolor": "#333333",
            "axes.labelcolor": "#222222",
            "font.size": 9,
            "axes.titlesize": 11,
            "axes.labelsize": 10,
            "xtick.labelsize": 9,
            "ytick.labelsize": 9,
            "legend.fontsize": 8.5,
            "figure.titlesize": 12,
            "xtick.color": "#333333",
            "ytick.color": "#333333",
            "grid.color": "#d8d8d8",
            "grid.linewidth": 0.6,
            "legend.frameon": False,
        }
    )


def round_half_up(value: float, ndigits: int = 1) -> float:
    """按四舍五入方式保留小数，用于模拟标准限值中的一位小数规则。"""

    factor = 10**ndigits
    return math.floor(value * factor + 0.5) / factor


def normalize_positive(values: pd.Series) -> pd.Series:
    """越大越优指标归一化。"""

    span = values.max() - values.min()
    if span <= 1e-12:
        return pd.Series(np.ones(len(values)), index=values.index)
    return (values - values.min()) / span


def normalize_negative(values: pd.Series) -> pd.Series:
    """越小越优指标归一化。"""

    span = values.max() - values.min()
    if span <= 1e-12:
        return pd.Series(np.ones(len(values)), index=values.index)
    return (values.max() - values) / span


def markdown_table(df: pd.DataFrame, float_digits: int = 3) -> str:
    """生成不依赖 tabulate 的 Markdown 表格。"""

    if df.empty:
        return "（无记录）"

    table = df.copy()
    for col in table.columns:
        if pd.api.types.is_float_dtype(table[col]):
            table[col] = table[col].map(lambda x: f"{x:.{float_digits}f}")
        else:
            table[col] = table[col].astype(str)

    lines = [
        "| " + " | ".join(table.columns) + " |",
        "| " + " | ".join(["---"] * len(table.columns)) + " |",
    ]
    for _, row in table.iterrows():
        lines.append("| " + " | ".join(row.astype(str)) + " |")
    return "\n".join(lines)


def save_figure(fig: plt.Figure, stem: str) -> None:
    """同时保存 PNG 与 SVG，并避免标题或坐标轴裁切。"""

    fig.savefig(FIG_DIR / f"{stem}.png", bbox_inches="tight", pad_inches=0.08)
    fig.savefig(FIG_DIR / f"{stem}.svg", bbox_inches="tight", pad_inches=0.08)


# =============================================================================
# 政策合规性判定模型
# =============================================================================


def gb_base_limit(cm_kg: float) -> float:
    """GB 36980.1-2025 中普通纯电动乘用车电耗基础限值。"""

    if cm_kg <= 1090.0:
        value = 10.1
    elif cm_kg <= 2710.0:
        value = 0.00556 * (cm_kg - 1780.0) + 13.92
    else:
        value = 19.1
    return round_half_up(value, 1)


def gb_limit(cm_kg: float) -> float:
    """经修正系数处理后的电耗限值。"""

    after_other = round_half_up(OTHER_CORRECTION_FACTOR * gb_base_limit(cm_kg), 1)
    after_performance = round_half_up(PERFORMANCE_CORRECTION_FACTOR * after_other, 1)
    return round_half_up(after_performance, 1)


def usable_energy_fraction(capacity_kwh: float, density_wh_per_kg: float) -> float:
    """可用电量比例，作为电池耐久性、电芯一致性与热管理余量的代理。"""

    density_level = (density_wh_per_kg - ENERGY_DENSITY_MIN) / (
        ENERGY_DENSITY_MAX - ENERGY_DENSITY_MIN
    )
    capacity_level = max(0.0, (capacity_kwh - BASE_CAPACITY_KWH) / (CAPACITY_MAX_KWH - BASE_CAPACITY_KWH))
    eta = ETA_MAX - ETA_DENSITY_PENALTY * density_level**2 - ETA_CAPACITY_PENALTY * capacity_level**2
    return float(np.clip(eta, ETA_MIN, ETA_MAX))


def thermal_pressure_index(
    battery_mass_kg: float,
    density_wh_per_kg: float,
) -> float:
    """热管理与耐久性压力指数，数值越大表示工程余量越紧张。"""

    density_ratio = density_wh_per_kg / BASE_DENSITY_WH_PER_KG
    mass_excess = max(0.0, battery_mass_kg - BASE_BATTERY_MASS_KG)
    return density_ratio**THERMAL_DENSITY_EXPONENT * (
        1.0 + THERMAL_MASS_COEFFICIENT * mass_excess
    )


def composite_margin(df: pd.DataFrame) -> pd.DataFrame:
    """计算综合合规裕度 H。

    五个初始指标分别对应法规、续航、安全、体验、性能。不同量纲指标先归一化，
    再按权重加权求和。
    """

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


# =============================================================================
# 三者耦合模型
# =============================================================================


def capacity_from_decision(
    density_wh_per_kg: float,
    battery_mass_kg: float,
) -> float:
    """由能量密度和电池质量得到电池容量。"""

    return density_wh_per_kg * battery_mass_kg / 1000.0


def curb_mass_from_decision(
    battery_mass_kg: float,
    lightweight_kg: float,
) -> float:
    """整备质量由基准车质量、电池质量变化和轻量化水平共同决定。"""

    return BASE_MASS_KG + battery_mass_kg - BASE_BATTERY_MASS_KG - lightweight_kg


def certified_consumption(cm_kg: float) -> float:
    """认证电耗随整备质量变化的近似关系。"""

    return BASE_CERT_CONSUMPTION + GAMMA_KWH_PER_100KM_PER_100KG * (
        cm_kg - BASE_MASS_KG
    ) / 100.0


def reference_range_km(
    capacity_kwh: float,
    eta: float,
    e_cert: float,
) -> float:
    """标准工况下的理论续航。"""

    return 100.0 * eta * capacity_kwh / e_cert


def total_cost_yuan(capacity_kwh: float, lightweight_kg: float) -> float:
    """容量与轻量化的一阶经济性代理。"""

    return (
        BATTERY_COST_YUAN_PER_KWH * capacity_kwh
        + LIGHTWEIGHT_COST_YUAN_PER_KG * lightweight_kg
    )


def enumerate_policy_candidates() -> pd.DataFrame:
    """枚举政策合规候选集。

    决策变量是电池包能量密度、动力电池质量和轻量化水平；容量、整备质量、
    电耗限值和综合合规裕度均由模型公式导出。
    """

    records: list[dict[str, float | str]] = []
    densities = np.linspace(ENERGY_DENSITY_MIN, ENERGY_DENSITY_MAX, ENERGY_DENSITY_POINTS)
    battery_masses = np.arange(
        BATTERY_MASS_MIN_KG,
        BATTERY_MASS_MAX_KG + 0.5 * BATTERY_MASS_STEP_KG,
        BATTERY_MASS_STEP_KG,
    )

    base_eta = usable_energy_fraction(BASE_CAPACITY_KWH, BASE_DENSITY_WH_PER_KG)
    base_range = reference_range_km(BASE_CAPACITY_KWH, base_eta, BASE_CERT_CONSUMPTION)
    base_usable = base_eta * BASE_CAPACITY_KWH

    for density in densities:
        for battery_mass in battery_masses:
            capacity = capacity_from_decision(density, battery_mass)
            if capacity < CAPACITY_MIN_KWH:
                continue

            for level in LIGHTWEIGHT_LEVELS:
                cm = curb_mass_from_decision(battery_mass, level.reduction_kg)
                if cm >= VEHICLE_MASS_LIMIT_KG:
                    continue
                e_cert = certified_consumption(cm)
                e_lim = gb_limit(cm)
                compliance_margin = e_lim - e_cert
                if compliance_margin < -1e-12:
                    continue

                eta = usable_energy_fraction(capacity, density)
                r_ref = reference_range_km(capacity, eta, e_cert)
                records.append(
                    {
                        "density_wh_per_kg": density,
                        "battery_mass_kg": battery_mass,
                        "lightweight_level": level.name,
                        "lightweight_label": level.label,
                        "lightweight_kg": level.reduction_kg,
                        "capacity_kwh": capacity,
                        "curb_mass_kg": cm,
                        "E_cert": e_cert,
                        "E_lim": e_lim,
                        "m_E": compliance_margin,
                        "eta": eta,
                        "usable_kwh": eta * capacity,
                        "thermal_pressure": thermal_pressure_index(battery_mass, density),
                        "R_ref_km": r_ref,
                        "R_base_km": base_range,
                        "BASE_USABLE_KWH": base_usable,
                        "cost_yuan": total_cost_yuan(capacity, level.reduction_kg),
                    }
                )

    candidates = pd.DataFrame.from_records(records)
    if candidates.empty:
        raise RuntimeError("政策合规候选集为空，请检查参数范围。")
    return composite_margin(candidates)


# =============================================================================
# 分场景多目标规划
# =============================================================================


def add_scenario_metrics(policy_df: pd.DataFrame, scenario: Scenario) -> pd.DataFrame:
    """加入场景续航需求并筛选场景可行集。"""

    df = policy_df.copy()
    df["scenario"] = scenario.name
    df["scenario_label"] = scenario.label
    df["scenario_consumption"] = scenario.rho * df["E_cert"]
    df["scenario_range_km"] = (
        scenario.chi * 100.0 * df["eta"] * df["capacity_kwh"] / df["scenario_consumption"]
    )
    df["range_surplus_km"] = df["scenario_range_km"] - scenario.demand_km
    return df[df["range_surplus_km"] >= -1e-12].reset_index(drop=True)


def pareto_front(
    df: pd.DataFrame,
    minimize_cols: tuple[str, ...],
    maximize_cols: tuple[str, ...],
) -> pd.DataFrame:
    """筛选 Pareto 非支配解。"""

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
    """从 Pareto 集中选择一个代表性容量方案。"""

    if pareto_df.empty:
        raise RuntimeError("Pareto 集为空，无法给出代表性方案。")

    scored = pareto_df.copy()
    scored["h_cost"] = normalize_negative(scored["cost_yuan"])
    scored["h_range_score"] = normalize_positive(scored["scenario_range_km"])
    scored["recommend_score"] = (
        RECOMMEND_WEIGHTS["h_cost"] * scored["h_cost"]
        + RECOMMEND_WEIGHTS["h_range"] * scored["h_range_score"]
        + RECOMMEND_WEIGHTS["H"] * scored["H"]
    )
    scored = scored.sort_values(
        by=[
            "recommend_score",
            "H",
            "scenario_range_km",
            "cost_yuan",
            "capacity_kwh",
        ],
        ascending=[False, False, False, True, True],
    )
    return scored.iloc[0]


def solve_problem() -> tuple[pd.DataFrame, pd.DataFrame, dict[str, pd.DataFrame], pd.DataFrame]:
    """运行问题一完整求解流程。"""

    policy = enumerate_policy_candidates()
    scenario_frames = []
    pareto_sets: dict[str, pd.DataFrame] = {}
    recommendations = []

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

    scenario_all = pd.concat(scenario_frames, ignore_index=True)
    recommendation_df = pd.DataFrame(recommendations).reset_index(drop=True)
    return policy, scenario_all, pareto_sets, recommendation_df


# =============================================================================
# 输出表格、诊断与图形
# =============================================================================


def export_tables(
    policy: pd.DataFrame,
    scenario_all: pd.DataFrame,
    pareto_sets: dict[str, pd.DataFrame],
    recommendations: pd.DataFrame,
) -> None:
    """保存核心结果表。"""

    policy.to_csv(TABLE_DIR / "q1_clean_policy_candidates.csv", index=False, encoding="utf-8-sig")
    scenario_all.to_csv(TABLE_DIR / "q1_clean_scenario_candidates.csv", index=False, encoding="utf-8-sig")
    recommendations.to_csv(TABLE_DIR / "q1_clean_recommendations.csv", index=False, encoding="utf-8-sig")

    for scenario_name, front in pareto_sets.items():
        front.to_csv(TABLE_DIR / f"q1_clean_pareto_{scenario_name}.csv", index=False, encoding="utf-8-sig")


def density_diagnostic(
    policy: pd.DataFrame,
    scenario_all: pd.DataFrame,
    pareto_sets: dict[str, pd.DataFrame],
    recommendations: pd.DataFrame,
) -> pd.DataFrame:
    """检查最优结果是否仍然退化为“能量密度越大越好”。"""

    rows: list[dict[str, float | str | bool]] = []
    density_max = ENERGY_DENSITY_MAX

    rows.append(
        {
            "set_name": "policy_feasible",
            "n": len(policy),
            "upper_density_share": float(np.mean(np.isclose(policy["density_wh_per_kg"], density_max))),
            "mean_density": policy["density_wh_per_kg"].mean(),
            "max_density": policy["density_wh_per_kg"].max(),
            "recommended_at_upper_density": False,
        }
    )

    for scenario in SCENARIOS:
        feasible = scenario_all[scenario_all["scenario"] == scenario.name]
        front = pareto_sets[scenario.name]
        rec = recommendations[recommendations["scenario"] == scenario.name].iloc[0]
        rows.append(
            {
                "set_name": f"{scenario.name}_feasible",
                "n": len(feasible),
                "upper_density_share": float(np.mean(np.isclose(feasible["density_wh_per_kg"], density_max))),
                "mean_density": feasible["density_wh_per_kg"].mean(),
                "max_density": feasible["density_wh_per_kg"].max(),
                "recommended_at_upper_density": bool(np.isclose(rec["density_wh_per_kg"], density_max)),
            }
        )
        rows.append(
            {
                "set_name": f"{scenario.name}_pareto",
                "n": len(front),
                "upper_density_share": float(np.mean(np.isclose(front["density_wh_per_kg"], density_max))),
                "mean_density": front["density_wh_per_kg"].mean(),
                "max_density": front["density_wh_per_kg"].max(),
                "recommended_at_upper_density": bool(np.isclose(rec["density_wh_per_kg"], density_max)),
            }
        )

    diagnostic = pd.DataFrame(rows)
    diagnostic.to_csv(TABLE_DIR / "q1_clean_density_diagnostic.csv", index=False, encoding="utf-8-sig")
    return diagnostic


def plot_coupling_surface(
    policy: pd.DataFrame,
    recommendations: pd.DataFrame,
) -> None:
    """图1：用等值线图展示能量密度、整备质量与电耗限值裕度的耦合。

    横轴为电池包能量密度，纵轴为容量。给定容量时，能量密度越高，
    所需电池质量越小，进而改变整备质量和电耗限值裕度。图中颜色表示
    电耗限值裕度，虚线表示整备质量等值线。
    """

    densities = np.linspace(ENERGY_DENSITY_MIN, ENERGY_DENSITY_MAX, 180)
    capacities = np.linspace(CAPACITY_MIN_KWH, CAPACITY_MAX_KWH, 180)
    density_grid, capacity_grid = np.meshgrid(densities, capacities)

    panels = [
        ("无轻量化", 0.0),
        ("减重200 kg", 200.0),
    ]
    fig, axes = plt.subplots(1, 2, figsize=(8.5, 3.6), sharey=True, constrained_layout=True)

    all_margins = []
    for _, lightweight in panels:
        battery_mass = 1000.0 * capacity_grid / density_grid
        cm = BASE_MASS_KG + battery_mass - BASE_BATTERY_MASS_KG - lightweight
        e_cert = certified_consumption(cm)
        e_lim = np.vectorize(gb_limit)(cm)
        all_margins.append(e_lim - e_cert)
    vmin = min(float(np.nanmin(margin)) for margin in all_margins)
    vmax = max(float(np.nanmax(margin)) for margin in all_margins)
    levels = np.linspace(vmin, vmax, 12)

    last_contour = None
    for ax, (title, lightweight) in zip(axes, panels):
        battery_mass = 1000.0 * capacity_grid / density_grid
        cm = BASE_MASS_KG + battery_mass - BASE_BATTERY_MASS_KG - lightweight
        e_cert = certified_consumption(cm)
        e_lim = np.vectorize(gb_limit)(cm)
        margin = e_lim - e_cert

        last_contour = ax.contourf(
            density_grid,
            capacity_grid,
            margin,
            levels=levels,
            cmap="YlGnBu",
            extend="both",
        )
        for collection in getattr(last_contour, "collections", []):
            collection.set_rasterized(True)
        contour = ax.contour(
            density_grid,
            capacity_grid,
            cm,
            levels=[1500, 1700, 1900, 2100],
            colors="#555555",
            linewidths=0.65,
            linestyles="--",
        )
        ax.clabel(contour, fmt="%d kg", fontsize=7)

        rec = recommendations[np.isclose(recommendations["lightweight_kg"], lightweight)]
        if not rec.empty:
            ax.scatter(
                rec["density_wh_per_kg"],
                rec["capacity_kwh"],
                s=70,
                facecolors="white",
                edgecolors="#c45a3c",
                linewidths=1.4,
                zorder=5,
            )
            for _, row in rec.iterrows():
                ax.annotate(
                    f"{row['scenario_label']} {row['capacity_kwh']:.1f} kWh",
                    xy=(row["density_wh_per_kg"], row["capacity_kwh"]),
                    xytext=(5, 5),
                    textcoords="offset points",
                    fontsize=7.8,
                )

        ax.set_title(title)
        ax.set_xlabel(r"电池包能量密度 $e_b$ (Wh/kg)")
        ax.grid(True, linestyle="--", alpha=0.36)
    axes[0].set_ylabel("电池容量 x (kWh)")
    cb = fig.colorbar(last_contour, ax=axes, pad=0.012, fraction=0.035)
    cb.set_label(r"电耗限值裕度 $m_E$ (kWh/100km)")
    save_figure(fig, "q1_clean_fig1_density_mass_limit")
    plt.close(fig)


def plot_scenario_pareto(pareto_sets: dict[str, pd.DataFrame], recommendations: pd.DataFrame) -> None:
    """图2：两个场景的 Pareto 前沿。"""

    colors = {"city": "#2f6f9f", "long": "#c45a3c"}
    fig, axes = plt.subplots(1, 2, figsize=(8.5, 3.7), sharey=False, constrained_layout=True)

    for ax, scenario in zip(axes, SCENARIOS):
        front = pareto_sets[scenario.name]
        if front.empty:
            continue
        plot_front = front.sort_values("cost_yuan").reset_index(drop=True)
        if len(plot_front) > 650:
            idx = np.linspace(0, len(plot_front) - 1, 650).round().astype(int)
            plot_front = plot_front.iloc[idx]
        scatter = ax.scatter(
            plot_front["cost_yuan"] / 10000.0,
            plot_front["scenario_range_km"],
            c=plot_front["H"],
            cmap="viridis",
            s=12,
            alpha=0.68,
            marker="o",
            rasterized=True,
        )
        ax.axhline(
            scenario.demand_km,
            color=colors[scenario.name],
            linestyle="--",
            linewidth=1.0,
            alpha=0.75,
        )
        row = recommendations[recommendations["scenario"] == scenario.name].iloc[0]
        ax.scatter(
            row["cost_yuan"] / 10000.0,
            row["scenario_range_km"],
            s=115,
            facecolors="none",
            edgecolors=colors[row["scenario"]],
            linewidths=1.8,
        )
        ax.annotate(
            f"{row['capacity_kwh']:.1f} kWh",
            xy=(row["cost_yuan"] / 10000.0, row["scenario_range_km"]),
            xytext=(6, 7),
            textcoords="offset points",
            fontsize=8,
        )
        ax.text(
            0.03,
            0.94,
            f"{scenario.label}\n需求线：{scenario.demand_km:.0f} km",
            transform=ax.transAxes,
            ha="left",
            va="top",
            fontsize=8.5,
            color="#222222",
        )
        ax.set_title(scenario.label)
        ax.set_xlabel("代理成本 (万元)")
        ax.set_ylabel("场景修正续航 (km)")
        ax.grid(True, linestyle="--", alpha=0.50)
        y_min = max(0.0, scenario.demand_km - 40.0)
        y_max = front["scenario_range_km"].max() + 0.04 * (
            front["scenario_range_km"].max() - y_min
        )
        ax.set_ylim(y_min, y_max)

    cb = fig.colorbar(scatter, ax=axes, pad=0.015, fraction=0.035)
    cb.set_label("综合合规裕度 H")
    save_figure(fig, "q1_clean_fig2_scenario_pareto")
    plt.close(fig)


def plot_recommendations(recommendations: pd.DataFrame) -> None:
    """图3：以横向小面板展示推荐方案的关键指标。"""

    data = recommendations.sort_values("scenario").copy()
    labels = data["scenario_label"].tolist()
    y_pos = np.arange(len(labels))
    colors = ["#4c78a8", "#dd8452"]
    panels = [
        ("capacity_kwh", "容量", "kWh", 1),
        ("density_wh_per_kg", "能量密度", "Wh/kg", 1),
        ("scenario_range_km", "场景续航", "km", 1),
        ("H", "综合合规裕度", "", 3),
    ]

    fig, axes = plt.subplots(1, 4, figsize=(9.0, 2.6), sharey=False, constrained_layout=True)
    for ax, (col, title, unit, digits) in zip(axes, panels):
        values = data[col].to_numpy(dtype=float)
        ax.barh(y_pos, values, color=colors, height=0.46)
        ax.set_title(title)
        ax.set_yticks(y_pos)
        if ax is axes[0]:
            ax.set_yticklabels(labels)
        else:
            ax.set_yticklabels([])
        ax.grid(axis="x", linestyle="--", alpha=0.42)
        ax.set_xlim(0, values.max() * 1.23)
        for y, value in zip(y_pos, values):
            text = f"{value:.{digits}f}" + (f" {unit}" if unit else "")
            ax.text(value + values.max() * 0.025, y, text, va="center", fontsize=8)
        if ax is not axes[0]:
            ax.tick_params(axis="y", length=0)

    save_figure(fig, "q1_clean_fig3_recommendation")
    plt.close(fig)


def export_reports(
    policy: pd.DataFrame,
    scenario_all: pd.DataFrame,
    pareto_sets: dict[str, pd.DataFrame],
    recommendations: pd.DataFrame,
    diagnostic: pd.DataFrame,
) -> None:
    """写出运行报告与能量密度诊断。"""

    rec_cols = [
        "scenario_label",
        "capacity_kwh",
        "density_wh_per_kg",
        "battery_mass_kg",
        "lightweight_label",
        "curb_mass_kg",
        "E_cert",
        "E_lim",
        "scenario_range_km",
        "H",
        "cost_yuan",
    ]
    rec_view = recommendations[rec_cols].rename(
        columns={
            "scenario_label": "场景",
            "capacity_kwh": "容量(kWh)",
            "density_wh_per_kg": "能量密度(Wh/kg)",
            "battery_mass_kg": "电池质量(kg)",
            "lightweight_label": "轻量化水平",
            "curb_mass_kg": "整备质量(kg)",
            "E_cert": "认证电耗",
            "E_lim": "电耗限值",
            "scenario_range_km": "场景续航(km)",
            "H": "综合合规裕度",
            "cost_yuan": "代理成本(元)",
        }
    )

    pareto_lines = []
    for scenario in SCENARIOS:
        front = pareto_sets[scenario.name]
        feasible = scenario_all[scenario_all["scenario"] == scenario.name]
        pareto_lines.append(
            f"- {scenario.label}：场景可行解 {len(feasible)} 个，Pareto 非支配解 {len(front)} 个。"
        )

    report = f"""# 问题一 clean 版代码运行报告

## 代码入口

- 脚本：`04_projects/WZU2026_A_EV_Battery/05_code/q1_clean_solver.py`
- 运行命令：`python 04_projects/WZU2026_A_EV_Battery/05_code/q1_clean_solver.py`
- 输出前缀：`q1_clean_*`

## 模型边界

- 决策变量：电池包能量密度 `e_b`、动力电池质量 `m_b`、轻量化水平 `L`。
- 派生变量：电池容量 `x=e_b m_b/1000`、整备质量 `CM`、认证电耗 `E_cert`、电耗限值 `E_lim`。
- 硬筛选：容量取值范围、整车整备质量 `CM<3500 kg`、电耗限值合规、分场景续航需求。
- 工程因素：续航、安全、体验、性能等均进入综合合规裕度 `H`，不再作为主导边界约束。

## 结果规模

- 政策合规候选解：{len(policy)} 个。
{chr(10).join(pareto_lines)}

## 推荐容量

{markdown_table(rec_view, float_digits=3)}

## 图表用途

- `q1_clean_fig1_density_mass_limit`：解释电池能量密度、整备质量、电耗限值裕度三者耦合。
- `q1_clean_fig2_scenario_pareto`：比较城市通勤与长途出行两个场景的 Pareto 前沿。
- `q1_clean_fig3_recommendation`：给出两个场景推荐容量、能量密度和综合合规裕度。

## 可复现性说明

本脚本未调用外部网络或随机优化器，结果由显式网格枚举、Pareto 筛选和固定报告规则得到。
"""
    (AUDIT_DIR / "q1_clean_run_report.md").write_text(report, encoding="utf-8")

    diag_report = f"""# 能量密度退化诊断

本诊断用于检查结果是否仍表现为“电池能量密度越大越好”。若推荐方案总是落在
能量密度上界 {ENERGY_DENSITY_MAX:.3f} Wh/kg，说明综合裕度或报告规则仍可能不足。

{markdown_table(diagnostic, float_digits=4)}

结论：推荐方案是否落在能量密度上界见 `recommended_at_upper_density` 字段；若为 False，
说明当前综合合规裕度中的可用电量、热管理与耐久性代理已经对高密度方案形成温和惩罚，
但该惩罚没有被设置成硬约束或主导边界。
"""
    (AUDIT_DIR / "q1_clean_density_diagnostic.md").write_text(diag_report, encoding="utf-8")


def main() -> None:
    """主入口。"""

    ensure_dirs()
    set_chinese_style()
    policy, scenario_all, pareto_sets, recommendations = solve_problem()
    diagnostic = density_diagnostic(policy, scenario_all, pareto_sets, recommendations)

    export_tables(policy, scenario_all, pareto_sets, recommendations)
    plot_coupling_surface(policy, recommendations)
    plot_scenario_pareto(pareto_sets, recommendations)
    plot_recommendations(recommendations)
    export_reports(policy, scenario_all, pareto_sets, recommendations, diagnostic)

    print("问题一 clean 版求解完成。")
    print(recommendations[["scenario_label", "capacity_kwh", "density_wh_per_kg", "scenario_range_km", "H"]])


if __name__ == "__main__":
    main()
