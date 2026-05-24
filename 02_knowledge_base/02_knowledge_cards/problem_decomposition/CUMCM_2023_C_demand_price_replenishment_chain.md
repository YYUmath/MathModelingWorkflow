# CUMCM 2023 C Demand-Price-Replenishment Chain

| Field | Value |
|---|---|
| card_id | `CUMCM_2023_C_demand_price_replenishment_chain` |
| source_material | C228 official excellent paper; official guidance |
| source_case | `02_knowledge_base/01_case_studies/CUMCM_2023_C_case_study.md` |
| evidence_source | official problem statement; C228 OCR pages 1, 7-29; official guidance OCR pages 8-12 |
| knowledge_type | problem_decomposition |
| task_tags | `multi_stage_modeling; retail_decision; demand_analysis; pricing_replenishment` |
| model_tags | `demand_elasticity; profit_model; item_selection; decision_chain` |
| data_tags | `sales_detail; wholesale_price; loss_rate; category_mapping; discount_return_flags` |
| domain_tags | `perishable_retail; vegetable_sales; inventory_pricing` |
| recommended_views | `optimization_view; prediction_view; writing_view` |
| pipeline_position | whole-problem decomposition before model selection |
| input_type | official transaction, cost, category, and loss-rate attachments |
| output_type | subproblem chain linking sales analysis, category decision, item decision, and data suggestions |
| applicable_conditions | perishable retail or inventory-pricing problems where demand, price, and replenishment interact |
| unsuitable_conditions | pure forecasting tasks where no price or replenishment decision is required |
| reusable_parts | Decompose the problem into demand structure, price-demand interface, category-level decision, item-level decision, and missing-data diagnosis. |
| non_reusable_parts | 2023C's exact vegetable categories, dates, and constraints outside the original problem. |
| transferability | high |
| risk_of_blind_imitation | medium-high |
| recommended_combinations | `task-graph-classifier`; `domain-knowledge-analyst`; `modeling-idea-analyzer`; `pipeline-pattern-matcher` |
| reproduction_suggestions | Build a table showing how every subproblem output is consumed by the next subproblem. |
