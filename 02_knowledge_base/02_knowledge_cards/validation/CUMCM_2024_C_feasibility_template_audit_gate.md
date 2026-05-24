# CUMCM 2024 C Feasibility Template Audit Gate

| Field | Value |
|---|---|
| card_id | `CUMCM_2024_C_feasibility_template_audit_gate` |
| source_material | official problem statement; official result templates; official guidance |
| source_case | `02_knowledge_base/01_case_studies/CUMCM_2024_C_case_study.md` |
| evidence_source | official templates `result1_1.xlsx`, `result1_2.xlsx`, `result2.xlsx`; Tan guidance OCR |
| knowledge_type | validation_pattern |
| task_tags | `feasibility_audit; template_audit; result_validation; reproducibility` |
| model_tags | `constraint_check; artifact_manifest; solution_validation` |
| data_tags | `result_xlsx; planting_plan; constraint_report; missing_cell_report` |
| domain_tags | `agricultural_planning; competition_artifact` |
| recommended_views | `validation_view; optimization_view; writing_view` |
| pipeline_position | after optimization and before final paper conclusions |
| input_type | model output tables and official result templates |
| output_type | feasibility audit report and template-completion evidence |
| applicable_conditions | problems requiring official output files or structured result templates |
| unsuitable_conditions | purely theoretical problems with no external output artifact |
| reusable_parts | Check hard constraints, template coverage, unit consistency, and code-to-paper consistency before final writing. |
| non_reusable_parts | Exact C题 template layout and crop-specific checks. |
| transferability | high |
| risk_of_blind_imitation | low-medium |
| recommended_combinations | `model-feasibility-tester`; `code-reproduction-orchestrator`; `model-validity-auditor` |
| reproduction_suggestions | Generate an audit table listing each constraint family, violation count, and source script. |
