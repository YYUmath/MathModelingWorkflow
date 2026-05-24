# CUMCM 2023 C Retail Transaction Daily Panel

| Field | Value |
|---|---|
| card_id | `CUMCM_2023_C_retail_transaction_daily_panel` |
| source_material | C228 official excellent paper; official guidance; official attachments |
| source_case | `02_knowledge_base/01_case_studies/CUMCM_2023_C_case_study.md` |
| evidence_source | official attachment schemas; C228 OCR pages 5-7; official guidance OCR pages 13-20 |
| knowledge_type | data_processing |
| task_tags | `data_cleaning; daily_aggregation; retail_panel; preprocessing` |
| model_tags | `natural_join; time_series_panel; abnormal_value_filter; discount_return_handling` |
| data_tags | `sales_detail; item_category_map; wholesale_price; loss_rate; daily_panel` |
| domain_tags | `perishable_retail; vegetable_sales; transaction_data` |
| recommended_views | `prediction_view; validation_view` |
| pipeline_position | before demand analysis and optimization |
| input_type | raw sales transaction rows, wholesale prices, category map, and loss rates |
| output_type | daily category/item panel with clean sales, price, cost, discount, return, and loss fields |
| applicable_conditions | high-frequency transaction data must support daily decision models |
| unsuitable_conditions | cases where only aggregate official totals exist and item-level records are unavailable |
| reusable_parts | Join official attachments, handle returns/discounts explicitly, aggregate to daily panels, and record abnormal-price filtering rules. |
| non_reusable_parts | C228's exact deletion thresholds and item-continuity thresholds without rechecking the new dataset. |
| transferability | high |
| risk_of_blind_imitation | medium |
| recommended_combinations | `code-reproduction-orchestrator`; `model-feasibility-tester`; `model-validity-auditor` |
| reproduction_suggestions | Save a schema report and row-count audit before and after cleaning. |
