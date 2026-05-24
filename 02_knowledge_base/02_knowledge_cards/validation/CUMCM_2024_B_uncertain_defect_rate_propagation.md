# CUMCM 2024 B Uncertain Defect-Rate Propagation

| Field | Value |
|---|---|
| card_id | `CUMCM_2024_B_uncertain_defect_rate_propagation` |
| source_material | official problem statement; B159 official excellent paper; official guidance |
| source_case | `02_knowledge_base/01_case_studies/CUMCM_2024_B_case_study.md` |
| evidence_source | official guidance pages 61-64; B159 OCR pages 18-22 |
| knowledge_type | validation_pattern |
| task_tags | `uncertainty_propagation; robustness; sampled_parameter; decision_stability` |
| model_tags | `confidence_interval; worst_case_bound; beta_posterior; sensitivity_analysis` |
| data_tags | `sampled_defect_rate; posterior_distribution; confidence_level; decision_table` |
| domain_tags | `manufacturing_quality_control; statistical_decision` |
| recommended_views | `validation_view; optimization_view` |
| pipeline_position | Q4-style rerun after deterministic decision models |
| input_type | deterministic strategy model and uncertain defect-rate representation |
| output_type | decision-change table or robust strategy |
| applicable_conditions | later decisions depend on rates estimated from samples |
| unsuitable_conditions | defect rates are directly observed without sampling uncertainty or no decision uses them |
| reusable_parts | Rerun downstream decision logic under interval, worst-case, or posterior parameter assumptions. |
| non_reusable_parts | The exact 90% worst-case values or paper-specific posterior values. |
| transferability | high |
| risk_of_blind_imitation | medium-high |
| recommended_combinations | `model-feasibility-tester`; `model-validity-auditor`; `visualization-designer` |
| reproduction_suggestions | Compare selected decisions under point estimates and uncertainty-adjusted parameters. |
