---
card_id: CUMCM_2025_C_statistical_object_before_algorithm
source_case: CUMCM_2025_C_C023; CUMCM_2025_C_C132
source_paper: official display papers C023 and C132
evidence_source: 2025 C official lecture pages 49--52; paper body structure
knowledge_type: writing_pattern
task_tags: data_analysis; model_explanation; algorithm_writing; decision_writing
model_tags: mixed_effects; ordered_grouping; survival_analysis; classification
data_tags: repeated_measure; attainment_probability; ordered_BMI; abnormality_label
domain_tags: general_data_problem
recommended_views: writing_view; validation_view
pipeline_position: problem analysis and model establishment
input_type: real task, observation structure, variables and candidate algorithms
output_type: mathematical-object-first body exposition
transferability: high
risk_of_blind_imitation: low
---

# Statistical Object Before Algorithm

For data questions, formal body prose should first state what is being estimated or decided, then explain the model family and algorithm:

```text
real object and observation unit
-> relation/probability/risk/decision rule
-> assumptions and variables
-> mathematical formulation
-> estimation/search algorithm
-> common-contract comparison
-> result interpretation and boundary
```

Do not write `使用 XGBoost/LSTM/遗传算法进行建模` as the logical starting point. The official 2025 C lecture shows why method-first writing can hide a mismatch between nonlinear association, ordered grouping, clinical decision rules and ordinary prediction/classification.

The rule does not prohibit machine learning. It requires the paper to establish the problem-specific object, validation unit, comparison contract and decision meaning before claiming algorithmic value.

