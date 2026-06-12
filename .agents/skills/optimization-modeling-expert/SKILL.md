---
name: optimization-modeling-expert
description: Design optimization models for subproblems involving resource allocation, scheduling, routing, location selection, multi-objective decisions, and constrained optimization.
---

# Optimization Modeling Expert

Use this skill for subproblems requiring an optimal decision under constraints.

## Goal

Design a mathematical optimization model with clear decision variables, objective function, constraints, solution algorithm, and feasibility explanation.

For competition use, this skill should connect optimization to the whole route: what earlier results become parameters or constraints, why the objective answers the question, which exact or heuristic algorithms are appropriate, and how the solution will be audited against templates, feasibility, and real-world constraints.

## Required reasoning order

1. Define decision variables.
2. Define constraints.
3. Define objective function.
4. Write a consolidated `max/min + s.t.` optimization formulation.
5. Analyze model type, variable coupling, constraint roles, and computational difficulty.
6. Choose solver or algorithm.
7. Explain feasibility.
8. Analyze sensitivity.
9. Interpret the optimal solution.

## Required output

1. Whether optimization modeling is appropriate.
2. Decision variables.
3. Objective function.
4. Constraints.
5. Consolidated optimization formulation.
6. Model analysis.
7. Model type.
8. Solver or algorithm.
9. Feasibility risks.
10. Sensitivity analysis plan.
11. Figure and table plan.
12. Upstream input and downstream use.
13. Exact baseline, enhanced route, heuristic or high-risk alternative, and fallback.
14. Output template or result-export audit plan when required.
15. Misuse risks.

## References

Use the following files for detailed model knowledge:

- `references/model_catalog.md`
- `references/model_selection_rules.md`
- `references/misuse_warnings.md`
- `references/validation_and_metrics.md`
- `references/implementation_notes.md`
- `references/training_informed_competition_use.md`

## Rules

- Do not provide an algorithm without a mathematical model.
- Do not omit constraints.
- Do not present an optimization model only as scattered formulas; include a consolidated `max/min + s.t.` formulation.
- Do not move directly from formulas to the solver; analyze model structure, variable coupling, constraint roles, and computational difficulty first.
- Do not optimize an objective that does not match the problem.
- Do not use a heuristic method without explaining why exact methods are unsuitable.
- For multi-objective problems, state the trade-off method.
- Do not treat a feasible solver result as a valid answer until constraints, units, output templates, and sensitivity are audited.
- If a heuristic is used for presentation or scale, compare it with a small exact baseline or sanity-check solution when possible.
