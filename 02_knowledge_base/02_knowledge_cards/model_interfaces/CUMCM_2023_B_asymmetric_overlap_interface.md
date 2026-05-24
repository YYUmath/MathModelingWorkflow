# CUMCM 2023 B Asymmetric Overlap Interface

| Field | Value |
|---|---|
| card_id | `CUMCM_2023_B_asymmetric_overlap_interface` |
| source_material | official problem statement; B477 official excellent paper; official guidance |
| source_case | `02_knowledge_base/01_case_studies/CUMCM_2023_B_case_study.md` |
| evidence_source | B477 OCR pages 4-6; official guidance OCR pages 69-71 |
| knowledge_type | model_interface |
| task_tags | `overlap_definition; model_interface; geometric_validation; route_planning` |
| model_tags | `left_right_swath; asymmetric_width; adjacent_line_overlap; angle_formula` |
| data_tags | `line_spacing; local_depth; slope_angle; direction_angle; swath_boundary` |
| domain_tags | `multibeam_bathymetry; geometric_coverage` |
| recommended_views | `mechanism_view; validation_view; optimization_view` |
| pipeline_position | interface between swath evaluator and route planner |
| input_type | two adjacent line states and their left/right coverage widths |
| output_type | overlap rate compatible with the chosen geometry |
| applicable_conditions | adjacent coverage strips have direction-dependent or slope-dependent asymmetric widths |
| unsuitable_conditions | flat homogeneous settings where a single symmetric width is sufficient |
| reusable_parts | Treat overlap definition as a model interface; every later route metric must use the same definition. |
| non_reusable_parts | B477's exact symbolic notation and OCR-read formulas. |
| transferability | high |
| risk_of_blind_imitation | high |
| recommended_combinations | `model-interface-auditor`; `model-validity-auditor`; `optimization-modeling-expert` |
| reproduction_suggestions | Build a two-line toy case and verify that changing line direction does not silently change the meaning of overlap. |
