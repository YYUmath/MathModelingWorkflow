# CUMCM 2023 A Optical Efficiency Component Chain

| Field | Value |
|---|---|
| card_id | `CUMCM_2023_A_optical_efficiency_component_chain` |
| source_material | official problem statement; A0165 official excellent paper; official guidance |
| source_case | `02_knowledge_base/01_case_studies/CUMCM_2023_A_case_study.md` |
| evidence_source | official problem appendix; A0165 OCR pages 1-12; Wu guidance OCR pages 1-35 |
| knowledge_type | problem_decomposition |
| task_tags | `mechanism_modeling; optical_efficiency; component_decomposition; output_evaluation` |
| model_tags | `solar_position; DNI; cosine_efficiency; shadow_blocking_efficiency; truncation_efficiency; thermal_output` |
| data_tags | `field_geometry; heliostat_positions; receiver_geometry; time_sampling; mirror_area` |
| domain_tags | `heliostat_field; solar_thermal_power; geometric_optics` |
| recommended_views | `mechanism_view; optimization_view; validation_view` |
| pipeline_position | whole-problem decomposition before optimization |
| input_type | official geometry constants, time samples, and heliostat coordinates |
| output_type | component efficiencies, field output power, and unit-area output |
| applicable_conditions | mechanism-heavy problems where the final objective is a product or chain of interpretable physical components |
| unsuitable_conditions | black-box prediction tasks where no physical efficiency components are defined |
| reusable_parts | Decompose the evaluator into solar state, mirror normal, shadow/blocking, truncation, atmospheric transmission, reflectance, and output power. |
| non_reusable_parts | Exact heliostat constants, receiver dimensions, and numerical efficiency values from A0165. |
| transferability | high |
| risk_of_blind_imitation | medium |
| recommended_combinations | `mechanism-modeling-expert`; `model-interface-auditor`; `model-validity-auditor` |
| reproduction_suggestions | Build a small evaluator for one mirror and one time point before aggregating monthly or yearly results. |
