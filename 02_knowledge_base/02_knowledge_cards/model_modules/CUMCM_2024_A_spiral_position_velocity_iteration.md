# CUMCM 2024 A Spiral Position-Velocity Iteration

| Field | Value |
|---|---|
| card_id | `CUMCM_2024_A_spiral_position_velocity_iteration` |
| source_material | A163 official excellent paper; official guidance |
| source_case | `02_knowledge_base/01_case_studies/CUMCM_2024_A_case_study.md` |
| evidence_source | A163 OCR pages 7-11; official guidance pages 4-5 |
| knowledge_type | model_module |
| task_tags | `geometric_kinematics; position_iteration; velocity_iteration` |
| model_tags | `archimedean_spiral; arc_length_inversion; fixed_distance_constraint; tangent_velocity` |
| data_tags | `board_length; handle_spacing; pitch; head_speed` |
| domain_tags | `linked_chain_motion` |
| recommended_views | `mechanism_view; validation_view` |
| pipeline_position | base state generator |
| input_type | leading handle path coordinate and board geometry |
| output_type | all follower handle positions and speeds |
| applicable_conditions | linked-body path problems with explicit leading path and fixed joint distances |
| unsuitable_conditions | flexible bodies, stochastic movement, or path-free decision problems |
| reusable_parts | Derive the leading state from path geometry, then iteratively solve follower states by fixed-distance constraints. |
| non_reusable_parts | Exact formulas and coordinate origins from 2024 A without re-derivation. |
| transferability | medium-high |
| risk_of_blind_imitation | medium |
| recommended_combinations | `mechanism-modeling-expert`; `model-feasibility-tester`; `code-reproduction-orchestrator` |
| reproduction_suggestions | Test a short chain first and verify distance residuals and finite-difference velocities before scaling to all handles. |
