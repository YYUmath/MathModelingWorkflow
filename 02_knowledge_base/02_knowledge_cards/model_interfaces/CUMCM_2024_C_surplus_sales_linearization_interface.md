# CUMCM 2024 C Surplus-Sales Linearization Interface

| Field | Value |
|---|---|
| card_id | `CUMCM_2024_C_surplus_sales_linearization_interface` |
| source_material | official problem statement; official guidance; C038 official excellent paper |
| source_case | `02_knowledge_base/01_case_studies/CUMCM_2024_C_case_study.md` |
| evidence_source | official problem Q1; C038 OCR; Han and Tan guidance OCR |
| knowledge_type | model_interface |
| task_tags | `revenue_modeling; surplus_sales; model_interface; linearization` |
| model_tags | `min_linearization; piecewise_revenue; auxiliary_variable; binary_variable` |
| data_tags | `production_amount; expected_sales; normal_sales; surplus_amount; discount_price` |
| domain_tags | `agricultural_planning; production_sales` |
| recommended_views | `optimization_view; validation_view` |
| pipeline_position | between production calculation and profit objective |
| input_type | production quantity and expected sales quantity |
| output_type | revenue variables for waste and discount surplus cases |
| applicable_conditions | resource-allocation problems where output above demand has different value or disposal rules |
| unsuitable_conditions | problems where all production has the same fixed revenue or no capacity/demand cap exists |
| reusable_parts | Keep production, normal sales, surplus, waste, and discounted sales as explicit variables or equations. |
| non_reusable_parts | Exact 50 percent discount rate and crop-specific expected sales values. |
| transferability | high |
| risk_of_blind_imitation | high |
| recommended_combinations | `model-interface-auditor`; `optimization-modeling-expert`; `model-validity-auditor` |
| reproduction_suggestions | Verify revenue on a toy example where production is below, equal to, and above expected sales. |
