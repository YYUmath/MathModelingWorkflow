---
name: pipeline-pattern-matcher
description: Match a mathematical modeling task graph with suitable full-problem modeling pipeline patterns, explaining how subproblems connect through data, model outputs, and conclusions.
---

# Pipeline Pattern Matcher

Use this skill after the task graph has been created.

## Goal

Design whole-problem modeling routes before selecting detailed models for each subproblem.

## Common pipeline types

Consider patterns such as:

1. Evaluation → prediction → optimization.
2. Data processing → clustering or classification → evaluation → decision.
3. Mechanism modeling → parameter estimation → simulation → optimization.
4. Network modeling → node importance → robustness analysis → optimization.
5. Prediction → scenario analysis → risk evaluation → strategy recommendation.

## Required output

1. Recommended main pipeline.
2. Conservative route.
3. Moderate innovation route.
4. High-risk high-reward route.
5. Subproblem-to-stage mapping.
6. Model interface table.
7. Risks of each route.
8. Routes that should not be used.

## Route comparison table

| Route | Pipeline | Strength | Risk | Implementation difficulty | Paper value | Recommendation |
|---|---|---|---|---|---|---|

## Rules

- Choose the overall structure before choosing detailed models.
- Every stage must serve the overall objective.
- Every stage should have clear input and output.
- Do not stack models only to make the paper look complex.
- If a pipeline has weak interfaces, say so explicitly.
