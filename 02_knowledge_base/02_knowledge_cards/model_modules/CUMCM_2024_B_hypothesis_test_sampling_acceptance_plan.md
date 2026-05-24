# CUMCM 2024 B Hypothesis-Test Sampling Acceptance Plan

| Field | Value |
|---|---|
| card_id | `CUMCM_2024_B_hypothesis_test_sampling_acceptance_plan` |
| source_material | official problem statement; B159 official excellent paper; official guidance |
| source_case | `02_knowledge_base/01_case_studies/CUMCM_2024_B_case_study.md` |
| evidence_source | official guidance pages on Q1; B159 OCR pages 4-7 |
| knowledge_type | model_module |
| task_tags | `sampling_inspection; statistical_decision; confidence_level; validation` |
| model_tags | `one_sided_test; binomial_distribution; OC_curve; DQL; AQL; power_function` |
| data_tags | `sample_size; defective_count; nominal_defect_rate; alpha_beta_risk` |
| domain_tags | `quality_control; supplier_acceptance` |
| recommended_views | `validation_view; optimization_view` |
| pipeline_position | sampling rule before production decision model |
| input_type | nominal defect rate, confidence requirements, allowed risks, observed defective count |
| output_type | accept/reject rule with sample size and defective-count threshold |
| applicable_conditions | batch acceptance problems with binary defective/qualified samples |
| unsuitable_conditions | continuous quality variables without binary acceptance threshold; cases with no sample observations |
| reusable_parts | Use `(n, L)` or equivalent threshold logic and explain risk through binomial/OC calculations. |
| non_reusable_parts | B159's subjective weight settings and its exact sample size result. |
| transferability | high |
| risk_of_blind_imitation | high |
| recommended_combinations | `model-validity-auditor`; `code-reproduction-orchestrator` |
| reproduction_suggestions | Produce a small table of sample size, defective count, decision, and risk probability. |
