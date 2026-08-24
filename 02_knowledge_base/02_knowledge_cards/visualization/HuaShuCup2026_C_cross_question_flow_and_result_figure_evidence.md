---
card_id: HuaShuCup2026_C_cross_question_flow_and_result_figure_evidence
source_material: project:HuaShuCup2026_C_CalcPowerCoordination
source_case: 02_knowledge_base/01_case_studies/HuaShuCup2026_C_compute_power_coordination_project_case.md
evidence_source: 08_paper/figures/final-flow.drawio; 05_code/run_q2_mechanism_visuals.py; 05_code/run_q3_visuals.py; 05_code/run_q4_visuals.py; 09_audit/judge_feedback_workflow_training_audit_20260824.md
knowledge_type: visualization_pattern
task_tags: flowchart; result_figure; multi_question_paper; claim_evidence; contribution_comparison
model_tags: model_interface; temporal_load; storage_operation; scenario_frontier; convergence_evidence
data_tags: code_generated_figures; result_tables; audit_records
domain_tags: data_center; energy_storage; general_competition_presentation
recommended_views: visualization_view; writing_view; model_interface_view
pipeline_position: figure_table_design_and_final_audit
input_type: selected model chain, source tables and reproducible figure scripts
output_type: flowchart plus per-question, contribution and solver-evidence visuals
transferability: high
risk_of_blind_imitation: medium
---

# Cross-Question Flow And Result-Figure Evidence

## Core Reusable Experience

Use one total flowchart for verified cross-question transfers, question figures for mechanisms, and one centralized table for cross-module contribution. Individually valid figures can still fail as a whole-paper evidence package when results are dispersed.

## Recommended Figure And Table Roles

| Visual | Purpose | Boundary |
|---|---|---|
| total flowchart | show data and real question handoffs | does not prove numerical improvement |
| forecast-versus-actual | expose error structure | does not validate task-level SLA |
| region-time load map | locate task-side flexibility | retain MW units and baseline |
| storage operation window | link renewable, charge/discharge and SOC | window is not whole-period proof |
| scenario frontier | show feasible/infeasible boundary | do not call it global Pareto without joint optimization |
| cross-module contribution table | compare task, storage and joint increments | label every fixed-state and feasible comparator |
| solver-evidence panel | show heuristic trajectories/seeds or MILP gap/status | LP residuals, MILP gaps and heuristic convergence are not interchangeable |

## Required Contribution Questions

1. What changed at each stage?
2. Which metric improved under the same comparator?
3. Which hard constraints still hold?
4. What is attributable to task versus storage flexibility?
5. Which contribution is small or condition-dependent?

## Non-Reusable Parts And Blind-Imitation Risk

Do not copy the project's layout, colors, regions or values. A decorative total chart or many dispersed figures do not replace a concentrated comparison.

## Reproduction Suggestions

Record source table, code path, paper location, claim and limitation for every visual. Render at final paper width. Render the complete PDF and scan for editing reminders, stale metrics and unreadable labels.
