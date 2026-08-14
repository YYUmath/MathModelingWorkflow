---
card_id: HuaShuCup2026_C_cross_question_flow_and_result_figure_evidence
source_material: project:HuaShuCup2026_C_CalcPowerCoordination
source_case: 02_knowledge_base/01_case_studies/HuaShuCup2026_C_compute_power_coordination_project_case.md
evidence_source: 08_paper/figures/final-flow.drawio; 08_paper/figures/final-flow-outline.md; 05_code/run_q2_mechanism_visuals.py; 05_code/run_q3_visuals.py; 05_code/run_q4_visuals.py; selected 07_tables result files
knowledge_type: visualization_pattern
task_tags: flowchart; result_figure; multi_question_paper; claim_evidence
model_tags: model_interface; temporal_load; storage_operation; scenario_frontier
data_tags: code_generated_figures; result_tables; audit_records
domain_tags: data_center; energy_storage; general_competition_presentation
recommended_views: visualization_view; writing_view; model_interface_view
pipeline_position: figure_table_design_and_final_audit
input_type: selected model chain, source tables and reproducible figure scripts
output_type: flowchart plus per-question result and robustness visuals
transferability: high
risk_of_blind_imitation: medium
---

# Cross-Question Flow And Result-Figure Evidence

## Core Reusable Experience

Use one total flowchart to show only verified cross-question transfers, then use question-level figures to explain the mechanism of each result. Do not substitute a decorative overall diagram for actual result evidence.

## Recommended Figure Roles

| Visual | Purpose | Supported conclusion | Boundary |
|---|---|---|---|
| total flowchart | show data, Q1 feasibility rules, Q2/Q3 parallel inputs and Q4 coupling | the model chain is connected | it does not prove numerical improvement |
| forecast-versus-actual plot | show error structure by task type | prediction supports demand-level interpretation | it does not validate task-level SLA |
| region-time load-change map | show where task migration changes facility load | task-side flexibility follows low-carbon time-space conditions | colors must retain MW units and baseline definition |
| storage operation window | link renewable surplus, charge/discharge and SOC | storage transfers energy across time while satisfying SOC return | a window is illustrative, not whole-period proof |
| carbon-budget frontier / sensitivity plot | show feasible and infeasible scenario boundary | policy is condition-sensitive | do not call it a global Pareto front unless all variables are jointly optimized |

## Reproduction Suggestions

For every final visual, record source table, code path, paper location, exact claim and limitation. Render it at final paper width and inspect labels, units, legend, Chinese font and whether the conclusion is stated in nearby prose.
