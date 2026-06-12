# APMCM 2024 CN A Shape-Family Comparison Pitfall

| Field | Value |
|---|---|
| card_id | `APMCM_2024_CN_A_shape_family_comparison_pitfall` |
| source_material | APMCM 2024 Chinese track official problem statement A |
| source_case | `06_outputs/apmcm_reference_drafts/2024_cn_optimization_batch/APMCM_2024_CN_A_optimization_extraction.md` |
| evidence_source | official problem statement only; no official excellent paper full text or post-contest guidance found |
| knowledge_type | pitfall |
| task_tags | `shape_comparison; model_validity; optimization_audit; proxy_objective` |
| model_tags | `conic_curve; constrained_optimization; comparable_scenario; sensitivity_analysis` |
| data_tags | `shape_family; structural_parameter; objective_proxy; result_table` |
| domain_tags | `aircraft_shape; engineering_design; general_competition_modeling` |
| recommended_views | `optimization_view; validation_view; writing_view` |
| pipeline_position | scenario-comparison audit after optimization |
| input_type | several candidate model families or design scenarios |
| output_type | warning criteria for rejecting incomparable optimization results |
| applicable_conditions | problems asking to compare several shapes, scenarios, policies, routes, or model families |
| unsuitable_conditions | comparisons where the alternatives intentionally optimize different objectives and are not meant to be ranked directly |
| reusable_parts | Require the same objective definition, unit system, hard constraints, and result table fields before claiming one shape or scenario is better. |
| non_reusable_parts | The specific circular, elliptical, parabolic, and hyperbolic shape families in the APMCM problem. |
| transferability | high |
| risk_of_blind_imitation | high |
| recommended_combinations | `model-validity-auditor`; `visualization-designer`; `chinese-paper-writer` |
| reproduction_suggestions | Build one comparison table with identical columns for every alternative and add a constraint-check column before writing conclusions. |

## Transfer Note

The main risk is decorative comparison: changing the shape family or scenario name while silently changing the objective or constraints. Such comparisons should not support final conclusions.
