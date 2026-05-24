# CUMCM 2023 B Parallel Line Spacing Route

| Field | Value |
|---|---|
| card_id | `CUMCM_2023_B_parallel_line_spacing_route` |
| source_material | B477 official excellent paper; official guidance |
| source_case | `02_knowledge_base/01_case_studies/CUMCM_2023_B_case_study.md` |
| evidence_source | B477 OCR pages 11-13; official guidance OCR pages 31-38 and 72-73 |
| knowledge_type | model_module |
| task_tags | `route_design; constrained_optimization; line_spacing; coverage_planning` |
| model_tags | `parallel_lines; greedy_spacing; contour_direction; boundary_coverage` |
| data_tags | `rectangle_boundary; swath_width; overlap_target; line_coordinates` |
| domain_tags | `survey_line_design; seabed_mapping; geometric_route_planning` |
| recommended_views | `optimization_view; validation_view` |
| pipeline_position | simple-surface route design after coverage geometry |
| input_type | local plane geometry, target overlap, and region boundary |
| output_type | concrete parallel line coordinates and total route length |
| applicable_conditions | seabed can be approximated as a plane and line direction is justifiable |
| unsuitable_conditions | strongly curved or mixed terrain without partitioning |
| reusable_parts | Use the coverage evaluator to compute spacing recursively, then output line coordinates and audit boundary coverage. |
| non_reusable_parts | 34-line count and 68-nautical-mile result outside the 2023B simple rectangle. |
| transferability | medium-high |
| risk_of_blind_imitation | medium-high |
| recommended_combinations | `optimization-modeling-expert`; `model-feasibility-tester`; `visualization-designer` |
| reproduction_suggestions | Require a line-coordinate table, not only a plot or line count. |
