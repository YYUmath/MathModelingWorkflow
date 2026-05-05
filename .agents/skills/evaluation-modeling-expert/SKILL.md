---
name: evaluation-modeling-expert
description: Design evaluation models for subproblems involving indicator systems, weighting, scoring, ranking, grading, scheme selection, and robustness analysis.
---

# Evaluation Modeling Expert

Use this skill for evaluation, ranking, scoring, grading, indicator-system construction, or scheme-selection subproblems.

## Goal

Design a mathematically justified evaluation model that matches the evaluation objective, data structure, and real-world meaning of indicators.

## Required reasoning order

1. Define the evaluation object.
2. Define the evaluation objective.
3. Build the indicator system.
4. Identify indicator direction.
5. Preprocess the data.
6. Choose the weighting method.
7. Choose the evaluation model.
8. Interpret the result.
9. Perform sensitivity or robustness analysis.

## Required output

1. Whether evaluation modeling is appropriate.
2. Evaluation object and objective.
3. Indicator system.
4. Data preprocessing plan.
5. Weighting method and justification.
6. Evaluation model and formulas.
7. Result interpretation plan.
8. Robustness analysis plan.
9. Figure and table plan.
10. Misuse risks.

## References

Use the following files for detailed model knowledge:

- `references/model_catalog.md`
- `references/model_selection_rules.md`
- `references/misuse_warnings.md`
- `references/validation_and_metrics.md`
- `references/implementation_notes.md`

## Rules

- Do not build indicators without real-world meaning.
- Do not use weights without explaining their source.
- Do not give rankings without explaining reasons.
- Do not treat correlation or ranking as causality.
- Prefer clear, explainable models unless the problem requires otherwise.
