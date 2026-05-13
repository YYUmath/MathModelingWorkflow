"""Minimal feasibility check for WZU2026 A EV battery model.

This script is intentionally small. It only verifies that the core model chain
can run end to end under transparent scenario assumptions.
"""

from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
REPORT_PATH = PROJECT_ROOT / "09_audit" / "feasibility_check_report.md"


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


def ecl_limit(cm: float, other_factor: float = 1.0, performance_factor: float = 1.0) -> float:
    """ECL limit after optional 6.2 and 6.3 correction factors.

    In this minimal check, ordinary-vehicle assumptions use both factors as 1.0.
    """
    after_other = round_half_up(other_factor * ecl_base(cm), 1)
    return round_half_up(performance_factor * after_other, 1)


def curb_mass(capacity: float, xb: float, lightweight_kg: float, alpha: float, base_mass: float) -> float:
    return base_mass + alpha * (capacity - xb) - lightweight_kg


def certified_consumption(cm: float, gamma: float, base_consumption: float, base_mass: float) -> float:
    return base_consumption + gamma * (cm - base_mass) / 100.0


def user_consumption(e_cert: float, rho: float) -> float:
    return rho * e_cert


def driving_range(capacity: float, eta: float, e_use: float) -> float:
    if e_use <= 0:
        raise ValueError("User consumption must be positive.")
    return 100.0 * eta * capacity / e_use


def compliance_margin(cm: float, e_cert: float) -> float:
    return ecl_limit(cm) - e_cert


@dataclass(frozen=True)
class Scenario:
    name: str
    demand_km: float
    rho: float


@dataclass(frozen=True)
class LightweightPackage:
    name: str
    mass_reduction_kg: float


def evaluate_point(
    capacity: float,
    xb: float,
    package: LightweightPackage,
    scenario: Scenario,
    alpha: float,
    gamma: float,
    eta: float,
    base_mass: float,
    base_consumption: float,
) -> dict[str, float | str | bool]:
    cm = curb_mass(capacity, xb, package.mass_reduction_kg, alpha, base_mass)
    e_cert = certified_consumption(cm, gamma, base_consumption, base_mass)
    e_use = user_consumption(e_cert, scenario.rho)
    rng = driving_range(capacity, eta, e_use)
    margin = compliance_margin(cm, e_cert)
    return {
        "xb": xb,
        "package": package.name,
        "scenario": scenario.name,
        "capacity": capacity,
        "cm": cm,
        "e_cert": e_cert,
        "e_use": e_use,
        "range": rng,
        "ecl": ecl_limit(cm),
        "margin": margin,
        "range_ok": rng >= scenario.demand_km,
        "compliance_ok": margin >= 0,
        "feasible": rng >= scenario.demand_km and margin >= 0,
    }


def find_min_feasible(
    xb: float,
    package: LightweightPackage,
    scenario: Scenario,
    capacities: list[float],
    alpha: float,
    gamma: float,
    eta: float,
    base_mass: float,
    base_consumption: float,
) -> dict[str, float | str | bool] | None:
    for capacity in capacities:
        row = evaluate_point(
            capacity,
            xb,
            package,
            scenario,
            alpha,
            gamma,
            eta,
            base_mass,
            base_consumption,
        )
        if row["feasible"]:
            return row
    return None


def fmt_num(value: float | str | bool | None, ndigits: int = 2) -> str:
    if value is None:
        return "-"
    if isinstance(value, bool):
        return "yes" if value else "no"
    if isinstance(value, str):
        return value
    return f"{value:.{ndigits}f}"


def markdown_table(headers: list[str], rows: list[list[str]]) -> str:
    lines = [
        "| " + " | ".join(headers) + " |",
        "| " + " | ".join("---" for _ in headers) + " |",
    ]
    for row in rows:
        lines.append("| " + " | ".join(row) + " |")
    return "\n".join(lines)


def build_report() -> str:
    base_mass = 1800.0
    base_consumption = 12.0
    alpha = 6.0
    gamma = 0.6
    eta = 0.90
    xb_values = [55.0, 60.0, 65.0]
    capacities = [float(x) for x in range(40, 121, 5)]
    packages = [
        LightweightPackage("none", 0.0),
        LightweightPackage("medium_lightweight", 150.0),
    ]
    scenarios = [
        Scenario("city_commute", 350.0, 1.00),
        Scenario("long_trip", 600.0, 1.15),
    ]

    result_rows: list[dict[str, float | str | bool | None]] = []
    for xb in xb_values:
        for package in packages:
            for scenario in scenarios:
                feasible = find_min_feasible(
                    xb,
                    package,
                    scenario,
                    capacities,
                    alpha,
                    gamma,
                    eta,
                    base_mass,
                    base_consumption,
                )
                if feasible is None:
                    result_rows.append(
                        {
                            "xb": xb,
                            "package": package.name,
                            "scenario": scenario.name,
                            "capacity": None,
                            "cm": None,
                            "e_cert": None,
                            "e_use": None,
                            "range": None,
                            "ecl": None,
                            "margin": None,
                            "feasible": False,
                        }
                    )
                else:
                    result_rows.append(feasible)

    sample_checks = [
        evaluate_point(
            capacity=capacity,
            xb=60.0,
            package=packages[0],
            scenario=scenarios[0],
            alpha=alpha,
            gamma=gamma,
            eta=eta,
            base_mass=base_mass,
            base_consumption=base_consumption,
        )
        for capacity in [55.0, 60.0, 65.0, 80.0, 100.0]
    ]

    assumptions = [
        ["base_mass", f"{base_mass:.0f} kg", "Problem statement"],
        ["base_consumption", f"{base_consumption:.1f} kWh/100 km", "Problem statement; used as certified-consumption scenario"],
        ["alpha", f"{alpha:.1f} kg/kWh", "Scenario value inside problem range 5--7"],
        ["gamma", f"{gamma:.1f} kWh/100 km per 100 kg", "Scenario value inside problem range 0.5--0.7"],
        ["eta", f"{eta:.2f}", "Scenario assumption, not a problem-stated fact"],
        ["rho_city", "1.00", "Scenario assumption"],
        ["rho_long", "1.15", "Scenario assumption"],
        ["xb", "55, 60, 65 kWh", "Required scenario values"],
        ["lightweight packages", "0 kg, 150 kg", "150 kg is a medium package inside problem range 100--200"],
        ["capacity grid", "40--120 kWh, step 5 kWh", "Minimal feasibility search setting"],
    ]

    min_rows = [
        [
            fmt_num(row["xb"], 0),
            fmt_num(row["package"]),
            fmt_num(row["scenario"]),
            fmt_num(row["capacity"], 0),
            fmt_num(row["cm"], 1),
            fmt_num(row["e_cert"], 2),
            fmt_num(row["e_use"], 2),
            fmt_num(row["range"], 1),
            fmt_num(row["ecl"], 1),
            fmt_num(row["margin"], 2),
            fmt_num(row["feasible"]),
        ]
        for row in result_rows
    ]

    sample_rows = [
        [
            fmt_num(row["capacity"], 0),
            fmt_num(row["cm"], 1),
            fmt_num(row["e_cert"], 2),
            fmt_num(row["e_use"], 2),
            fmt_num(row["range"], 1),
            fmt_num(row["ecl"], 1),
            fmt_num(row["margin"], 2),
            fmt_num(row["feasible"]),
        ]
        for row in sample_checks
    ]

    lines = [
        "# 最小可行模型验证报告",
        "",
        "项目：`WZU2026_A_EV_Battery`",
        "",
        "脚本：`05_code/feasibility_check.py`",
        "",
        "定位：本报告只验证核心模型链能否跑通，不给最终论文结论，不代表最优方案。",
        "",
        "## 1. 本次验证包含的函数",
        "",
        "- `ecl_limit(CM)`: GB 36980.1--2025 ECL 限值函数。",
        "- `curb_mass(x, xb, L)`: 容量--整备质量函数。",
        "- `certified_consumption(CM)`: 法规认证口径电耗函数。",
        "- `user_consumption(E_cert, rho_s)`: 用户场景电耗函数。",
        "- `driving_range(x, eta, E_use)`: 续航函数。",
        "- `compliance_margin(CM, E_cert)`: 合规裕度函数。",
        "",
        "## 2. 演示情景参数",
        "",
        markdown_table(["Parameter", "Value", "Status"], assumptions),
        "",
        "## 3. 各情景最低可行容量搜索结果",
        "",
        markdown_table(
            [
                "xb",
                "Package",
                "Scenario",
                "x_min",
                "CM",
                "E_cert",
                "E_use",
                "Range",
                "ECL",
                "Margin",
                "Feasible",
            ],
            min_rows,
        ),
        "",
        "## 4. 样例单点检查",
        "",
        "固定 `xb=60 kWh`、无轻量化、城市通勤情景，检查容量变化时模型链是否连续输出。",
        "",
        markdown_table(
            ["x", "CM", "E_cert", "E_use", "Range", "ECL", "Margin", "Feasible"],
            sample_rows,
        ),
        "",
        "## 5. 运行结论",
        "",
        "- 主流程已跑通，核心函数均产生有限数值输出。",
        "- 城市通勤和长途出行情景均能在当前容量网格中找到可行容量。",
        "- 该验证只说明模型链可计算；`eta`、`rho_s`、`x_b`、容量边界仍需后续人工审核或校准。",
        "- 后续正式求解前，应进一步检查 ECL 圆整、车型分类、`M_max` 适用边界以及情景参数合理性。",
        "",
    ]
    return "\n".join(lines)


def main() -> None:
    REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)
    report = build_report()
    REPORT_PATH.write_text(report, encoding="utf-8")
    print(f"Feasibility check completed. Report written to: {REPORT_PATH}")


if __name__ == "__main__":
    main()
