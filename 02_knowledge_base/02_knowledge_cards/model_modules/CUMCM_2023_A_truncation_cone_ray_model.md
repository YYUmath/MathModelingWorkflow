# CUMCM 2023 A Truncation Cone-Ray Model

| Field | Value |
|---|---|
| card_id | `CUMCM_2023_A_truncation_cone_ray_model` |
| source_material | official problem statement; A0165 official excellent paper; official guidance |
| source_case | `02_knowledge_base/01_case_studies/CUMCM_2023_A_case_study.md` |
| evidence_source | official problem appendix; A0165 OCR pages 8-12; Wu guidance OCR pages 23-31 |
| knowledge_type | model_module |
| task_tags | `truncation_efficiency; cone_ray; receiver_interception; mechanism_modeling` |
| model_tags | `ray_sampling; integral_model; HFLCAL_reference; receiver_hit_test` |
| data_tags | `receiver_radius; receiver_height; mirror_point; reflected_cone; ray_samples` |
| domain_tags | `heliostat_field; solar_thermal_power; geometric_optics` |
| recommended_views | `mechanism_view; validation_view` |
| pipeline_position | optical efficiency component after reflected rays are defined |
| input_type | reflected ray direction, cone-angle assumption, mirror point set, and receiver geometry |
| output_type | truncation efficiency and intercepted-energy proportion |
| applicable_conditions | optical or projection problems where a finite receiver captures only part of a reflected or emitted beam |
| unsuitable_conditions | problems where the target receiver is effectively infinite or the beam footprint is irrelevant |
| reusable_parts | Treat truncation as a receiver-interception problem and use cone-ray, integral, or sampled-ray methods with explicit accuracy checks. |
| non_reusable_parts | Exact angular discretization, HFLCAL approximation details, and A0165 numerical truncation values. |
| transferability | medium-high |
| risk_of_blind_imitation | medium-high |
| recommended_combinations | `mechanism-modeling-expert`; `model-feasibility-tester`; `model-validity-auditor` |
| reproduction_suggestions | Compare one simple analytic or high-sample ray case against the chosen approximation before using it in optimization. |
