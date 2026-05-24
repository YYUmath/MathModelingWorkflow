# CUMCM 2023 B Curve Line Overlap Pitfall

| Field | Value |
|---|---|
| card_id | `CUMCM_2023_B_curve_line_overlap_pitfall` |
| source_material | official guidance |
| source_case | `02_knowledge_base/01_case_studies/CUMCM_2023_B_case_study.md` |
| evidence_source | official guidance OCR pages 72-76 |
| knowledge_type | pitfall |
| task_tags | `route_design; overlap_definition; heuristic_misuse; model_validity` |
| model_tags | `curved_line; nonparallel_line; overlap_rate; solver_risk` |
| data_tags | `line_geometry; swath_boundary; local_depth; route_coordinates` |
| domain_tags | `survey_line_design; geometric_route_planning; general_competition_modeling` |
| recommended_views | `validation_view; optimization_view` |
| pipeline_position | route idea screening before optimization |
| input_type | proposed curved or nonparallel route idea |
| output_type | accept/reject decision and required additional definitions |
| applicable_conditions | teams want to improve route length with curved or nonparallel lines |
| unsuitable_conditions | already well-defined parallel-line route where overlap is standard |
| reusable_parts | Ask three questions: how is overlap between two curves defined, why should this curve principle work, and how will the model be solved and audited? |
| non_reusable_parts | Any claim that curved routes are always better for 2023B-style problems. |
| transferability | high |
| risk_of_blind_imitation | high |
| recommended_combinations | `modeling-idea-analyzer`; `model-interface-auditor`; `model-validity-auditor` |
| reproduction_suggestions | Reject curved-route ideas until a two-curve overlap toy example is computable and produces interpretable metrics. |
