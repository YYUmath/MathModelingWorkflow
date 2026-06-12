---
card_id: CUMCM_2022_C_weathering_restoration_distribution_matching
source_case: CUMCM_2022_C_case_study
source_paper: C155 official excellent paper and official C guidance
evidence_source: CUMCM_2022_C_official_guidance_note; C155 OCR pages 11-18
knowledge_type: model_module
task_tags: [prediction, weathering_restoration, distribution_matching]
model_tags: [CLR_transform, regression, clustering, distribution_matching]
data_tags: [weathered_samples, unweathered_samples, component_percentages]
domain_tags: [archaeological_glass, chemical_weathering]
recommended_views: [prediction_modeling, model_validity_audit]
pipeline_position: weathering_effect_to_pre_weathering_estimate
input_type: unpaired weathered and unweathered composition samples
output_type: predicted pre-weathering composition
transferability: medium-high
risk_of_blind_imitation: high
---

# Weathering Restoration by Distribution Matching

## 1. Source Position

- Source paper: C155 official excellent paper and official C guidance.
- Source case: `02_knowledge_base/01_case_studies/CUMCM_2022_C_case_study.md`.
- Corresponding subproblem: Q1 pre-weathering composition prediction.
- Pipeline position: weathering effect analysis to restoration estimate.

## 2. Core Reusable Experience

When pre-weathering and post-weathering measurements are not paired, restoration is not ordinary supervised prediction. It is a distribution-matching or population-shift estimate under strong assumptions.

## 3. Applicable Conditions

- Weathered and unweathered populations exist.
- No one-to-one pre/post sample pairs exist.
- The problem asks for a plausible pre-weathering estimate, not a physically measured truth.
- A transformation can keep composition constraints valid.

## 4. Unsuitable Conditions

- Paired longitudinal samples are available, in which case paired modeling should be used.
- Weathering stages cannot be justified.
- The sample size is too small for stage-specific regression but the paper overclaims precision.

## 5. Input

- Weathered sample compositions.
- Unweathered sample compositions.
- Type labels or grouping variables.
- Composition-aware transformed data.

## 6. Output

- Estimated pre-weathering composition.
- Assumption statement.
- Sensitivity or plausibility check.

## 7. Method or Model Framework

```text
split by type
-> transform composition data
-> compare weathered and unweathered populations
-> estimate distribution shift or weathering-stage trend
-> apply inverse transform
-> check component sums and similarity to unweathered population
```

## 8. Strengths

This framing honestly preserves the evidence limitation: the model estimates what the original composition could have been, not what it definitely was.

## 9. Reusable Parts

- Unpaired-data warning.
- Distribution-shift framing.
- Inverse-transform and component-sum check.
- Validation by comparing predictions with unweathered population.

## 10. Non-Reusable Parts

- C155's exact weathering-stage labels.
- C155's regression equations.
- C155's predicted composition values.

## 11. Transferability

Medium-high. Useful for degradation, weathering, aging, loss, or contamination problems when only population-level before/after groups exist.

## 12. Risk of Blind Imitation

High. Treating unpaired weathered/unweathered groups as paired training samples can create unsupported precision.

## 13. Recommended Views

- prediction modeling
- model validity audit
- uncertainty explanation

## 14. Suitable Previous and Next Modules

Previous modules:

- compositional preprocessing;
- weathering relation analysis.

Next modules:

- classifier training or validation;
- sensitivity analysis;
- paper limitation statement.

## 15. Reproduction Suggestions

Test at least two simple baselines: transformed-space mean shift and the chosen trend/stage model. Report whether both produce similar type-level conclusions.

## 16. Risks

- Assumption risk: weathering effects may differ by artifact or burial environment.
- Numerical risk: inverse transform can hide large uncertainty.
- Writing risk: presenting restored values as measured facts.
