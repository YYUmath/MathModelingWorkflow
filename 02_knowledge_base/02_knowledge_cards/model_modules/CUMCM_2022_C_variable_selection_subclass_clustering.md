---
card_id: CUMCM_2022_C_variable_selection_subclass_clustering
source_case: CUMCM_2022_C_case_study
source_paper: C155 official excellent paper and official C guidance
evidence_source: CUMCM_2022_C_official_guidance_note; C155 OCR pages 20-24
knowledge_type: model_module
task_tags: [clustering, subclassification, variable_selection]
model_tags: [R_type_clustering, Q_type_clustering, k_means, silhouette_score]
data_tags: [component_features, transformed_composition, subclass_labels]
domain_tags: [archaeological_glass, chemical_composition]
recommended_views: [classification_modeling, model_feasibility_testing]
pipeline_position: feature_selection_to_subclassification
input_type: transformed component matrix by glass type
output_type: subclass clustering with selected variables and stability evidence
transferability: high
risk_of_blind_imitation: medium-high
---

# Variable Selection Before Subclass Clustering

## 1. Source Position

- Source paper: C155 official excellent paper and official C guidance.
- Source case: `02_knowledge_base/01_case_studies/CUMCM_2022_C_case_study.md`.
- Corresponding subproblem: Q2 subclassification.
- Pipeline position: variable selection to unsupervised subclass clustering.

## 2. Core Reusable Experience

Subclass clustering should not blindly use all variables. In compositional or high-correlation data, variable selection changes distance calculations and therefore changes clustering results.

## 3. Applicable Conditions

- The task asks for subclasses or grouping within known categories.
- Candidate variables are correlated or composition-constrained.
- The clustering distance is sensitive to feature choice.

## 4. Unsuitable Conditions

- The problem has no need for interpretable subclasses.
- Sample size is too small to support many clusters.
- Variable selection uses class labels in a way that makes unsupervised claims misleading.

## 5. Input

- Transformed component matrix.
- Glass type or subgroup filter.
- Candidate feature-selection method.

## 6. Output

- Selected variable set.
- Subclass labels.
- Cluster-quality metrics or stability evidence.
- Interpretation of subclass features.

## 7. Method or Model Framework

```text
split by glass type or weathering group
-> select variables by variance, importance, loading, or variable clustering
-> run clustering over candidate cluster counts
-> choose cluster count with metric and interpretability
-> test stability under perturbation or variable changes
```

## 8. Strengths

This module gives subclassification a defensible basis instead of an arbitrary clustering plot.

## 9. Reusable Parts

- Feature-selection-before-clustering rule.
- Cluster-number metric such as silhouette or CH score.
- Stability check under feature or data perturbation.

## 10. Non-Reusable Parts

- C155's exact R-type clustering groups.
- C155's exact subclass labels.
- The assumption that three representative variables are always enough.

## 11. Transferability

High. This applies to chemical, ecological, market segmentation, and any clustering task with correlated features.

## 12. Risk of Blind Imitation

Medium-high. Clustering outputs are easy to overinterpret when variable selection and cluster-number choice are not audited.

## 13. Recommended Views

- classification and clustering modeling
- model feasibility testing
- visualization

## 14. Suitable Previous and Next Modules

Previous modules:

- compositional preprocessing;
- type classification.

Next modules:

- subclass interpretation;
- sensitivity analysis;
- paper figure/table plan.

## 15. Reproduction Suggestions

Run clustering with at least two feature sets and two cluster counts. Report whether core subclass conclusions remain stable.

## 16. Risks

- Small sample size makes cluster metrics unstable.
- PCA components are not the same as selected original variables unless loadings are interpreted.
- Supervised variable importance can leak type labels into subclass claims.
