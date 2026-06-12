---
card_id: cross_case_interface_failure_patterns
source_case: cross_case:CUMCM_2023_C;CUMCM_2024_B;CUMCM_2024_C;WZU2026_A_EV_Battery
source_paper: mixed official-source cases and project review
evidence_source: CUMCM_2023_C_price_demand_replenishment_interface; CUMCM_2024_B_defect_rate_to_decision_model_interface; CUMCM_2024_C_surplus_sales_linearization_interface; WZU2026_A_regulation_scenario_capacity_interface
knowledge_type: model_interface
task_tags: model_interface; interface_failure; result_traceability; multi_stage_modeling
model_tags: input_output_contract; parameter_status; decision_chain; conclusion_interface
data_tags: demand_price_cost; defect_rate; production_sales; scenario_parameter
domain_tags: general_competition_modeling
recommended_views: validation_view; optimization_view; writing_view
pipeline_position: interface_audit_before_final_model_selection
input_type: candidate multi-model pipeline and module outputs
output_type: interface failure table and repair plan
transferability: high
risk_of_blind_imitation: low-medium
---

# Cross-Case Interface Failure Patterns

## 1. Core reusable experience

Multi-model solutions fail when a model output is not a valid input for the next stage, or when a paper conclusion is not actually supported by a model result.

The reusable audit chain is:

```text
data interface -> result interface -> conclusion interface -> narrative interface
```

## 2. Evidence sources

| Source | Valid interface lesson | Failure prevented |
|---|---|---|
| CUMCM 2023 C | demand, price, cost, loss, replenishment, and profit must be in one contract | forecasting accuracy is reported but no decision can be derived |
| CUMCM 2024 B | defect-rate parameter must be labeled as known, estimated, bounded, or distributional | sampled estimates are treated as exact constants |
| CUMCM 2024 C | production, normal sales, surplus, waste, and discounted sales must be explicit | profit objective double-counts or ignores surplus |
| WZU2026 A | policy compliance and user-scenario performance must remain separate | scenario result is written as regulatory compliance |

## 3. Interface failure table

| Failure pattern | Symptom | Repair evidence |
|---|---|---|
| missing parameter status | downstream decisions use a number without source or uncertainty label | add parameter-source/status column before optimization |
| incompatible units or meanings | output name matches input name but the meaning differs | add unit, formula, and source rows in the interface table |
| decorative forecast | forecast model exists but pricing, inventory, or decision model ignores it | write the demand-to-decision equation before model choice |
| unsupported conclusion | conclusion mentions policy, profit, or robustness not present in outputs | map every conclusion to table, figure, formula, code output, or citation |
| template-output gap | paper has result tables but official workbook or template is not generated | add artifact manifest and body-result consistency audit |

## 4. Applicable conditions

- The solution has two or more model modules.
- One subproblem feeds another subproblem.
- Parameters are estimated, scenario-based, or transformed.
- The paper has final recommendations or policy conclusions.

## 5. Unsuitable conditions

- A purely descriptive one-module problem with no downstream decision.
- A proof-only problem where no data, code output, or artifact flow exists.

## 6. Reusable parts

1. interface table with input, output, unit, source, status, consumer module, and paper use;
2. failure-pattern table;
3. repair evidence column;
4. conclusion-to-artifact map.

## 7. Non-reusable parts

1. case-specific parameter values;
2. domain-specific standards or crop/retail/product details;
3. exact author formulas from OCR papers.

## 8. Reproduction suggestions

Before final route selection, build a small interface table:

| Output variable | Producer | Meaning | Status | Consumer | Paper claim |
|---|---|---|---|---|---|

If any row has no consumer or no supported claim, the module is likely decorative.
