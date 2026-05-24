# CUMCM 2024 C Land-Crop-Season MILP Constraints

| Field | Value |
|---|---|
| card_id | `CUMCM_2024_C_land_crop_season_milp_constraints` |
| source_material | official problem statement; official guidance; C038 official excellent paper |
| source_case | `02_knowledge_base/01_case_studies/CUMCM_2024_C_case_study.md` |
| evidence_source | official problem text; C038 OCR pages 4-5; Tan guidance OCR |
| knowledge_type | model_module |
| task_tags | `constrained_optimization; resource_allocation; crop_rotation; feasibility_modeling` |
| model_tags | `MILP; binary_variable; area_variable; rotation_constraint; suitability_constraint` |
| data_tags | `land_type; plot_area; crop_type; season; year; bean_rotation` |
| domain_tags | `agricultural_planning; planting_strategy` |
| recommended_views | `optimization_view; validation_view` |
| pipeline_position | deterministic base model |
| input_type | land, crop, season, year, and agronomic rule tables |
| output_type | feasible planting decision space |
| applicable_conditions | planning problems with resource-product-time allocation and explicit suitability or rotation rules |
| unsuitable_conditions | problems where variables are continuous aggregate quantities without item-level feasibility rules |
| reusable_parts | Define area variables and binary activation variables, then encode capacity, suitability, no-replanting, and rotation constraints. |
| non_reusable_parts | Exact land categories, crop category rules, and bean-rotation period if the target problem differs. |
| transferability | high |
| risk_of_blind_imitation | medium-high |
| recommended_combinations | `optimization-modeling-expert`; `model-interface-auditor`; `model-feasibility-tester` |
| reproduction_suggestions | Test each constraint family separately on a small subset before solving the full model. |
