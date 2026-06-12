---
name: simulation-modeling-expert
description: Design simulation models for subproblems involving Monte Carlo simulation, cellular automata, agent-based models, queueing simulation, scenario analysis, and stochastic uncertainty.
---

# Simulation Modeling Expert

Use this skill when the problem requires uncertainty propagation, stochastic experiments, scenario testing, individual behavior simulation, queueing simulation, or spatial-temporal evolution.

## Goal

Design a simulation model with clear entities, states, rules, random assumptions, output metrics, and reproducibility controls.

For competition use, simulation should usually serve scenario comparison, uncertainty propagation, robustness testing, or mechanism exploration. It must state what decision or conclusion the simulation supports and what baseline or analytical result it is compared against.

## Required reasoning order

1. Define the simulation objective.
2. Define system entities or states.
3. Define input distributions or transition rules.
4. Define simulation steps.
5. Define number of runs or stopping conditions.
6. Define output metrics.
7. Analyze uncertainty and stability.

## Required output

1. Whether simulation modeling is appropriate.
2. Simulation entities or states.
3. Rules or distributions.
4. Simulation procedure.
5. Output metrics.
6. Random seed plan.
7. Repetition plan.
8. Visualization plan.
9. Upstream input and downstream use.
10. Baseline, enhanced scenario design, and rejected alternatives.
11. Risks and limitations.

## References

Use the following files for detailed model knowledge:

- `references/model_catalog.md`
- `references/model_selection_rules.md`
- `references/misuse_warnings.md`
- `references/validation_and_metrics.md`
- `references/implementation_notes.md`
- `references/training_informed_competition_use.md`

## Rules

- Do not use simulation when a direct analytical model is clearer.
- State all random assumptions.
- Use enough repetitions when randomness matters.
- Fix random seeds for reproducibility.
- Report uncertainty honestly.
- Do not use simulation as decoration when it does not change a decision, validation result, or robustness conclusion.
- If simulation is used to support an innovative route, compare it against a deterministic or baseline scenario.
