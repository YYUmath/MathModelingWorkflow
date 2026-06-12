---
name: prediction-modeling-expert
description: Design prediction models for subproblems involving time series, regression, trend forecasting, risk forecasting, forecast evaluation, and uncertainty explanation.
---

# Prediction Modeling Expert

Use this skill for forecasting, trend prediction, regression prediction, risk prediction, or future scenario estimation.

## Goal

Design a prediction model that matches the data structure, prediction target, time scale, uncertainty, and interpretability requirements.

For competition use, this skill should separate baseline forecasting, moderate enhancement, and high-risk models; explain why each candidate fits the data scale and target; and state how predictions feed later optimization, evaluation, simulation, or final recommendations.

## Required reasoning order

1. Analyze the data structure.
2. Identify the prediction target.
3. Identify explanatory variables.
4. Design validation or train-test split.
5. Select candidate models.
6. Train and compare models.
7. Evaluate prediction error.
8. Explain uncertainty and limitations.

## Required output

1. Whether prediction modeling is appropriate.
2. Data structure analysis.
3. Prediction target.
4. Feature engineering plan.
5. Candidate models.
6. Recommended main model.
7. Baseline model.
8. Evaluation metrics.
9. Prediction uncertainty.
10. Figure and table plan.
11. Upstream input and downstream use.
12. Baseline model, enhanced option, and rejected alternatives.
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

- Do not use future information in training.
- Do not skip validation.
- Do not report forecasts without error metrics.
- Do not use complex models unless data scale and problem structure justify them.
- Clearly distinguish interpolation, extrapolation, regression, and scenario estimation.
- Do not use forecast results in later decisions without recording uncertainty, error range, or scenario assumptions.
- A complex predictor is not an innovation unless it improves task fit, robustness, decision value, or evidence clarity over a baseline.
