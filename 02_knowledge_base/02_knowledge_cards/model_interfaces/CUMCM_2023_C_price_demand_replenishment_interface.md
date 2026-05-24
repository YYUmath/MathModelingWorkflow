# CUMCM 2023 C Price-Demand-Replenishment Interface

| Field | Value |
|---|---|
| card_id | `CUMCM_2023_C_price_demand_replenishment_interface` |
| source_material | C228 official excellent paper; official guidance |
| source_case | `02_knowledge_base/01_case_studies/CUMCM_2023_C_case_study.md` |
| evidence_source | C228 OCR pages 17-22; official guidance OCR pages 9, 12, and 37-41 |
| knowledge_type | model_interface |
| task_tags | `model_interface; pricing_decision; replenishment_decision; profit_model` |
| model_tags | `price_elasticity; demand_function; cost_plus_pricing; loss_adjusted_profit` |
| data_tags | `sales_quantity; sales_price; wholesale_cost; loss_rate; replenishment_quantity` |
| domain_tags | `perishable_retail; inventory_pricing; demand_response` |
| recommended_views | `optimization_view; validation_view; prediction_view` |
| pipeline_position | between demand forecasting/analysis and replenishment-price optimization |
| input_type | predicted or modeled demand, price variables, wholesale cost, and loss rate |
| output_type | profit function and constraints connecting price, demand, replenishment, and loss |
| applicable_conditions | pricing changes are expected to affect demand and replenishment decisions |
| unsuitable_conditions | demand is fixed externally and price is not a decision variable |
| reusable_parts | Explicitly define how price changes demand, how demand relates to replenishment, and how loss rate affects revenue/cost. |
| non_reusable_parts | Any specific elasticity parameter or C228 regression result outside the 2023C dataset. |
| transferability | high |
| risk_of_blind_imitation | high |
| recommended_combinations | `model-interface-auditor`; `optimization-modeling-expert`; `model-validity-auditor` |
| reproduction_suggestions | Before optimization, write an input-output contract table for demand, price, cost, loss, replenishment, and profit. |
