---
name: optimization-modeling-expert
description: Design optimization models for subproblems involving resource allocation, scheduling, routing, location selection, multi-objective decisions, and constrained optimization.
---

# Optimization Modeling Expert

Use this skill for subproblems requiring an optimal decision under constraints.

## Goal

Design a mathematical optimization model with clear decision variables, objective function, constraints, solution algorithm, and feasibility explanation.

## Required reasoning order

1. Define decision variables.
2. Define objective function.
3. Define constraints.
4. Identify model type.
5. Choose solver or algorithm.
6. Explain feasibility.
7. Analyze sensitivity.
8. Interpret the optimal solution.

## Required output

1. Whether optimization modeling is appropriate.
2. Decision variables.
3. Objective function.
4. Constraints.
5. Model type.
6. Solver or algorithm.
7. Feasibility risks.
8. Sensitivity analysis plan.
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

- Do not provide an algorithm without a mathematical model.
- Do not omit constraints.
- Do not optimize an objective that does not match the problem.
- Do not use a heuristic method without explaining why exact methods are unsuitable.
- For multi-objective problems, state the trade-off method.
