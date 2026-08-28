# CUMCM 2025 C Decision Rule Is Not Ordinary Classification

| Field | Value |
|---|---|
| card_id | `CUMCM_2025_C_decision_rule_not_ordinary_classification` |
| source_material | official 2025 C lecture; official problem statement; C023/C132 official display papers |
| source_case | `CUMCM_2025_C_C023`; `CUMCM_2025_C_C132` |
| evidence_source | lecture page 51; official Q4 wording; paper Q4 structures |
| knowledge_type | pitfall |
| task_tags | `classification_misuse; decision_rule; small_sample; imbalanced_data; clinical_screening` |
| model_tags | `XGBoost; logistic_regression; LightGBM; threshold_rule; calibration` |
| data_tags | `abnormality_label; repeated_test; quality_indicator; class_imbalance` |
| domain_tags | `clinical_screening; general_risk_decision` |
| recommended_views | `classification_view; validation_view; writing_view` |
| pipeline_position | route selection, result audit and paper writing |
| input_type | labeled data and a task asking for a usable abnormality/risk decision |
| output_type | rejection/repair criteria for accuracy-only classification routes |
| applicable_conditions | the requested output is a threshold, zone, action, screening rule or risk decision |
| unsuitable_conditions | the official task truly asks only for predictive labeling under a fixed loss function |
| reusable_parts | Define action regions, error costs, calibration, uncertainty/retest handling and subject-level validation; report class-aware evidence and an executable rule. |
| non_reusable_parts | treating any one C023/C132 rule, threshold or algorithm as universal. |
| transferability | high |
| risk_of_blind_imitation | medium |
| recommended_combinations | `classification-modeling-expert`; `model-validity-auditor`; `chinese-paper-writer` |
| reproduction_suggestions | Compare the proposed decision rule with an interpretable baseline under grouped validation; report confusion by class, calibration and abstention/retest behavior where applicable. |

## Failure signal

The route reports only a classifier name and accuracy, while the paper never specifies what constitutes negative, uncertain/retest and positive action, how measurement quality changes the rule, or how false-negative/false-positive risk is handled.
