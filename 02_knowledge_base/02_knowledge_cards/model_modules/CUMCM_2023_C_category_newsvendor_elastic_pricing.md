# CUMCM 2023 C Category Newsvendor Elastic Pricing

| Field | Value |
|---|---|
| card_id | `CUMCM_2023_C_category_newsvendor_elastic_pricing` |
| source_material | official guidance; C228 official excellent paper |
| source_case | `02_knowledge_base/01_case_studies/CUMCM_2023_C_case_study.md` |
| evidence_source | official guidance OCR pages 36-45; C228 OCR pages 17-23 |
| knowledge_type | model_module |
| task_tags | `category_planning; pricing_replenishment; constrained_optimization; profit_maximization` |
| model_tags | `newsvendor_model; price_elastic_demand; cost_prediction; simulated_annealing; PSO_author_choice` |
| data_tags | `daily_category_sales; average_wholesale_cost; category_loss_rate; weekday_weekend` |
| domain_tags | `perishable_retail; vegetable_category_planning` |
| recommended_views | `optimization_view; prediction_view` |
| pipeline_position | category-level decision after demand structure analysis |
| input_type | category demand distribution or forecast, price-demand relation, predicted cost, loss rate |
| output_type | one-week category-level price and replenishment table |
| applicable_conditions | category-level perishable goods require daily replenishment and price decisions under uncertain demand |
| unsuitable_conditions | item-level availability or display constraints dominate and category aggregation would hide feasibility |
| reusable_parts | Combine demand distribution/forecast, price elasticity, cost, and loss into an explicit profit objective before selecting an optimizer. |
| non_reusable_parts | The specific choice of Prophet, LSTM, simulated annealing, or PSO without dataset-specific validation. |
| transferability | medium-high |
| risk_of_blind_imitation | medium-high |
| recommended_combinations | `prediction-modeling-expert`; `optimization-modeling-expert`; `model-feasibility-tester` |
| reproduction_suggestions | Compare at least one interpretable baseline against any neural or heuristic optimizer route. |
