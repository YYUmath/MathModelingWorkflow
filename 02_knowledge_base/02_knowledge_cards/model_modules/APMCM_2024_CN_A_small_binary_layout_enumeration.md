# APMCM 2024 CN A Small Binary Layout Enumeration

| Field | Value |
|---|---|
| card_id | `APMCM_2024_CN_A_small_binary_layout_enumeration` |
| source_material | APMCM 2024 Chinese track official problem statement A |
| source_case | `06_outputs/apmcm_reference_drafts/2024_cn_optimization_batch/APMCM_2024_CN_A_optimization_extraction.md` |
| evidence_source | official problem statement only; no official excellent paper full text or post-contest guidance found |
| knowledge_type | model_module |
| task_tags | `binary_decision; constrained_optimization; enumeration_baseline; engineering_design` |
| model_tags | `binary_variable; complete_enumeration; mixed_continuous_discrete_optimization; baseline_comparison` |
| data_tags | `binary_layout; parameter_range; objective_proxy; constraint_table` |
| domain_tags | `aircraft_shape; structural_layout; general_optimization` |
| recommended_views | `optimization_view; validation_view` |
| pipeline_position | exact baseline inside mixed-variable optimization |
| input_type | small binary layout vector and continuous parameter ranges |
| output_type | candidate binary configurations with optimized continuous parameters and feasibility checks |
| applicable_conditions | optimization tasks with a small number of binary layout, selection, activation, or placement variables |
| unsuitable_conditions | high-dimensional binary problems where complete enumeration is computationally impossible |
| reusable_parts | Enumerate small binary choices first, solve or score the continuous subproblem under each choice, and use this as the baseline before accepting heuristic results. |
| non_reusable_parts | The exact number and physical meaning of APMCM A's aircraft rib variables. |
| transferability | high |
| risk_of_blind_imitation | medium |
| recommended_combinations | `model-feasibility-tester`; `optimization-modeling-expert`; `model-validity-auditor` |
| reproduction_suggestions | Implement enumeration on a toy subset and verify that every binary vector maps to a legal physical or business configuration. |

## Transfer Note

The reusable lesson is not "always enumerate"; it is "do not use a complex heuristic before checking whether the discrete design space is small enough for exact enumeration or a transparent baseline."
