# CUMCM 2023 A Mirror Coordinate Normal Interface

| Field | Value |
|---|---|
| card_id | `CUMCM_2023_A_mirror_coordinate_normal_interface` |
| source_material | official problem statement; A0165 official excellent paper; official guidance |
| source_case | `02_knowledge_base/01_case_studies/CUMCM_2023_A_case_study.md` |
| evidence_source | A0165 OCR pages 7-11; Wu guidance OCR pages 13-22 |
| knowledge_type | model_interface |
| task_tags | `coordinate_transform; vector_geometry; ray_modeling; model_interface` |
| model_tags | `mirror_normal; field_coordinate_system; mirror_coordinate_system; reflected_ray; vertex_geometry` |
| data_tags | `sun_vector; mirror_center; tower_center; receiver_center; mirror_width; mirror_height` |
| domain_tags | `heliostat_field; geometric_optics` |
| recommended_views | `mechanism_view; validation_view; optimization_view` |
| pipeline_position | between solar-position model and loss-efficiency models |
| input_type | sun direction vector, mirror center, receiver center, and mirror dimensions |
| output_type | mirror normal, mirror vertices, reflected ray, and local-coordinate transform |
| applicable_conditions | geometric simulation problems where later loss or feasibility checks depend on object orientation and local coordinates |
| unsuitable_conditions | aggregate models that do not require object-level geometry or ray paths |
| reusable_parts | Treat normal-vector calculation and field-to-mirror coordinate conversion as explicit interfaces consumed by shadow, blocking, and truncation modules. |
| non_reusable_parts | A0165's exact notation and OCR formulas. |
| transferability | high |
| risk_of_blind_imitation | medium-high |
| recommended_combinations | `model-interface-auditor`; `mechanism-modeling-expert`; `model-feasibility-tester` |
| reproduction_suggestions | Verify the reflected center ray points to the receiver center for several representative mirrors before computing losses. |
