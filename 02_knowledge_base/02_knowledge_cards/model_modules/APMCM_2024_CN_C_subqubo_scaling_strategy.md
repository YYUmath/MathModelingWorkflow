# APMCM 2024 CN C subQUBO Scaling Strategy

| Field | Value |
|---|---|
| card_id | `APMCM_2024_CN_C_subqubo_scaling_strategy` |
| source_material | APMCM 2024 Chinese track C attachment 1, subQUBO hybrid annealing paper |
| source_case | `06_outputs/apmcm_reference_drafts/2024_cn_optimization_batch/APMCM_2024_CN_C_qubo_attachments_deep_reading.md` |
| evidence_source | official problem-package attachment only; not an official excellent paper or post-contest guidance |
| knowledge_type | model_module |
| task_tags | `large_scale_qubo; decomposition; heuristic_solver; solver_capacity` |
| model_tags | `subQUBO; hybrid_annealing; variable_selection; Ising_machine; quasi_ground_state` |
| data_tags | `binary_solution_instance; variable_variation; subproblem_size; objective_value` |
| domain_tags | `quantum_optimization; general_combinatorial_optimization` |
| recommended_views | `optimization_view; validation_view` |
| pipeline_position | scale-control option after full QUBO formulation |
| input_type | QUBO model whose bit count may exceed solver or hardware capacity |
| output_type | subproblem extraction strategy and iterative improvement plan |
| applicable_conditions | QUBO models with too many variables for the available solver or hardware, especially when candidate solutions can guide variable selection |
| unsuitable_conditions | small QUBO instances that can be solved directly or models where decomposition breaks essential global constraints |
| reusable_parts | State bit-scale limits, justify variable subset extraction, iterate between subproblem solving and full-problem objective recomputation. |
| non_reusable_parts | The attachment's exact theorem, parameter names, or claimed experimental performance. |
| transferability | medium-high |
| risk_of_blind_imitation | high |
| recommended_combinations | `model-feasibility-tester`; `optimization-modeling-expert`; `code-reproduction-orchestrator` |
| reproduction_suggestions | Compare full small-instance solving with subQUBO decomposition to check whether decomposition preserves feasibility and objective quality. |

## Transfer Note

subQUBO is a scale-management idea, not a substitute for modeling. Use it only after the complete QUBO variables, penalties, and bit count are clear.
