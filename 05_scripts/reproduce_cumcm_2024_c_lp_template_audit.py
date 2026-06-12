"""Single-year LP and template-audit skeleton for CUMCM 2024 C.

This script is not a reproduction of C038's DEGA results. It validates a narrow
and reusable interface:

official workbook parsing -> deterministic LP skeleton -> surplus-sales
interface -> 2024 template-cell mapping -> feasibility and artifact audit.
"""

from __future__ import annotations

import math
import shutil
import sys
from dataclasses import dataclass
from pathlib import Path

import numpy as np
import openpyxl
import pandas as pd
import scipy
from scipy.optimize import linprog


TARGET_YEAR = "2024"
RANDOM_SEED = 20260525
EPS = 1e-7


@dataclass(frozen=True)
class Paths:
    repo_root: Path
    input_dir: Path
    template_dir: Path
    output_dir: Path

    @classmethod
    def from_repo_root(cls, repo_root: Path) -> "Paths":
        input_dir = repo_root / "00_raw_papers" / "CUMCM_2024_C"
        return cls(
            repo_root=repo_root,
            input_dir=input_dir,
            template_dir=input_dir / "附件3",
            output_dir=repo_root / "06_outputs" / "tables" / "cumcm_2024_c_lp_template_audit",
        )


def ensure_output_dir(path: Path) -> None:
    path.mkdir(parents=True, exist_ok=True)


def write_csv(df: pd.DataFrame, path: Path) -> None:
    df.to_csv(path, index=False, encoding="utf-8-sig")


def parse_price(value: object) -> float:
    text = "" if pd.isna(value) else str(value).strip()
    if not text:
        return math.nan
    if "-" in text:
        left, right = text.split("-", 1)
        return (float(left) + float(right)) / 2.0
    return float(text)


def clean_text(value: object) -> str:
    return "" if pd.isna(value) else str(value).strip()


def normalize_season(value: object) -> str:
    text = clean_text(value).replace("\n", "")
    if text in {"第一季", "第1季"}:
        return "第一季"
    if text in {"第二季", "第2季"}:
        return "第二季"
    if text == "单季":
        return "单季"
    return text


def template_season_from_label(value: object, previous: str | None) -> str | None:
    text = clean_text(value).replace("\n", "")
    if text == "第一季":
        return "第一季"
    if text == "第二季":
        return "第二季"
    return previous


def load_workbooks(paths: Paths) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    land = pd.read_excel(paths.input_dir / "附件1.xlsx", sheet_name="乡村的现有耕地")
    crops = pd.read_excel(paths.input_dir / "附件1.xlsx", sheet_name="乡村种植的农作物")
    planting_2023 = pd.read_excel(paths.input_dir / "附件2.xlsx", sheet_name="2023年的农作物种植情况")
    stats = pd.read_excel(paths.input_dir / "附件2.xlsx", sheet_name="2023年统计的相关数据")

    land = land.rename(
        columns={
            "地块名称": "plot",
            "地块类型": "land_type",
            "地块面积/亩": "area_mu",
        }
    )
    land = land[["plot", "land_type", "area_mu"]].copy()
    land["plot"] = land["plot"].map(clean_text)
    land["land_type"] = land["land_type"].map(clean_text)
    land["area_mu"] = pd.to_numeric(land["area_mu"], errors="coerce")

    crops = crops.rename(
        columns={
            "作物编号": "crop_id",
            "作物名称": "crop_name",
            "作物类型": "crop_type",
            "种植耕地": "allowed_land_text",
        }
    )
    crops = crops[["crop_id", "crop_name", "crop_type", "allowed_land_text"]].copy()
    crops["crop_id"] = pd.to_numeric(crops["crop_id"], errors="coerce").astype("Int64")
    crops["crop_name"] = crops["crop_name"].map(clean_text)
    crops["crop_type"] = crops["crop_type"].map(clean_text)
    crops["allowed_land_text"] = crops["allowed_land_text"].map(clean_text)

    planting_2023 = planting_2023.rename(
        columns={
            "种植地块": "plot",
            "作物编号": "crop_id",
            "作物名称": "crop_name",
            "作物类型": "crop_type",
            "种植面积/亩": "planted_area_mu",
            "种植季次": "season",
        }
    )
    planting_2023 = planting_2023[["plot", "crop_id", "crop_name", "crop_type", "planted_area_mu", "season"]].copy()
    planting_2023["plot"] = planting_2023["plot"].map(clean_text)
    planting_2023["crop_id"] = pd.to_numeric(planting_2023["crop_id"], errors="coerce").astype("Int64")
    planting_2023["planted_area_mu"] = pd.to_numeric(planting_2023["planted_area_mu"], errors="coerce").fillna(0.0)
    planting_2023["season"] = planting_2023["season"].map(normalize_season)

    stats = stats.rename(
        columns={
            "作物编号": "crop_id",
            "作物名称": "crop_name",
            "地块类型": "land_type",
            "种植季次": "season",
            "亩产量/斤": "yield_jin_per_mu",
            "种植成本/(元/亩)": "cost_yuan_per_mu",
            "销售单价/(元/斤)": "price_yuan_per_jin",
        }
    )
    stats = stats[
        [
            "crop_id",
            "crop_name",
            "land_type",
            "season",
            "yield_jin_per_mu",
            "cost_yuan_per_mu",
            "price_yuan_per_jin",
        ]
    ].copy()
    stats["crop_id"] = pd.to_numeric(stats["crop_id"], errors="coerce").astype("Int64")
    stats["land_type"] = stats["land_type"].map(clean_text)
    stats["season"] = stats["season"].map(normalize_season)
    stats["yield_jin_per_mu"] = pd.to_numeric(stats["yield_jin_per_mu"], errors="coerce")
    stats["cost_yuan_per_mu"] = pd.to_numeric(stats["cost_yuan_per_mu"], errors="coerce")
    stats["unit_price_yuan_per_jin"] = stats["price_yuan_per_jin"].map(parse_price)
    stats = stats.drop(columns=["price_yuan_per_jin"])
    return land, crops, planting_2023, stats


def read_template_slots(template_path: Path) -> tuple[pd.DataFrame, dict[str, int]]:
    wb = openpyxl.load_workbook(template_path, read_only=True, data_only=True)
    ws = wb[TARGET_YEAR]
    crop_columns: dict[str, int] = {}
    for col in range(3, ws.max_column + 1):
        crop_name = clean_text(ws.cell(1, col).value)
        if crop_name:
            crop_columns[crop_name] = col

    rows = []
    current_season: str | None = None
    for row in range(2, ws.max_row + 1):
        current_season = template_season_from_label(ws.cell(row, 1).value, current_season)
        plot = clean_text(ws.cell(row, 2).value)
        if not plot or plot.startswith("(") or plot == "地块名":
            continue
        if plot == "注：":
            continue
        if current_season not in {"第一季", "第二季"}:
            continue
        rows.append(
            {
                "year": int(TARGET_YEAR),
                "template_row": row,
                "template_season": current_season,
                "plot": plot,
                "slot_id": f"{TARGET_YEAR}:{current_season}:{plot}",
            }
        )
    return pd.DataFrame(rows), crop_columns


def season_allowed(template_season: str, stat_season: str, land_type: str) -> bool:
    if template_season == "第二季":
        return stat_season == "第二季"
    if land_type in {"平旱地", "梯田", "山坡地"}:
        return stat_season == "单季"
    if land_type == "水浇地":
        return stat_season == "第一季"
    return stat_season == "第一季"


def build_expected_sales(
    land: pd.DataFrame,
    planting_2023: pd.DataFrame,
    stats: pd.DataFrame,
) -> pd.DataFrame:
    enriched = planting_2023.merge(land, on="plot", how="left")
    enriched = enriched.merge(
        stats,
        on=["crop_id", "land_type", "season"],
        how="left",
        suffixes=("", "_stat"),
    )
    missing = enriched[enriched["yield_jin_per_mu"].isna()].copy()
    if len(missing):
        fallback = stats.drop_duplicates(["crop_id", "land_type"]).set_index(["crop_id", "land_type"])
        for idx, row in missing.iterrows():
            key = (row["crop_id"], row["land_type"])
            if key in fallback.index:
                enriched.loc[idx, "yield_jin_per_mu"] = fallback.loc[key, "yield_jin_per_mu"]
    enriched["expected_sales_jin"] = enriched["planted_area_mu"] * enriched["yield_jin_per_mu"]
    planted_sales = (
        enriched.groupby(["crop_id", "crop_name"], dropna=False)["expected_sales_jin"]
        .sum()
        .reset_index()
        .sort_values("crop_id")
    )
    all_stat_crops = stats[["crop_id", "crop_name"]].drop_duplicates().sort_values("crop_id")
    result = all_stat_crops.merge(planted_sales, on=["crop_id", "crop_name"], how="left")
    result["expected_sales_jin"] = result["expected_sales_jin"].fillna(0.0)
    result["source"] = "2023 planting area multiplied by matching official yield rows"

    missing_mask = result["expected_sales_jin"] <= 0.0
    if missing_mask.any():
        fallback = (
            stats.groupby(["crop_id", "crop_name"], dropna=False)["yield_jin_per_mu"]
            .min()
            .reset_index()
            .rename(columns={"yield_jin_per_mu": "fallback_yield_jin_per_mu"})
        )
        result = result.merge(fallback, on=["crop_id", "crop_name"], how="left")
        result.loc[missing_mask, "expected_sales_jin"] = (
            result.loc[missing_mask, "fallback_yield_jin_per_mu"].fillna(0.0) * 0.6
        )
        result.loc[missing_mask, "source"] = (
            "fallback_min_unit_sales_from_stats_yield_times_0.6_mu; no 2023 planting row found"
        )
        result = result.drop(columns=["fallback_yield_jin_per_mu"])
    return result


def build_candidate_options(
    land: pd.DataFrame,
    crops: pd.DataFrame,
    stats: pd.DataFrame,
    template_slots: pd.DataFrame,
    crop_columns: dict[str, int],
    planting_2023: pd.DataFrame,
    expected_sales: pd.DataFrame,
) -> pd.DataFrame:
    slots = template_slots.merge(land, on="plot", how="left")
    previous = planting_2023.copy()
    previous["template_season"] = previous["season"].replace({"单季": "第一季"})
    previous_keys = set(
        zip(
            previous["plot"].map(clean_text),
            previous["template_season"].map(clean_text),
            previous["crop_id"].astype(int),
        )
    )
    expected_crop_ids = set(expected_sales.loc[expected_sales["expected_sales_jin"] > 0, "crop_id"].astype(int))

    rows = []
    for slot in slots.itertuples(index=False):
        matching = stats.loc[stats["land_type"] == slot.land_type].copy()
        for stat in matching.itertuples(index=False):
            crop_id = int(stat.crop_id)
            crop_name = clean_text(stat.crop_name)
            if crop_id not in expected_crop_ids:
                continue
            if crop_name not in crop_columns:
                continue
            if not season_allowed(slot.template_season, stat.season, slot.land_type):
                continue
            if (slot.plot, slot.template_season, crop_id) in previous_keys:
                continue
            if not all(
                math.isfinite(float(value))
                for value in [stat.yield_jin_per_mu, stat.cost_yuan_per_mu, stat.unit_price_yuan_per_jin]
            ):
                continue
            rows.append(
                {
                    "slot_id": slot.slot_id,
                    "year": slot.year,
                    "template_row": slot.template_row,
                    "template_season": slot.template_season,
                    "plot": slot.plot,
                    "land_type": slot.land_type,
                    "slot_area_mu": float(slot.area_mu),
                    "crop_id": crop_id,
                    "crop_name": crop_name,
                    "crop_type": clean_text(crops.loc[crops["crop_id"] == crop_id, "crop_type"].iloc[0]),
                    "template_col": crop_columns[crop_name],
                    "yield_jin_per_mu": float(stat.yield_jin_per_mu),
                    "cost_yuan_per_mu": float(stat.cost_yuan_per_mu),
                    "unit_price_yuan_per_jin": float(stat.unit_price_yuan_per_jin),
                    "source_season": stat.season,
                }
            )
    return pd.DataFrame(rows)


def solve_lp(options: pd.DataFrame, expected_sales: pd.DataFrame, case_name: str) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    if case_name not in {"waste", "discount"}:
        raise ValueError(f"Unknown case: {case_name}")

    options = options.reset_index(drop=True).copy()
    crop_ids = sorted(options["crop_id"].unique())
    crop_to_normal_idx = {crop_id: len(options) + idx for idx, crop_id in enumerate(crop_ids)}
    n_vars = len(options) + len(crop_ids)

    expected = expected_sales.set_index("crop_id")["expected_sales_jin"].to_dict()
    c = np.zeros(n_vars, dtype=float)
    for idx, row in options.iterrows():
        production_value_discount = 0.5 * row["unit_price_yuan_per_jin"] * row["yield_jin_per_mu"]
        if case_name == "discount":
            revenue_per_mu = production_value_discount
        else:
            revenue_per_mu = 0.0
        profit_coef = revenue_per_mu - row["cost_yuan_per_mu"]
        c[idx] = -profit_coef
    for crop_id, normal_idx in crop_to_normal_idx.items():
        price = float(options.loc[options["crop_id"] == crop_id, "unit_price_yuan_per_jin"].mean())
        c[normal_idx] = -price if case_name == "waste" else -0.5 * price

    a_ub = []
    b_ub = []

    for slot_id, group in options.groupby("slot_id"):
        row = np.zeros(n_vars)
        row[group.index.to_numpy()] = 1.0
        a_ub.append(row)
        b_ub.append(float(group["slot_area_mu"].iloc[0]))

    for crop_id in crop_ids:
        group = options.loc[options["crop_id"] == crop_id]
        normal_idx = crop_to_normal_idx[crop_id]
        row = np.zeros(n_vars)
        row[normal_idx] = 1.0
        for idx, option in group.iterrows():
            row[idx] -= option["yield_jin_per_mu"]
        a_ub.append(row)
        b_ub.append(0.0)

        row = np.zeros(n_vars)
        row[normal_idx] = 1.0
        a_ub.append(row)
        b_ub.append(float(expected.get(crop_id, 0.0)))

    bounds = [(0.0, None)] * n_vars
    result = linprog(
        c,
        A_ub=np.vstack(a_ub),
        b_ub=np.array(b_ub),
        bounds=bounds,
        method="highs",
    )
    if not result.success:
        raise RuntimeError(f"LP failed for case {case_name}: {result.message}")

    solution = options.copy()
    solution["case"] = case_name
    solution["area_mu"] = result.x[: len(options)]
    solution = solution.loc[solution["area_mu"] > EPS].copy()
    solution["production_jin"] = solution["area_mu"] * solution["yield_jin_per_mu"]
    solution["cost_yuan"] = solution["area_mu"] * solution["cost_yuan_per_mu"]

    crop_rows = []
    for crop_id in crop_ids:
        normal_sales = float(result.x[crop_to_normal_idx[crop_id]])
        production = float(solution.loc[solution["crop_id"] == crop_id, "production_jin"].sum())
        crop_name = clean_text(options.loc[options["crop_id"] == crop_id, "crop_name"].iloc[0])
        price = float(options.loc[options["crop_id"] == crop_id, "unit_price_yuan_per_jin"].mean())
        cap = float(expected.get(crop_id, 0.0))
        surplus = max(0.0, production - normal_sales)
        if case_name == "waste":
            revenue = normal_sales * price
        else:
            revenue = normal_sales * price + surplus * price * 0.5
        crop_rows.append(
            {
                "case": case_name,
                "crop_id": crop_id,
                "crop_name": crop_name,
                "production_jin": production,
                "expected_sales_jin": cap,
                "normal_sales_jin": normal_sales,
                "surplus_jin": surplus,
                "unit_price_yuan_per_jin": price,
                "revenue_yuan": revenue,
            }
        )
    crop_flow = pd.DataFrame(crop_rows)
    total_cost = float(solution["cost_yuan"].sum())
    total_revenue = float(crop_flow["revenue_yuan"].sum())
    summary = pd.DataFrame(
        [
            {
                "case": case_name,
                "solver": "scipy.optimize.linprog(method='highs')",
                "status": result.message,
                "objective_profit_yuan": total_revenue - total_cost,
                "total_revenue_yuan": total_revenue,
                "total_cost_yuan": total_cost,
                "nonzero_assignments": len(solution),
                "candidate_variables": len(options),
                "normal_sales_variables": len(crop_ids),
            }
        ]
    )
    return solution, crop_flow, summary


def capacity_audit(solution: pd.DataFrame, template_slots: pd.DataFrame, land: pd.DataFrame, case_name: str) -> pd.DataFrame:
    capacity = template_slots.merge(land, on="plot", how="left")
    used = solution.groupby(["slot_id"], dropna=False)["area_mu"].sum().reset_index(name="used_area_mu")
    audit = capacity.merge(used, on="slot_id", how="left")
    audit["used_area_mu"] = audit["used_area_mu"].fillna(0.0)
    audit["residual_area_mu"] = audit["area_mu"] - audit["used_area_mu"]
    audit["capacity_ok"] = audit["used_area_mu"] <= audit["area_mu"] + 1e-6
    audit["case"] = case_name
    return audit[
        [
            "case",
            "year",
            "template_season",
            "plot",
            "land_type",
            "area_mu",
            "used_area_mu",
            "residual_area_mu",
            "capacity_ok",
        ]
    ]


def sales_audit(crop_flow: pd.DataFrame) -> pd.DataFrame:
    audit = crop_flow.copy()
    audit["normal_leq_production"] = audit["normal_sales_jin"] <= audit["production_jin"] + 1e-5
    audit["normal_leq_expected_sales"] = audit["normal_sales_jin"] <= audit["expected_sales_jin"] + 1e-5
    audit["surplus_reconciles"] = np.isclose(
        audit["surplus_jin"].to_numpy(),
        np.maximum(0.0, audit["production_jin"].to_numpy() - audit["normal_sales_jin"].to_numpy()),
        atol=1e-5,
    )
    return audit


def write_template_copy(
    template_path: Path,
    output_path: Path,
    solution: pd.DataFrame,
    case_name: str,
) -> None:
    shutil.copyfile(template_path, output_path)
    wb = openpyxl.load_workbook(output_path)
    ws = wb[TARGET_YEAR]
    for row in range(2, ws.max_row + 1):
        for col in range(3, ws.max_column + 1):
            ws.cell(row, col).value = None
    for item in solution.itertuples(index=False):
        ws.cell(int(item.template_row), int(item.template_col)).value = round(float(item.area_mu), 6)
    ws["A84"] = f"SKELETON ONLY: {case_name}, {TARGET_YEAR} sheet filled by reproducibility audit script; not a submission result."
    wb.save(output_path)


def build_template_mapping(solution: pd.DataFrame) -> pd.DataFrame:
    return solution[
        [
            "case",
            "year",
            "template_season",
            "plot",
            "crop_id",
            "crop_name",
            "template_row",
            "template_col",
            "area_mu",
        ]
    ].copy()


def workbook_schema(paths: Paths, template_slots: pd.DataFrame, crop_columns: dict[str, int]) -> pd.DataFrame:
    rows = []
    for path in [
        paths.input_dir / "附件1.xlsx",
        paths.input_dir / "附件2.xlsx",
        paths.template_dir / "result1_1.xlsx",
        paths.template_dir / "result1_2.xlsx",
        paths.template_dir / "result2.xlsx",
    ]:
        wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
        for ws in wb.worksheets:
            rows.append(
                {
                    "workbook": path.name,
                    "sheet": ws.title,
                    "max_row": ws.max_row,
                    "max_column": ws.max_column,
                    "role": "result_template" if path.parent.name == "附件3" else "official_input",
                }
            )
    rows.append(
        {
            "workbook": "result_templates",
            "sheet": TARGET_YEAR,
            "max_row": int(template_slots["template_row"].max()),
            "max_column": max(crop_columns.values()),
            "role": f"parsed_template_slots={len(template_slots)}, crop_columns={len(crop_columns)}",
        }
    )
    return pd.DataFrame(rows)


def artifact_manifest(paths: Paths, artifacts: list[tuple[Path, str, str]]) -> pd.DataFrame:
    return pd.DataFrame(
        [
            {
                "artifact": str(path.relative_to(paths.repo_root)).replace("\\", "/"),
                "kind": kind,
                "description": description,
                "traceability_boundary": "single-year deterministic LP/template-audit skeleton; not C038 exact reproduction",
            }
            for path, kind, description in artifacts
        ]
    )


def write_report(
    paths: Paths,
    report_path: Path,
    summary: pd.DataFrame,
    capacity: pd.DataFrame,
    sales: pd.DataFrame,
    expected_sales: pd.DataFrame,
    options: pd.DataFrame,
    template_slots: pd.DataFrame,
    artifacts: list[tuple[Path, str, str]],
) -> None:
    summary_lines = "\n".join(
        f"- `{row.case}` profit: {row.objective_profit_yuan:.2f} yuan; nonzero assignments: {int(row.nonzero_assignments)}"
        for row in summary.itertuples(index=False)
    )
    cap_failures = int((~capacity["capacity_ok"]).sum())
    normal_prod_failures = int((~sales["normal_leq_production"]).sum())
    normal_cap_failures = int((~sales["normal_leq_expected_sales"]).sum())
    fallback_sales_count = int(expected_sales["source"].str.contains("fallback", na=False).sum())
    manifest_lines = "\n".join(
        f"- `{str(path.relative_to(paths.repo_root)).replace('\\', '/')}`: {description}"
        for path, _kind, description in artifacts
    )
    report = f"""# CUMCM 2024 C LP Template-Audit Skeleton Report

## Scope Boundary

This run is a single-year deterministic LP and template-mapping skeleton for
CUMCM 2024 C. It is not a reproduction of C038's DEGA solver, seven-year
2024-2030 plans, Q2 uncertainty model, Q3 correlation model, or reported
profit values.

The validated interface is:

```text
official workbook tables -> candidate land/crop/season options -> LP solver
-> production/normal-sales/surplus variables -> 2024 result-template cells
-> feasibility and artifact audit
```

## Inputs Parsed

- Official land/crop workbook: `00_raw_papers/CUMCM_2024_C/附件1.xlsx`
- Official 2023 planting/statistics workbook: `00_raw_papers/CUMCM_2024_C/附件2.xlsx`
- Official result templates: `result1_1.xlsx`, `result1_2.xlsx`, `result2.xlsx`
- Parsed template slots for {TARGET_YEAR}: {len(template_slots)}
- Candidate LP area variables: {len(options)}

## LP Result Summary

{summary_lines}

The waste case treats surplus as unsold. The discount case treats surplus as
sold at 50 percent of the 2023 average unit price. Expected sales are estimated
from the official 2023 planting area and matching yield rows where possible.
For {fallback_sales_count} crop rows with no 2023 planting record, this skeleton
uses a conservative fallback equal to the minimum official yield times 0.6 mu.

## Audit Summary

- Capacity audit failures: {cap_failures}
- Normal-sales <= production failures: {normal_prod_failures}
- Normal-sales <= expected-sales failures: {normal_cap_failures}
- Sales surplus reconciliation failures: {int((~sales["surplus_reconciles"]).sum())}

## Important Simplifications

1. Only the {TARGET_YEAR} sheet is filled in skeleton template copies.
2. Multi-year no-replanting and three-year bean-rotation constraints are not solved here.
3. Only a one-step 2023-to-2024 same plot/season no-replanting exclusion is included.
4. Water-irrigated single-season rice versus two-season vegetable choice is simplified by using the template-compatible valid option set from official statistics.
5. Soft management constraints, minimum planting area, and crop dispersion are not optimized.
6. Q2 uncertainty, CVaR, and Q3 correlation/substitution logic are not implemented.
7. The skeleton workbooks are audit copies; template header/footer metadata may not be fully preserved by `openpyxl`.

## Artifact Manifest

{manifest_lines}

## Maturity Recommendation

This run strengthens `multi_year_crop_planning_uncertainty_pipeline` as a
`validated_reference` by adding a runnable workbook-to-LP-to-template audit
skeleton. It still must not be promoted to `reusable_template`,
`stable_pipeline`, or `SKILL.md` rule because the multi-year constraints,
uncertainty extension, correlation extension, and full official template
exports remain incomplete.

## Environment

- Python: {sys.version.split()[0]}
- NumPy: {np.__version__}
- pandas: {pd.__version__}
- SciPy: {scipy.__version__}
- openpyxl: {openpyxl.__version__}
- Random seed recorded: {RANDOM_SEED}

## Reproduction Command

```powershell
python 05_scripts/reproduce_cumcm_2024_c_lp_template_audit.py
```
"""
    report_path.write_text(report, encoding="utf-8")


def main() -> None:
    np.random.seed(RANDOM_SEED)
    repo_root = Path(__file__).resolve().parents[1]
    paths = Paths.from_repo_root(repo_root)
    ensure_output_dir(paths.output_dir)

    land, crops, planting_2023, stats = load_workbooks(paths)
    template_slots, crop_columns = read_template_slots(paths.template_dir / "result1_1.xlsx")
    expected_sales = build_expected_sales(land, planting_2023, stats)
    options = build_candidate_options(land, crops, stats, template_slots, crop_columns, planting_2023, expected_sales)
    if options.empty:
        raise RuntimeError("No candidate LP options were built from official workbook tables.")

    schema_path = paths.output_dir / "workbook_schema.csv"
    land_path = paths.output_dir / "normalized_land.csv"
    crop_path = paths.output_dir / "normalized_crops.csv"
    stats_path = paths.output_dir / "normalized_stats.csv"
    expected_path = paths.output_dir / "expected_sales_2023.csv"
    options_path = paths.output_dir / "valid_option_summary.csv"
    solution_path = paths.output_dir / "q1_lp_solution_2024_long.csv"
    crop_flow_path = paths.output_dir / "q1_crop_sales_flow.csv"
    profit_path = paths.output_dir / "q1_profit_summary.csv"
    capacity_path = paths.output_dir / "q1_capacity_audit.csv"
    sales_audit_path = paths.output_dir / "q1_sales_audit.csv"
    mapping_path = paths.output_dir / "q1_template_mapping_2024.csv"
    waste_workbook_path = paths.output_dir / "result1_1_2024_skeleton.xlsx"
    discount_workbook_path = paths.output_dir / "result1_2_2024_skeleton.xlsx"
    manifest_path = paths.output_dir / "artifact_manifest.csv"
    report_path = paths.output_dir / "reproduction_report.md"

    write_csv(workbook_schema(paths, template_slots, crop_columns), schema_path)
    write_csv(land, land_path)
    write_csv(crops, crop_path)
    write_csv(stats, stats_path)
    write_csv(expected_sales, expected_path)
    write_csv(
        options.groupby(["template_season", "land_type"], dropna=False)
        .agg(candidate_options=("crop_id", "count"), unique_crops=("crop_id", "nunique"), slots=("slot_id", "nunique"))
        .reset_index(),
        options_path,
    )

    solutions = []
    flows = []
    summaries = []
    capacities = []
    sales_audits = []
    mappings = []
    workbook_outputs = {}
    for case_name, template_name, output_path in [
        ("waste", "result1_1.xlsx", waste_workbook_path),
        ("discount", "result1_2.xlsx", discount_workbook_path),
    ]:
        solution, crop_flow, summary = solve_lp(options, expected_sales, case_name)
        cap = capacity_audit(solution, template_slots, land, case_name)
        sale = sales_audit(crop_flow)
        write_template_copy(paths.template_dir / template_name, output_path, solution, case_name)

        solutions.append(solution)
        flows.append(crop_flow)
        summaries.append(summary)
        capacities.append(cap)
        sales_audits.append(sale)
        mappings.append(build_template_mapping(solution))
        workbook_outputs[case_name] = output_path

    solution_df = pd.concat(solutions, ignore_index=True)
    flow_df = pd.concat(flows, ignore_index=True)
    summary_df = pd.concat(summaries, ignore_index=True)
    capacity_df = pd.concat(capacities, ignore_index=True)
    sales_df = pd.concat(sales_audits, ignore_index=True)
    mapping_df = pd.concat(mappings, ignore_index=True)

    write_csv(solution_df, solution_path)
    write_csv(flow_df, crop_flow_path)
    write_csv(summary_df, profit_path)
    write_csv(capacity_df, capacity_path)
    write_csv(sales_df, sales_audit_path)
    write_csv(mapping_df, mapping_path)

    artifacts = [
        (schema_path, "table", "official workbook and result-template schema audit"),
        (land_path, "table", "normalized official land table"),
        (crop_path, "table", "normalized official crop table"),
        (stats_path, "table", "normalized official yield/cost/price table"),
        (expected_path, "table", "expected sales estimated from 2023 planting and yields"),
        (options_path, "table", "candidate option counts by land type and season"),
        (solution_path, "table", "nonzero 2024 LP planting-area decisions for waste and discount cases"),
        (crop_flow_path, "table", "crop-level production, normal sales, surplus, and revenue flow"),
        (profit_path, "table", "solver and profit summary"),
        (capacity_path, "table", "template slot area capacity audit"),
        (sales_audit_path, "table", "sales cap and surplus reconciliation audit"),
        (mapping_path, "table", "mapping from LP decisions to 2024 template cells"),
        (workbook_outputs["waste"], "workbook", "skeleton copy of result1_1.xlsx with 2024 sheet filled only"),
        (workbook_outputs["discount"], "workbook", "skeleton copy of result1_2.xlsx with 2024 sheet filled only"),
        (manifest_path, "manifest", "artifact inventory and traceability boundary"),
        (report_path, "report", "single-year LP/template audit report"),
    ]
    write_csv(artifact_manifest(paths, artifacts), manifest_path)
    write_report(paths, report_path, summary_df, capacity_df, sales_df, expected_sales, options, template_slots, artifacts)

    print(f"Wrote {len(artifacts)} artifacts.")
    for row in summary_df.itertuples(index=False):
        print(f"{row.case}: profit={row.objective_profit_yuan:.2f}, nonzero={int(row.nonzero_assignments)}")
    print(f"Report: {report_path}")


if __name__ == "__main__":
    main()
