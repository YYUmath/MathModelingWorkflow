# Pipeline Candidate Maturity Review

Review date: 2026-05-25

Purpose: apply the Candidate Maturity Gate to current pipeline patterns and decide how to resolve `candidate` status without causing Skill architecture conflicts.

## 1. Policy

Current policy:

1. Do not promote a single-case pipeline directly into `SKILL.md`.
2. Treat mock judging as validation evidence, not as reproduction evidence.
3. Treat OCR-only appendix code as non-runnable until reconstructed and executed.
4. Promote by evidence and artifact quality, not by paper award level.
5. Prefer templates, checklists, and scripts before Skill main-rule updates.

Maturity path:

```text
candidate
-> validated_reference
-> reusable_template
-> stable_pipeline
-> skill_rule_candidate
```

## 2. Current Candidate Review

| Pipeline | Source case | Evidence count | Reproduction status | Mock-judging status | Proposed action |
|---|---|---:|---|---|---|
| `wave_energy_dynamic_response_power_optimization_pipeline` | CUMCM 2022 A | 1 | synthetic heave-only ODE-to-power demo completed; A001 exact result workbooks unavailable | first-pass reviewed | `validate_reference`; do not promote to template or stable pipeline yet |
| `bearing_only_formation_localization_adjustment_pipeline` | CUMCM 2022 B | 1 | synthetic bearing-only demo completed; B030 exact results not reproduced | first-pass reviewed | `validate_reference`; do not promote to template or stable pipeline yet |
| `compositional_data_weathering_classification_pipeline` | CUMCM 2022 C | 1 | minimal baseline run completed from official attachment | first-pass reviewed | `validate_reference`; do not promote to template or stable pipeline yet |
| `linked_rigid_body_path_iteration_pipeline` | CUMCM 2024 A | 1 | prior review usable with caution | not in first-pass mock judging | keep `candidate`; review in later geometry/mechanism batch |
| `sampling_estimation_expected_profit_decision_pipeline` | CUMCM 2024 B | 1 | not fully reproduced; no separate result files | second-pass reviewed | `validate_reference`; do not promote to template or stable pipeline yet |
| `multi_year_crop_planning_uncertainty_pipeline` | CUMCM 2024 C | 1 | single-year LP/template-audit skeleton completed; C038 exact and full multi-year results not reproduced | second-pass reviewed | keep `validated_reference`; do not promote to template or stable pipeline yet |
| `optical_efficiency_structured_search_pipeline` | CUMCM 2023 A | 1 | targeted re-audit needed | not ready | keep `candidate`; do not use as scoring exemplar |
| `bathymetry_swath_partition_line_design_pipeline` | CUMCM 2023 B | 1 | not fully reproduced; official attachment/templates available | second-pass reviewed | `validate_reference`; do not promote to template or stable pipeline yet |
| `perishable_retail_demand_pricing_replenishment_pipeline` | CUMCM 2023 C | 1 | prior review usable with caution | not in second-pass proposal | keep `candidate`; compare with later decision/retail cases |

## 3. Near-Term Resolution Plan

### 3.1 First upgrade target: CUMCM 2022 C

Reason:

1. official attachment is available and schema-audited;
2. row-sum validity rule is verifiable;
3. Q2 classifier to Q3 unknown identification has a clean model interface;
4. a minimal baseline can run without reconstructing OCR appendix code.

Required output before maturity change:

1. data audit table;
2. compositional preprocessing report;
3. simple baseline classifier with reproducible command;
4. unknown-sample prediction table;
5. association comparison table;
6. artifact manifest.

Current maturity after successful run:

```text
candidate -> validated_reference
```

Do not promote to `reusable_template` until the preprocessing and validation choices are turned into a reusable checklist or script template.

Completed run:

- Command: `python 05_scripts/reproduce_cumcm_2022_c_minimal.py`
- Report: `06_outputs/tables/cumcm_2022_c_minimal_reproduction/reproduction_report.md`
- Artifacts: 11 tables/reports under `06_outputs/tables/cumcm_2022_c_minimal_reproduction/`
- Boundary: this is a baseline workflow from the official attachment, not a reproduction of C155's exact thresholds, labels, grey relational matrix, or sensitivity intervals.

### 3.2 Second validation batch

The second mock-judging pass used:

1. CUMCM 2023 B;
2. CUMCM 2024 B;
3. CUMCM 2024 C.

Goal: test whether the issue taxonomy from `mock_judging_2022_abc_first_pass.md` remains stable across geometry coverage, sampling-decision, and optimization-under-uncertainty problems.

Completed second-pass result:

- Report: `06_outputs/mock_judging_2023b_2024bc_second_pass.md`
- Result: `bathymetry_swath_partition_line_design_pipeline`, `sampling_estimation_expected_profit_decision_pipeline`, and `multi_year_crop_planning_uncertainty_pipeline` can move from `candidate` to `validated_reference`.
- Boundary: none of the three is ready for `reusable_template`, `stable_pipeline`, or `SKILL.md` rule. 2024 C now has a single-year LP/template-audit skeleton, but 2023 B and 2024 B still lack runnable reproduction, and 2024 C still lacks full 2024-2030 rotation, uncertainty, correlation, and complete template-export verification.

### 3.3 CUMCM 2022 A synthetic ODE validation

Completed run:

- Command: `python 05_scripts/reproduce_cumcm_2022_a_wave_synthetic.py`
- Report: `06_outputs/tables/cumcm_2022_a_wave_synthetic/reproduction_report.md`
- Figure: `06_outputs/figures/cumcm_2022_a_wave_synthetic/power_scan.svg`
- Artifacts: 8 tables/reports/figures across `06_outputs/tables/cumcm_2022_a_wave_synthetic/` and `06_outputs/figures/cumcm_2022_a_wave_synthetic/`
- Result: `wave_energy_dynamic_response_power_optimization_pipeline` can move from `candidate` / `needs_reproduction` to `validated_reference`.
- Boundary: this is a synthetic heave-only ODE-to-power interface validation, not a reproduction of A001's exact formulas, appendix code, official result workbooks, or reported numerical optima.

Do not promote it to `reusable_template`, `stable_pipeline`, or `SKILL.md` rule until official workbook-template export, stronger formula reconstruction, and repeated mechanism-to-objective cases exist.

### 3.4 CUMCM 2024 C single-year LP/template audit

Completed run:

- Command: `python 05_scripts/reproduce_cumcm_2024_c_lp_template_audit.py`
- Report: `06_outputs/tables/cumcm_2024_c_lp_template_audit/reproduction_report.md`
- Workbooks: `06_outputs/tables/cumcm_2024_c_lp_template_audit/result1_1_2024_skeleton.xlsx`; `06_outputs/tables/cumcm_2024_c_lp_template_audit/result1_2_2024_skeleton.xlsx`
- Artifacts: 16 tables/reports/workbooks under `06_outputs/tables/cumcm_2024_c_lp_template_audit/`
- Result: `multi_year_crop_planning_uncertainty_pipeline` remains `validated_reference` with stronger code evidence.
- Boundary: this is a one-year deterministic LP/template-audit skeleton, not C038 exact DEGA reproduction and not the full 2024-2030/Q2/Q3 workflow.

Do not promote it to `reusable_template`, `stable_pipeline`, or `SKILL.md` rule until multi-year no-replanting, three-year bean rotation, uncertainty, correlation/substitution, and complete official template exports are implemented and audited.

## 4. Do-Not-Update List

Do not update `SKILL.md` from the current evidence alone:

| Insight | Reason |
|---|---|
| Genetic algorithm for mechanism optimization | 2022 A guidance suggests theoretical or deterministic checks may be stronger in simple cases. |
| FY02/FY05/FY08 reference selection | 2022 B paper-specific choice. |
| Grey relational analysis for component association | 2022 C method requires composition-aware justification and should not become default. |
| Perfect or high classifier performance claims | Small samples and unreproduced thresholds make these unsafe. |
| Any OCR appendix code pattern | OCR code is not runnable source. |

## 5. Required Log Boundary

If any pipeline maturity field, Skill support file, template, checklist, or script is later updated from this review, add an entry to:

```text
02_knowledge_base/00_indices/skill_update_log.md
```

This review itself creates a maturity-management record but does not approve Skill changes.
