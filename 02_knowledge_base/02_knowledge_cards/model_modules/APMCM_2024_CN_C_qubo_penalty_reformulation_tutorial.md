# APMCM 2024 CN C QUBO Penalty Reformulation Tutorial

| Field | Value |
|---|---|
| card_id | `APMCM_2024_CN_C_qubo_penalty_reformulation_tutorial` |
| source_material | APMCM 2024 Chinese track C attachment 2, QUBO formulation tutorial |
| source_case | `06_outputs/apmcm_reference_drafts/2024_cn_optimization_batch/APMCM_2024_CN_C_qubo_attachments_deep_reading.md` |
| evidence_source | official problem-package attachment only; not an official excellent paper or post-contest guidance |
| knowledge_type | model_module |
| task_tags | `qubo_modeling; constraint_reformulation; binary_optimization; penalty_method` |
| model_tags | `QUBO; binary_variable; penalty_term; slack_variable; set_partitioning; knapsack` |
| data_tags | `binary_decision; constraint_matrix; objective_coefficient; penalty_weight` |
| domain_tags | `general_combinatorial_optimization; quantum_optimization; logistics` |
| recommended_views | `optimization_view; validation_view` |
| pipeline_position | QUBO formulation before solver selection |
| input_type | constrained 0-1 optimization model with objective and explicit constraints |
| output_type | QUBO objective with traceable original objective terms and constraint penalty terms |
| applicable_conditions | binary or discretized optimization problems where constraints can be represented by interpretable quadratic penalties |
| unsuitable_conditions | problems where continuous variables dominate or where penalty terms would hide unvalidated business constraints |
| reusable_parts | Convert constraints into zero-for-feasible and positive-for-infeasible penalty terms; explain how linear and quadratic terms enter the Q matrix. |
| non_reusable_parts | Specific numerical tutorial examples and application claims from the attachment. |
| transferability | high |
| risk_of_blind_imitation | high |
| recommended_combinations | `optimization-modeling-expert`; `model-interface-auditor`; `model-validity-auditor` |
| reproduction_suggestions | Start from a tiny constrained binary example and verify that feasible assignments get zero penalty while infeasible assignments are penalized. |

## Transfer Note

The reusable unit is the reformulation discipline: write the constrained model first, then add QUBO penalties. Do not begin with a Q matrix that has no visible link to the original objective and constraints.
