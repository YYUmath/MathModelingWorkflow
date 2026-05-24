# CUMCM 2023 C Item Selection Service-Level Optimization

| Field | Value |
|---|---|
| card_id | `CUMCM_2023_C_item_selection_service_level_optimization` |
| source_material | official guidance; C228 official excellent paper |
| source_case | `02_knowledge_base/01_case_studies/CUMCM_2023_C_case_study.md` |
| evidence_source | official guidance OCR pages 46-52; C228 OCR pages 24-27 and Appendix D |
| knowledge_type | model_module |
| task_tags | `item_selection; mixed_integer_decision; assortment_planning; service_level` |
| model_tags | `binary_selection; minimum_display_constraint; category_service_level; VIKOR_author_choice; NSGA_II_author_choice` |
| data_tags | `recent_available_items; item_sales; item_cost; item_loss_rate; category_demand` |
| domain_tags | `perishable_retail; assortment_optimization; vegetable_sales` |
| recommended_views | `optimization_view; evaluation_view; validation_view` |
| pipeline_position | item-level refinement after category-level planning |
| input_type | recent available item set, item demand/cost estimates, category targets, display constraints |
| output_type | selected item list, item replenishment quantities, item prices, and demand-satisfaction evidence |
| applicable_conditions | a category-level retail plan must be converted into a constrained item portfolio |
| unsuitable_conditions | all items must be stocked or item-level availability is not constrained |
| reusable_parts | Add a binary item-selection layer, enforce item-count and minimum-display constraints, and audit category demand satisfaction. |
| non_reusable_parts | C228's exact VIKOR weights, selected 40 pre-candidates, or NSGA-II settings without revalidation. |
| transferability | medium-high |
| risk_of_blind_imitation | high |
| recommended_combinations | `evaluation-modeling-expert`; `optimization-modeling-expert`; `model-interface-auditor` |
| reproduction_suggestions | Output both a selected-item table and a category-level service/demand satisfaction table. |
