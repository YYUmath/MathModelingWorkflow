---
card_id: HuaShuCup2026_C_fixed_storage_gridcharge_marginal_accounting
source_material: project:HuaShuCup2026_C_CalcPowerCoordination
source_case: 02_knowledge_base/01_case_studies/HuaShuCup2026_C_compute_power_coordination_project_case.md
evidence_source: 07_tables/q2_formal_epsilon_revised_20260808/q2_formal_scheme_comparison.csv; 05_code/run_q2_epsilon_alns_frontier.py
knowledge_type: model_interface
task_tags: carbon_aware_scheduling; fixed_state; energy_accounting; task_migration
model_tags: marginal_accounting; epsilon_constraint; local_search; LNS
data_tags: GridPurchase; GridCharge; curtailed_renewables; electricity_price; carbon_intensity; PUE
domain_tags: data_center; storage; renewable_energy; carbon_accounting
recommended_views: optimization_view; model_interface_view; validation_view; writing_view
pipeline_position: task_schedule_to_fixed_storage_energy_settlement
input_type: baseline energy state and task-induced facility-load change
output_type: corrected marginal cost, carbon and renewable-utilization evaluation
transferability: high
risk_of_blind_imitation: high
---

# Fixed-Storage Marginal Energy Accounting

## Core Reusable Experience

When a problem fixes a baseline storage trajectory, total grid purchase may include both facility-load purchase and grid charging. A task schedule must not reduce the fixed charging component. Verify the data definition, then define

\[
\bar P^{G,L}_{rt}=\bar P^{GridPurchase}_{rt}-\bar P^{GridCharge}_{rt}.
\]

Settle only the task-induced facility-load change. Additional load may first consume baseline curtailed renewables; reduced load first reduces \(\bar P^{G,L}_{rt}\), never fixed `GridCharge`.

## Applicable Conditions

- Input data aggregate several electricity uses into one purchase field.
- Storage operation is fixed in the current subproblem.
- Task-side changes are evaluated against a baseline operation.

## Unsuitable Conditions

- Storage decisions are variables; use a joint energy balance instead.
- The data definition proves total purchase excludes charging.

## Input And Output

Input: baseline energy fields, task-induced facility-load delta, prices, carbon intensity and renewable curtailment.

Output: corrected marginal cost, carbon and renewable-use metrics.

## Reusable And Non-Reusable Parts

- Reusable: energy-field dictionary, fixed-versus-decision status, zero-change recovery test.
- Non-reusable: project signs, units and any subtraction before the official field meaning is verified.

## Blind-Imitation Risk

The subtraction is not a generic accounting trick. Omitting the definition check can manufacture improvements by silently changing an exogenous storage state.

## Reproduction Suggestions

Create an accounting table for every energy field: producer, meaning, components, sign, unit and decision status. With zero task change, recomputed metrics must recover the baseline.
