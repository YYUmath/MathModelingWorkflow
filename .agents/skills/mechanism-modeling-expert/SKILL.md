---
name: mechanism-modeling-expert
description: Design mechanism-based mathematical models for subproblems involving differential equations, difference equations, conservation laws, dynamic systems, causal mechanisms, and parameter estimation.
---

# Mechanism Modeling Expert

Use this skill when the problem has an interpretable real-world mechanism, dynamic process, physical law, ecological process, biological process, economic mechanism, or system evolution.

## Goal

Design a mechanism-based model that explains system behavior through variables, parameters, assumptions, equations, and validation.

For competition use, this skill should turn domain mechanisms into equations only when the mechanism changes model validity, constraints, prediction, optimization, or explanation. It should compare the mechanism model with simpler empirical alternatives and state how its parameters or outputs support later questions.

## Required reasoning order

1. Identify the real-world mechanism.
2. Define state variables.
3. Define parameters.
4. State assumptions.
5. Establish equations.
6. Estimate or calibrate parameters.
7. Solve or simulate the model.
8. Validate model behavior.

## Required output

1. Whether mechanism modeling is appropriate.
2. State variables.
3. Parameters.
4. Assumptions.
5. Model equations.
6. Parameter estimation plan.
7. Numerical solution plan.
8. Validation plan.
9. Upstream input and downstream use.
10. Baseline empirical option, mechanism-enhanced option, and rejected alternatives.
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

- Do not invent mechanisms without domain support.
- Explain each equation term.
- Check dimensions or units when possible.
- Do not overclaim causality without support.
- State clearly which parts are assumptions.
- Do not add differential equations, conservation laws, or dynamic systems unless their terms can be explained and checked.
- Validate mechanism behavior with units, limiting cases, sensitivity, or comparison against observed/professional expectations when possible.
