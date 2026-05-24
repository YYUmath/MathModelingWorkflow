# CUMCM 2023 B Slope Swath Geometry Chain

| Field | Value |
|---|---|
| card_id | `CUMCM_2023_B_slope_swath_geometry_chain` |
| source_material | official problem statement; B477 official excellent paper; official guidance |
| source_case | `02_knowledge_base/01_case_studies/CUMCM_2023_B_case_study.md` |
| evidence_source | B477 OCR pages 1-10; official guidance OCR pages 16-31 |
| knowledge_type | problem_decomposition |
| task_tags | `mechanism_modeling; geometric_coverage; swath_width; multi_stage_modeling` |
| model_tags | `trigonometric_geometry; slope_plane; swath_width; overlap_rate` |
| data_tags | `opening_angle; water_depth; slope_angle; line_spacing; direction_angle` |
| domain_tags | `multibeam_bathymetry; survey_line_design; seabed_mapping` |
| recommended_views | `mechanism_view; optimization_view; validation_view` |
| pipeline_position | first-stage evaluator before route optimization |
| input_type | problem constants, local depth, slope, and route direction |
| output_type | left/right swath width, total coverage width, and adjacent overlap |
| applicable_conditions | coverage or scanning problems where local geometry determines effective strip width |
| unsuitable_conditions | route problems where coverage is independent of local geometry |
| reusable_parts | Build the geometry evaluator first, then pass width and overlap interfaces to later line-spacing decisions. |
| non_reusable_parts | Exact 2023B angle values, table values, and B477's numerical results. |
| transferability | high |
| risk_of_blind_imitation | medium |
| recommended_combinations | `mechanism-modeling-expert`; `model-interface-auditor`; `model-feasibility-tester` |
| reproduction_suggestions | Test the formula on flat seabed and symmetric slope cases before using it in a route optimizer. |
