# CUMCM 2023 A Rated-Power Structured Search

| Field | Value |
|---|---|
| card_id | `CUMCM_2023_A_rated_power_structured_search` |
| source_material | official problem statement; A0165 official excellent paper; official guidance |
| source_case | `02_knowledge_base/01_case_studies/CUMCM_2023_A_case_study.md` |
| evidence_source | official problem Q2-Q3; A0165 OCR pages 17-24; Wu guidance OCR pages 36-39 |
| knowledge_type | model_module |
| task_tags | `constrained_optimization; structured_search; rated_power; layout_design` |
| model_tags | `coarse_to_fine_search; ternary_search; orthogonal_design; parameter_reduction; unit_area_objective` |
| data_tags | `tower_position; mirror_size; mirror_height; mirror_count; mirror_positions; rated_output` |
| domain_tags | `heliostat_field; layout_optimization` |
| recommended_views | `optimization_view; validation_view` |
| pipeline_position | after the physical evaluator is validated |
| input_type | reusable optical-efficiency evaluator and design-variable bounds |
| output_type | candidate layout satisfying rated output and maximizing unit-area output |
| applicable_conditions | high-dimensional design tasks with strong geometry, monotonicity, or structural parameter relations |
| unsuitable_conditions | problems where no structural reduction or feasibility-preserving parameterization can be justified |
| reusable_parts | Use physical insight, rough sizing, coarse-to-fine search, and orthogonal-design thinking before expensive global search. |
| non_reusable_parts | A0165's exact ternary-search variables and Monte Carlo height-adjustment settings. |
| transferability | medium-high |
| risk_of_blind_imitation | high |
| recommended_combinations | `optimization-modeling-expert`; `modeling-idea-analyzer`; `model-feasibility-tester` |
| reproduction_suggestions | Check the rated-output constraint independently after each candidate solution; do not optimize unit-area output alone. |
