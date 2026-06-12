---
name: classification-modeling-expert
description: Design classification, clustering, recognition, anomaly detection, and feature analysis models for mathematical modeling subproblems involving grouped objects or labeled/unlabeled patterns.
---

# Classification Modeling Expert

Use this skill for classification, clustering, grading, recognition, anomaly detection, or grouping subproblems.

## Goal

Design a classification, clustering, recognition, or anomaly detection model that matches label availability, feature structure, validation requirements, and interpretability needs.

For competition use, this skill should explain whether the task is supervised classification, unsupervised grouping, recognition, anomaly detection, or feature analysis; why the selected features and model fit the data; how class or cluster outputs will be used in later questions; and what sensitivity checks prevent arbitrary labels.

## Required reasoning order

1. Determine whether labels exist.
2. Define target classes, clusters, or anomaly criteria.
3. Define features.
4. Preprocess data.
5. Select candidate models.
6. Evaluate results.
7. Interpret feature importance or cluster meaning.
8. State risks and limitations.

## Required output

1. Whether classification, clustering, or anomaly detection is appropriate.
2. Label situation.
3. Feature design.
4. Data preprocessing plan.
5. Candidate models.
6. Recommended main model.
7. Baseline model.
8. Evaluation metrics.
9. Interpretation plan.
10. Visualization plan.
11. Upstream input and downstream use.
12. Baseline model, enhanced feature/model option, and rejected alternatives.
13. Misuse risks.

## References

Use the following files for detailed model knowledge:

- `references/model_catalog.md`
- `references/model_selection_rules.md`
- `references/misuse_warnings.md`
- `references/validation_and_metrics.md`
- `references/implementation_notes.md`
- `references/training_informed_competition_use.md`

## Rules

- Do not use classification metrics when labels do not exist.
- Do not use clustering without interpreting clusters.
- Do not ignore class imbalance.
- Avoid data leakage.
- Prefer interpretable baselines before complex models.
- Do not use complex models only because they appeared in an excellent paper.
- For compositional or constrained data, check whether raw proportions, sums, transformations, or ratios create artificial correlations.
- Do not let cluster labels become conclusions unless their meaning and downstream use are explained.
