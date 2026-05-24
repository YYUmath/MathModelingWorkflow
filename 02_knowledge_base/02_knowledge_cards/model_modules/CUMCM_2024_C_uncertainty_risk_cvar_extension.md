# CUMCM 2024 C Uncertainty Risk CVaR Extension

| Field | Value |
|---|---|
| card_id | `CUMCM_2024_C_uncertainty_risk_cvar_extension` |
| source_material | official problem statement; C038 official excellent paper; official guidance |
| source_case | `02_knowledge_base/01_case_studies/CUMCM_2024_C_case_study.md` |
| evidence_source | official problem Q2-Q3; C038 OCR pages 30+; Han guidance OCR |
| knowledge_type | model_module |
| task_tags | `uncertainty_modeling; risk_control; scenario_analysis; robust_decision` |
| model_tags | `CVaR; stochastic_programming; scenario_sampling; risk_penalty; correlation_extension` |
| data_tags | `sales_growth; yield_variation; cost_growth; price_variation; scenario_table` |
| domain_tags | `agricultural_planning; uncertain_market` |
| recommended_views | `optimization_view; validation_view` |
| pipeline_position | Q2/Q3 extension after deterministic base model |
| input_type | base deterministic model and uncertainty ranges |
| output_type | risk-aware planting plan and comparison table |
| applicable_conditions | planning tasks where official requirements specify parameter uncertainty or correlated changes |
| unsuitable_conditions | deterministic tasks where uncertainty is not required and no scenario evidence is available |
| reusable_parts | Reuse the deterministic decision variables and constraints, then add scenario parameters and a risk-aware objective or comparison. |
| non_reusable_parts | Exact CVaR confidence level, random distribution assumptions, and C038 profit values. |
| transferability | medium-high |
| risk_of_blind_imitation | medium-high |
| recommended_combinations | `optimization-modeling-expert`; `simulation-modeling-expert`; `model-validity-auditor` |
| reproduction_suggestions | Report random seed, scenario ranges, and before/after plan changes; do not claim robustness without sensitivity evidence. |
