from __future__ import annotations

from itertools import combinations
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "03_data"
TABLES = ROOT / "07_tables"
FIGURES = ROOT / "06_figures"
AUDIT = ROOT / "09_audit"

plt.rcParams["font.sans-serif"] = ["SimHei", "Microsoft YaHei", "Arial Unicode MS", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False

CELL_LABELS = {
    "A_old_town": "A 老城区",
    "B_commercial": "B 商业区",
    "C_low_junction": "C 低洼节点",
    "D_residential": "D 居住区",
    "E_park_sponge": "E 公园海绵区",
    "F_station_hub": "F 交通枢纽",
}

SCENARIO_LABELS = {
    "no_action": "无行动",
    "greedy_baseline": "贪心基线",
    "optimized_combined": "组合优化",
}


def ensure_dirs() -> None:
    for path in (TABLES, FIGURES, AUDIT):
        path.mkdir(parents=True, exist_ok=True)


def runoff_coefficient(impervious: float) -> float:
    # Synthetic pressure-test relation: pervious land still contributes runoff.
    return 0.20 + 0.70 * impervious


def simulate(cells: pd.DataFrame, rain: pd.DataFrame, mobile_pumps: set[str] | None = None) -> tuple[pd.DataFrame, pd.DataFrame]:
    mobile_pumps = mobile_pumps or set()
    rows = []
    summary_rows = []
    dt_h = 0.5
    dt_s = dt_h * 3600.0
    for _, cell in cells.iterrows():
        name = cell["cell"]
        coeff = runoff_coefficient(cell["impervious_ratio"])
        storage = cell["storage_1e4_m3"] * 10000.0
        pond = 0.0
        effective_area = cell["area_km2"] * 1_000_000.0 * 0.18
        max_depth = 0.0
        max_volume = 0.0
        peak_time = 0
        duration = 0.0
        mobile_extra = 0.8 if name in mobile_pumps else 0.0
        for _, r in rain.iterrows():
            rainfall_depth_m = (r["intensity_mm_h"] / 1000.0) * dt_h
            inflow = coeff * rainfall_depth_m * cell["area_km2"] * 1_000_000.0
            capacity = (cell["pipe_capacity_m3s"] + cell["pump_capacity_m3s"] + mobile_extra) * dt_s
            raw_water = pond + inflow
            drained = min(raw_water, capacity)
            after_drain = raw_water - drained
            pond = max(0.0, after_drain - storage)
            depth = pond / effective_area
            if depth > 0:
                duration += dt_h
            if depth > max_depth:
                max_depth = depth
                max_volume = pond
                peak_time = int(r["interval_min_end"])
            rows.append(
                {
                    "cell": name,
                    "time_min": int(r["interval_min_end"]),
                    "inflow_m3": round(inflow, 2),
                    "drained_m3": round(drained, 2),
                    "ponding_volume_m3": round(pond, 2),
                    "ponding_depth_m": round(depth, 4),
                    "mobile_pump": int(name in mobile_pumps),
                }
            )
        summary_rows.append(
            {
                "cell": name,
                "runoff_coeff": round(coeff, 3),
                "max_ponding_depth_m": round(max_depth, 4),
                "max_ponding_volume_m3": round(max_volume, 2),
                "peak_time_min": peak_time,
                "ponding_duration_h": round(duration, 2),
            }
        )
    return pd.DataFrame(rows), pd.DataFrame(summary_rows)


def normalize(series: pd.Series) -> pd.Series:
    mn, mx = series.min(), series.max()
    if mx == mn:
        return pd.Series([0.0] * len(series), index=series.index)
    return (series - mn) / (mx - mn)


def risk_table(cells: pd.DataFrame, summary: pd.DataFrame, exposure_factor: pd.Series | None = None) -> pd.DataFrame:
    merged = cells.merge(summary, on="cell", how="left")
    exposure_factor = exposure_factor if exposure_factor is not None else pd.Series(1.0, index=merged.index)
    hazard_depth = normalize(merged["max_ponding_depth_m"])
    hazard_duration = normalize(merged["ponding_duration_h"])
    pop = normalize(merged["population_1e4"])
    road = normalize(merged["road_importance"])
    risk = 0.35 * hazard_depth + 0.20 * hazard_duration + 0.25 * pop + 0.20 * road
    risk = risk * exposure_factor.to_numpy()
    result = merged[["cell", "max_ponding_depth_m", "ponding_duration_h", "population_1e4", "road_importance"]].copy()
    result["risk_index"] = risk.round(4)
    result["risk_grade"] = pd.cut(
        result["risk_index"],
        bins=[-0.01, 0.25, 0.50, 0.75, 10],
        labels=["low", "medium", "high", "severe"],
    )
    return result.sort_values("risk_index", ascending=False)


def residual_score(cells: pd.DataFrame, risk: pd.DataFrame, pumps: set[str], barriers: dict[str, int], traffic: set[str]) -> float:
    _, summary = simulate(cells, pd.read_csv(DATA / "synthetic_rainfall.csv"), pumps)
    exposure = pd.Series(1.0, index=range(len(cells)))
    cell_to_idx = {c: i for i, c in enumerate(cells["cell"])}
    for cell, count in barriers.items():
        exposure.iloc[cell_to_idx[cell]] *= max(0.70, 1.0 - 0.12 * count)
    for cell in traffic:
        exposure.iloc[cell_to_idx[cell]] *= 0.86
    scored = risk_table(cells, summary, exposure)
    return float(scored["risk_index"].sum())


def greedy_plan(cells: pd.DataFrame, base_risk: pd.DataFrame) -> tuple[set[str], dict[str, int], set[str]]:
    order = list(base_risk["cell"])
    pumps = set(order[:3])
    barriers = {cell: 0 for cell in cells["cell"]}
    for cell in order[:3]:
        barriers[cell] = 2
    traffic = set(order[:4])
    return pumps, barriers, traffic


def optimized_plan(cells: pd.DataFrame, base_risk: pd.DataFrame) -> tuple[set[str], dict[str, int], set[str], float]:
    candidate_cells = list(base_risk["cell"][:5])
    best = (set(), {cell: 0 for cell in cells["cell"]}, set(), float("inf"))
    for pump_cells in combinations(candidate_cells, 3):
        pump_set = set(pump_cells)
        for barrier_cells in combinations(candidate_cells, 3):
            barriers = {cell: 0 for cell in cells["cell"]}
            for cell in barrier_cells:
                barriers[cell] = 2
            for traffic_cells in combinations(candidate_cells, 4):
                traffic_set = set(traffic_cells)
                score = residual_score(cells, base_risk, pump_set, barriers, traffic_set)
                if score < best[3]:
                    best = (pump_set, barriers, traffic_set, score)
    return best


def plan_frame(name: str, cells: pd.DataFrame, pumps: set[str], barriers: dict[str, int], traffic: set[str]) -> pd.DataFrame:
    return pd.DataFrame(
        {
            "scenario": name,
            "cell": cells["cell"],
            "mobile_pump": [int(c in pumps) for c in cells["cell"]],
            "barriers": [barriers.get(c, 0) for c in cells["cell"]],
            "traffic_control": [int(c in traffic) for c in cells["cell"]],
        }
    )


def save_figures(base_series: pd.DataFrame, risk: pd.DataFrame, scenario: pd.DataFrame) -> None:
    plt.figure(figsize=(8, 4.8))
    for cell, group in base_series.groupby("cell"):
        plt.plot(group["time_min"], group["ponding_depth_m"], marker="o", label=CELL_LABELS.get(cell, cell))
    plt.xlabel("时间/min")
    plt.ylabel("积水深度/m")
    plt.title("各排水分区合成积水深度过程")
    plt.legend(fontsize=7, ncol=2)
    plt.tight_layout()
    plt.savefig(FIGURES / "ponding_depth_curves.png", dpi=180)
    plt.close()

    plt.figure(figsize=(8, 4.8))
    risk_sorted = risk.sort_values("risk_index", ascending=True)
    labels = risk_sorted["cell"].map(lambda value: CELL_LABELS.get(value, value))
    plt.barh(labels, risk_sorted["risk_index"], color="#4677a8")
    plt.xlabel("风险指数")
    plt.title("内涝风险排序")
    plt.tight_layout()
    plt.savefig(FIGURES / "risk_ranking.png", dpi=180)
    plt.close()

    plt.figure(figsize=(7, 4.5))
    scenario_labels = scenario["scenario"].map(lambda value: SCENARIO_LABELS.get(value, value))
    plt.bar(scenario_labels, scenario["total_risk_index"], color=["#999999", "#6b9e77", "#315f91"])
    plt.ylabel("合成残余风险指数")
    plt.title("不同应急情景比较")
    plt.tight_layout()
    plt.savefig(FIGURES / "scenario_comparison.png", dpi=180)
    plt.close()


def main() -> None:
    ensure_dirs()
    cells = pd.read_csv(DATA / "synthetic_cells.csv")
    rain = pd.read_csv(DATA / "synthetic_rainfall.csv")
    base_series, base_summary = simulate(cells, rain)
    base_risk = risk_table(cells, base_summary)

    greedy_pumps, greedy_barriers, greedy_traffic = greedy_plan(cells, base_risk)
    opt_pumps, opt_barriers, opt_traffic, opt_score = optimized_plan(cells, base_risk)

    greedy_score = residual_score(cells, base_risk, greedy_pumps, greedy_barriers, greedy_traffic)
    no_action_score = float(base_risk["risk_index"].sum())

    opt_series, opt_summary = simulate(cells, rain, opt_pumps)
    opt_risk = risk_table(cells, opt_summary)

    scenario = pd.DataFrame(
        [
            {"scenario": "no_action", "total_risk_index": round(no_action_score, 4), "risk_reduction_pct": 0.0},
            {
                "scenario": "greedy_baseline",
                "total_risk_index": round(greedy_score, 4),
                "risk_reduction_pct": round((no_action_score - greedy_score) / no_action_score * 100, 2),
            },
            {
                "scenario": "optimized_combined",
                "total_risk_index": round(opt_score, 4),
                "risk_reduction_pct": round((no_action_score - opt_score) / no_action_score * 100, 2),
            },
        ]
    )

    allocation = pd.concat(
        [
            plan_frame("greedy_baseline", cells, greedy_pumps, greedy_barriers, greedy_traffic),
            plan_frame("optimized_combined", cells, opt_pumps, opt_barriers, opt_traffic),
        ],
        ignore_index=True,
    )

    base_series.to_csv(TABLES / "baseline_ponding_timeseries.csv", index=False)
    base_summary.to_csv(TABLES / "baseline_ponding_summary.csv", index=False)
    base_risk.to_csv(TABLES / "baseline_risk_ranking.csv", index=False)
    allocation.to_csv(TABLES / "resource_allocation_plan.csv", index=False)
    scenario.to_csv(TABLES / "scenario_comparison.csv", index=False)
    opt_summary.to_csv(TABLES / "optimized_ponding_summary.csv", index=False)
    opt_risk.to_csv(TABLES / "optimized_risk_ranking.csv", index=False)
    save_figures(base_series, base_risk, scenario)

    manifest = pd.DataFrame(
        [
            {"artifact": "baseline_ponding_timeseries.csv", "type": "table", "supports": "Q2 dynamic ponding curves"},
            {"artifact": "baseline_ponding_summary.csv", "type": "table", "supports": "Q2 peak depth and duration"},
            {"artifact": "baseline_risk_ranking.csv", "type": "table", "supports": "Q1 risk ranking"},
            {"artifact": "resource_allocation_plan.csv", "type": "table", "supports": "Q3 emergency plan"},
            {"artifact": "scenario_comparison.csv", "type": "table", "supports": "Q4 scenario decision"},
            {"artifact": "ponding_depth_curves.png", "type": "figure", "supports": "Q2 temporal mechanism"},
            {"artifact": "risk_ranking.png", "type": "figure", "supports": "Q1 risk evidence"},
            {"artifact": "scenario_comparison.png", "type": "figure", "supports": "Q4 comparison"},
        ]
    )
    manifest.to_csv(AUDIT / "artifact_manifest.csv", index=False)
    print("Generated synthetic urban flood results")
    print(scenario.to_string(index=False))


if __name__ == "__main__":
    main()
