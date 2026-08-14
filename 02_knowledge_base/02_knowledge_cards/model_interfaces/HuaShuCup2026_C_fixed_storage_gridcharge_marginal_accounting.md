---
card_id: HuaShuCup2026_C_fixed_storage_gridcharge_marginal_accounting
source_material: project:HuaShuCup2026_C_CalcPowerCoordination
source_case: 02_knowledge_base/01_case_studies/HuaShuCup2026_C_compute_power_coordination_project_case.md
evidence_source: 07_tables/q2_formal_epsilon_revised_20260808/q2_formal_scheme_comparison.csv; 05_code/run_q2_epsilon_alns_frontier.py; 09_audit/HuaShuCup2026_C_knowledge_deposition_evolution_review_20260811.md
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

When a problem fixes a baseline storage trajectory, total grid purchase is often the sum of facility-load purchase and grid charging. A task schedule must not reduce the fixed charging component. Define

\[
\bar P^{G,L}_{rt}=\bar P^{GridPurchase}_{rt}-\bar P^{GridCharge}_{rt},
\]

then settle only the task-induced facility-load change. Additional load first consumes baseline curtailed renewable energy; reduced load first reduces \(\bar P^{G,L}_{rt}\), never the fixed `GridCharge`.

## Applicable Conditions

- Input data aggregate several physical electricity uses into one purchase field.
- Storage operation is explicitly fixed in the current subproblem.
- Task-side changes are evaluated against a baseline operation.

## Unsuitable Conditions

- Storage decisions are also variables; use a joint energy balance instead.
- The data definition proves that total purchase already excludes charging.

## Blind-Imitation Risk

The subtraction is not a generic accounting trick. It is valid only after verifying units, signs, time step and that `GridCharge` really belongs to the baseline total purchase. Omitting this check can manufacture cost and carbon improvements by silently altering an exogenous storage state.

## Reproduction Suggestions

Before optimization, add an accounting table for every energy field: producer, physical meaning, included components, sign, unit and whether it is a decision or a fixed baseline. Test zero task change: all recomputed energy metrics must exactly recover the baseline.
