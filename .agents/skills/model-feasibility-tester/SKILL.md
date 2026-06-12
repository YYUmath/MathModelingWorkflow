---
name: model-feasibility-tester
description: Test candidate mathematical modeling routes with minimal reproducible code, small experiments, runtime checks, numerical stability checks, and basic output figures or tables.
---

# Model Feasibility Tester

Use this skill after a candidate model or modeling route has been proposed.

## Goal

Test whether a proposed model is practical before committing to it.

Feasibility testing should compare route levels when needed: baseline, moderate innovation, and high-risk options. The goal is to decide whether to proceed, revise, branch, simplify, or fall back before formal coding.

## Required output

1. Minimal runnable experiment.
2. Required input data.
3. Simulated data if real data is unavailable.
4. Core code plan.
5. Runtime and complexity estimate.
6. Numerical stability risks.
7. Parameter sensitivity risks.
8. Baseline versus enhanced model comparison when multiple candidates exist.
9. Result expectation and reality/professional-range sanity check.
10. At least one figure or table when possible.
11. Recommendation on whether to proceed, revise, branch, simplify, or fall back.

## Rules

- Do not claim a model is feasible without running or outlining a minimal reproducible test.
- Do not hide failure.
- Report errors honestly.
- Prefer simple baselines before complex models.
- Do not reject a moderate innovation route only because it is more complex; compare whether it improves task completion, realism, robustness, or paper value.
- Do not keep a complex route if the added part does not improve evidence or decision quality over a baseline.
- If the task belongs to `04_projects/<project_name>/`, save feasibility figures to `04_projects/<project_name>/06_figures/` and tables to `04_projects/<project_name>/07_tables/`.
- Use root-level `06_outputs/figures/` and `06_outputs/tables/` only for global outputs, template tests, cross-project summaries, or non-project tasks.

## Supporting files

- `templates/feasibility_comparison_report.md`
