# CUMCM Prior Training Usability Review

- Date: 2026-05-24
- Scope: existing CUMCM 2023 and 2024 A/B/C training outputs.
- Purpose: decide whether previous training results can be used in the new document-driven framework without causing architecture conflicts.

## 1. Overall Judgment

The existing CUMCM 2023 and 2024 training results can be used at the current stage as `usable_with_caution`.

They are suitable for:

1. case-study reference;
2. knowledge-card lookup;
3. candidate pipeline examples;
4. Skill support-layer evidence where already logged;
5. designing CUMCM-specific workflow templates.

They are not suitable for:

1. stable Skill main-rule updates;
2. stable contest-wide model-selection rules;
3. numerical benchmarks;
4. verified code reproduction examples;
5. product scoring rubrics that assume artifact-level verification.

## 2. Evidence Basis

Existing completed case studies:

| Unit | Case study | Current decision |
|---|---|---|
| CUMCM_2024_A | `CUMCM_2024_A_case_study.md` | usable with caution |
| CUMCM_2024_B | `CUMCM_2024_B_case_study.md` | usable with caution |
| CUMCM_2024_C | `CUMCM_2024_C_case_study.md` | usable with caution |
| CUMCM_2023_A | `CUMCM_2023_A_case_study.md` | needs targeted retraining before problem-fit exemplar use |
| CUMCM_2023_B | `CUMCM_2023_B_case_study.md` | usable with caution |
| CUMCM_2023_C | `CUMCM_2023_C_case_study.md` | usable with caution |

Common strengths:

1. official problem statements and official excellent-paper entry points were recorded;
2. official guidance was separated from paper author choices when available;
3. case studies include input completeness, artifact verification, evidence confidence, interface analysis, transferable and non-transferable parts;
4. pipeline patterns are marked as `candidate` with `evidence_count = 1`.

Common limitations:

1. most excellent papers were OCR-based;
2. exact formulas, dense tables, and appendix code have OCR noise;
3. submitted result workbooks are generally unavailable;
4. appendix code is not reliable as runnable source;
5. numerical claims should not be treated as independently reproduced.

## 3. Unit-level Decisions

| Unit | Allowed use | Forbidden use | Supplement or retraining action |
|---|---|---|---|
| CUMCM_2024_A | route logic, path-iteration interface, candidate pipeline | verified `result*.xlsx` consistency or runnable appendix code | supplement artifact verification if used for mock judging or code workflow examples |
| CUMCM_2024_B | sampling-decision and expected-profit decision-chain reference | treating Bayesian or weighted sampling route as official rule | supplement official guidance contrast for Q1/Q4 before using as judging rubric |
| CUMCM_2024_C | crop-planning uncertainty and workbook-to-optimization interface reference | exact DEGA/CVaR formulas or workbook result consistency | supplement formula checks and result-template mapping if used for code/product scoring |
| CUMCM_2023_A | optical-efficiency mechanism route with caution | problem-fit exemplar, rated-output compliance claim, numerical benchmark | targeted retraining or re-audit Q2/Q3 against the 60 MW requirement before reuse |
| CUMCM_2023_B | geometry-to-route interface and official guidance contrast | black-box Q4 heuristic as recommended route | supplement Q4 official guidance route if used as stable pipeline evidence |
| CUMCM_2023_C | demand-price-replenishment decision-chain reference | LSTM/PSO/NSGA-II as stable contest method rule | supplement reproducibility if used for app scoring or route recommendation |

## 4. Pipeline Pattern Status

Existing pipeline patterns should remain candidate patterns:

| Pipeline | Evidence count | Maturity decision |
|---|---:|---|
| `linked_rigid_body_path_iteration_pipeline.md` | 1 | candidate |
| `sampling_estimation_expected_profit_decision_pipeline.md` | 1 | candidate |
| `multi_year_crop_planning_uncertainty_pipeline.md` | 1 | candidate |
| `optical_efficiency_structured_search_pipeline.md` | 1 | candidate |
| `bathymetry_swath_partition_line_design_pipeline.md` | 1 | candidate |
| `perishable_retail_demand_pricing_replenishment_pipeline.md` | 1 | candidate |

Do not promote any of these to stable pipeline status until repeated cases or stronger verification justify it.

## 5. Architecture Conflict Avoidance

No existing case study, knowledge card, or pipeline file needs to be deleted or moved.

The new template layer should treat previous outputs as reviewed evidence with confidence labels. It should not reinterpret them as authoritative framework rules.

Do not update `AGENTS.md` or `SKILL.md` from this review alone.

## 6. Recommended Next Actions

1. Add the document-driven workflow templates under `03_templates/competition_workflow/`.
2. Use `prior_training_usability_gate.md` before any old training result is reused.
3. Prioritize targeted re-audit of `CUMCM_2023_A` before using it as a problem-fit or scoring example.
4. Continue 2022 and 2021 CUMCM official-source training before promoting any CUMCM-wide route rule.
5. Keep 2025 units in source-inventory pending state until direct official problem statements are verified.
