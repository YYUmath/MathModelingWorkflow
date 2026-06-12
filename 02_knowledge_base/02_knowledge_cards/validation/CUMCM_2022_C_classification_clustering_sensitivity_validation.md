---
card_id: CUMCM_2022_C_classification_clustering_sensitivity_validation
source_case: CUMCM_2022_C_case_study
source_paper: C155 official excellent paper and official C guidance
evidence_source: CUMCM_2022_C_official_guidance_note; C155 OCR pages 23-25
knowledge_type: validation_pattern
task_tags: [classification, clustering, sensitivity_analysis, stability_check]
model_tags: [decision_tree, random_forest, k_means, perturbation_test]
data_tags: [component_features, unknown_samples, cluster_labels]
domain_tags: [archaeological_glass, chemical_composition]
recommended_views: [model_feasibility_testing, model_validity_audit]
pipeline_position: post_classification_and_clustering_validation
input_type: classification and clustering outputs
output_type: stability and sensitivity evidence
transferability: high
risk_of_blind_imitation: medium
---

# Classification and Clustering Sensitivity Validation

## 1. Source Position

- Source paper: C155 official excellent paper and official C guidance.
- Source case: `02_knowledge_base/01_case_studies/CUMCM_2022_C_case_study.md`.
- Corresponding subproblem: Q2 and Q3.
- Pipeline position: validation after classification and subclass clustering.

## 2. Core Reusable Experience

Classification and clustering conclusions should be checked for stability under feature selection, perturbation, and model choice. This is especially important for small compositional datasets.

## 3. Applicable Conditions

- The task requires classifier performance, subclass rationality, or unknown-sample sensitivity.
- Sample size is small.
- Feature choice affects distances or decision boundaries.

## 4. Unsuitable Conditions

- The model is purely descriptive and no classification or clustering decision is made.
- A rigorous external test set is already available and enough for the claim.

## 5. Input

- Classifier predictions and metrics.
- Cluster labels and selected variables.
- Unknown-sample predictions.

## 6. Output

- Perturbation results.
- Alternative-feature or alternative-model comparison.
- Decision-boundary margin or near-boundary warning.
- Stability conclusion with limitations.

## 7. Validation Checklist

| Check | Purpose |
|---|---|
| Same preprocessing across train/test/unknown | Prevents inconsistent features. |
| Holdout or cross-validation where feasible | Prevents overclaiming training accuracy. |
| Feature-set perturbation | Tests variable-selection sensitivity. |
| Numeric perturbation | Tests robustness to measurement error. |
| Cluster-count comparison | Tests subclass stability. |
| Boundary distance or margin | Identifies fragile unknown-sample labels. |

## 8. Strengths

This pattern turns "model performs well" into testable evidence and supports honest limitations.

## 9. Reusable Parts

- Sensitivity table.
- Cluster-count metric comparison.
- Unknown-sample boundary-margin check.
- Alternative model cross-check.

## 10. Non-Reusable Parts

- C155's exact perturbation ranges.
- C155's reported perfect metrics.
- Any unknown labels not reproduced from code.

## 11. Transferability

High. Useful for most competition problems with classification, clustering, or discriminant analysis.

## 12. Risk of Blind Imitation

Medium. The validation pattern is general, but the perturbation range and metrics must match the measurement context.

## 13. Recommended Views

- model feasibility testing
- model validity audit
- visualization

## 14. Suitable Previous and Next Modules

Previous modules:

- classifier or clustering model;
- unknown-sample prediction.

Next modules:

- result table;
- final audit;
- paper conclusion.

## 15. Reproduction Suggestions

For C-like data, run perturbations on transformed feature values or original percentages with re-normalization. Report whether labels, cluster counts, and key conclusions change.

## 16. Risks

- Small samples can make all metrics noisy.
- Random perturbations need fixed seeds and repeated runs.
- Perfect scores should be treated with skepticism unless independently validated.
