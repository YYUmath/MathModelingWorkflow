# CUMCM 2024 C Workbook-To-Optimization Contract

| Field | Value |
|---|---|
| card_id | `CUMCM_2024_C_workbook_to_optimization_contract` |
| source_material | official problem statement and attachments; official guidance |
| source_case | `02_knowledge_base/01_case_studies/CUMCM_2024_C_case_study.md` |
| evidence_source | official attachments `附件1.xlsx`, `附件2.xlsx`, `附件3`; Tan guidance OCR |
| knowledge_type | data_processing |
| task_tags | `data_contract; official_template; parameter_extraction; optimization_input` |
| model_tags | `set_definition; parameter_table; input_output_contract` |
| data_tags | `xlsx; land_area; crop_suitability; yield_cost_price; sales_basis; result_template` |
| domain_tags | `agricultural_planning; competition_artifact` |
| recommended_views | `optimization_view; validation_view` |
| pipeline_position | before decision-variable and objective construction |
| input_type | official Excel workbooks and required output templates |
| output_type | normalized model sets, parameters, and template mapping |
| applicable_conditions | competition problems where official attachments define model parameters and required output files |
| unsuitable_conditions | text-only problems with no structured input or external output artifact |
| reusable_parts | Create a mapping from workbook fields to model sets, parameters, variables, constraints, and template cells. |
| non_reusable_parts | Exact sheet names, row numbers, and crop-specific parameter values. |
| transferability | high |
| risk_of_blind_imitation | medium |
| recommended_combinations | `code-reproduction-orchestrator`; `model-feasibility-tester`; `model-validity-auditor` |
| reproduction_suggestions | Save a field-mapping table and verify row counts before solving any optimization model. |
