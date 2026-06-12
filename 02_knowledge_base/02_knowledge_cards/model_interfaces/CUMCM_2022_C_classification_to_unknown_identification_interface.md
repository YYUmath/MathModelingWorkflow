---
card_id: CUMCM_2022_C_classification_to_unknown_identification_interface
source_case: CUMCM_2022_C_case_study
source_paper: C155 official excellent paper
evidence_source: official problem statement; CUMCM_2022_C_official_guidance_note; C155 OCR pages 18-25
knowledge_type: model_interface
task_tags: [classification, discriminant_analysis, unknown_sample_identification]
model_tags: [decision_tree, random_forest, classifier_interface]
data_tags: [known_samples, unknown_samples, component_matrix]
domain_tags: [archaeological_glass, chemical_composition]
recommended_views: [classification_modeling, model_interface_audit]
pipeline_position: trained_classifier_to_unknown_prediction
input_type: trained type-classification model and unknown sample matrix
output_type: predicted glass type labels with sensitivity evidence
transferability: high
risk_of_blind_imitation: medium-high
---

# Classification to Unknown Identification Interface

## 1. Source Position

- Source paper: C155 official excellent paper.
- Source case: `02_knowledge_base/01_case_studies/CUMCM_2022_C_case_study.md`.
- Evidence source: official problem statement, official guidance, C155 OCR.
- Corresponding subproblem: Q2 to Q3.
- Pipeline position: known-type classification model feeds unknown-sample identification.

## 2. Core Reusable Experience

Q3 should not start a new unrelated model. It should reuse the same preprocessing and a validated Q2 classification interface:

```text
known labeled samples
-> identical preprocessing
-> trained classifier
-> unknown samples with identical preprocessing
-> predicted labels and sensitivity check
```

## 3. Applicable Conditions

- Known labeled data and unknown samples share the same feature schema.
- Q2 or earlier stages produce a classifier or discriminant rule.
- Unknown identification is a required later deliverable.

## 4. Unsuitable Conditions

- Unknown samples have incompatible feature definitions or preprocessing.
- The classifier was trained on untransformed data while unknown samples are transformed differently.
- Classification performance is claimed only from training accuracy on small samples.

## 5. Input

- Valid known-sample feature matrix.
- Type labels.
- Unknown-sample feature matrix.
- Classifier and feature-selection record.

## 6. Output

- Predicted unknown-sample labels.
- Confidence or sensitivity statement.
- Optional cross-check using another method.

## 7. Method or Model Framework

```text
train preprocessing object
-> train classifier
-> evaluate with holdout/cross-validation where feasible
-> apply identical preprocessing to unknown samples
-> predict labels
-> perturb features or model choices to test sensitivity
```

## 8. Strengths

This interface keeps the paper coherent: unknown identification is a natural application of the classification rule rather than a disconnected model.

## 9. Reusable Parts

- Identical preprocessing requirement.
- Q2-to-Q3 model reuse.
- Cross-check or sensitivity validation.

## 10. Non-Reusable Parts

- C155's exact decision-tree threshold values.
- C155's exact unknown-sample labels without reproduction.
- Any perfect metric claim not validated on appropriate splits.

## 11. Transferability

High. This interface applies to many known-to-unknown identification problems.

## 12. Risk of Blind Imitation

Medium-high. Small datasets can produce overly simple rules and perfect metrics that do not generalize.

## 13. Recommended Views

- classification modeling
- model interface audit
- model validity audit

## 14. Suitable Previous and Next Modules

Previous modules:

- data preprocessing;
- supervised classification;
- feature selection.

Next modules:

- sensitivity analysis;
- result table;
- paper conclusion.

## 15. Reproduction Suggestions

Check that Sheet 2 and Sheet 3 undergo the same missing-value, normalization, transformation, and feature-selection steps. Then compare at least two classifiers or a classifier plus clustering cross-check.

## 16. Risks

- Data leakage from using unknown samples in feature selection.
- Different weathering status handling between training and unknown data.
- Unsupported confidence if the sample is near a decision boundary.
