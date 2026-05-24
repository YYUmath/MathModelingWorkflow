# CUMCM 2023 A Result Template And Rated Output Audit

| Field | Value |
|---|---|
| card_id | `CUMCM_2023_A_result_template_and_rated_output_audit` |
| source_material | official problem statement; official templates; A0165 official excellent paper |
| source_case | `02_knowledge_base/01_case_studies/CUMCM_2023_A_case_study.md` |
| evidence_source | official result templates `result2.xlsx`, `result3.xlsx`; A0165 OCR result tables |
| knowledge_type | validation_pattern |
| task_tags | `rated_constraint; template_audit; result_validation; reproducibility` |
| model_tags | `constraint_check; artifact_manifest; output_file_audit` |
| data_tags | `result2_xlsx; result3_xlsx; tower_position; mirror_layout; thermal_output` |
| domain_tags | `heliostat_field; competition_artifact` |
| recommended_views | `validation_view; optimization_view; writing_view` |
| pipeline_position | after optimization and before final claims |
| input_type | output workbooks, design tables, and reproduced power calculation |
| output_type | rated-output, spacing, field-boundary, and template-compliance audit |
| applicable_conditions | competition problems that require external result files and include hard output thresholds |
| unsuitable_conditions | purely explanatory problems with no formal output template or threshold |
| reusable_parts | Audit the objective, hard constraints, and required output files separately before accepting a numerical result. |
| non_reusable_parts | Exact 60 MW threshold and A题 template schema when the target problem differs. |
| transferability | high |
| risk_of_blind_imitation | low-medium |
| recommended_combinations | `code-reproduction-orchestrator`; `model-feasibility-tester`; `model-validity-auditor` |
| reproduction_suggestions | Generate a table with rated output, exclusion-zone, field-radius, spacing, dimension, height, and template-coverage checks. |
