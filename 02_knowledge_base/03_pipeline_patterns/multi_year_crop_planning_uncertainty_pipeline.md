# Multi-Year Crop Planning Uncertainty Pipeline

## Metadata

| Field | Value |
|---|---|
| pattern_id | `multi_year_crop_planning_uncertainty_pipeline` |
| maturity | candidate |
| evidence_count | 1 |
| source_cases | `CUMCM_2024_C_case_study` |
| source_type | official problem + official excellent paper + official guidance |
| created | 2026-05-17 |

## Problem Features

Use this pattern when:

- the problem asks for a multi-year planting, production, allocation, or scheduling plan,
- official workbooks define resources, products, parameters, and output templates,
- hard feasibility constraints are more important than model novelty,
- later subproblems extend a deterministic plan with uncertainty, risk, correlation, or scenario analysis,
- results must be written into official xlsx, csv, txt, or similar templates.

## Stage Mapping

| Stage | Model role | Output |
|---|---|---|
| workbook parsing | turn official tables into model parameters | normalized land, crop, season, year, yield, cost, price, and sales tables |
| decision-variable design | define resource-product-time variables | area or allocation variable table |
| deterministic optimization | maximize profit or minimize cost under known parameters | baseline plan and objective value |
| surplus or capacity interface | reconcile production, normal sales, and surplus treatment | valid revenue variables |
| hard/soft constraint system | encode feasibility and management preferences | feasible solution space |
| uncertainty extension | add random sales, yield, cost, price, or demand | risk-aware plan |
| correlation extension | add relationships among parameters or products | correlated scenario or constraint layer |
| template audit | map model outputs to official result files | completed templates and audit report |
| presentation layer | explain plan, tradeoffs, and feasibility | strategy tables, heatmaps, and audit tables |

## Interface Table

| Producer | Consumer | Interface |
|---|---|---|
| official workbook | optimization model | parameter tables and domain sets |
| decision variables | objective and constraints | resource-product-time allocation |
| production calculation | revenue model | production amount, normal sales amount, surplus amount |
| deterministic model | uncertainty model | base variables and constraints reused |
| uncertainty generator | risk model | scenario samples or distributions |
| correlation analysis | Q3-style extension | parameter relation matrix or constrained scenario logic |
| optimization result | official templates | output workbook entries |
| audit script | paper conclusion | feasibility evidence and missing-artifact warnings |

## Verification Gates

- Official workbook fields are mapped before formulas are written.
- All hard feasibility constraints have explicit checks.
- Soft management preferences are identified separately from hard constraints.
- Surplus or capacity variables reconcile with the revenue objective.
- Later uncertainty or correlation questions reuse the base model instead of starting a disconnected model.
- Heuristic solutions pass the same feasibility checks as solver solutions.
- Official templates can be filled directly from model output.
- Reported profit values include unit, horizon, and surplus-treatment definition.

## Unsuitable Problems

- Pure descriptive agricultural reports with no decision variables.
- Problems where official outputs are only qualitative recommendations.
- Data-rich forecasting problems where the main task is prediction rather than constrained planning.
- Cases where no reliable resource, product, or time tables are available.

## Blind-Imitation Risks

- Starting from a metaheuristic name before defining variables and constraints.
- Copying a planting heatmap without verifying feasibility.
- Treating correlation plots as a model contribution when they do not change the optimization logic.
- Ignoring official output templates and reporting only paper tables.
- Mixing hard constraints and convenience preferences in a way that hides infeasibility.
