---
name: model-feasibility-tester
description: Test candidate mathematical modeling routes with minimal reproducible code, small experiments, runtime checks, numerical stability checks, and basic output figures or tables.
---

# Model Feasibility Tester

Use this skill after a candidate model or modeling route has been proposed.

## Goal

Test whether a proposed model is practical before committing to it.

## Required output

1. Minimal runnable experiment.
2. Required input data.
3. Simulated data if real data is unavailable.
4. Core code plan.
5. Runtime and complexity estimate.
6. Numerical stability risks.
7. Parameter sensitivity risks.
8. At least one figure or table when possible.
9. Recommendation on whether to proceed.

## Rules

- Do not claim a model is feasible without running or outlining a minimal reproducible test.
- Do not hide failure.
- Report errors honestly.
- Prefer simple baselines before complex models.
- If the task belongs to `04_projects/<project_name>/`, save feasibility figures to `04_projects/<project_name>/06_figures/` and tables to `04_projects/<project_name>/07_tables/`.
- Use root-level `06_outputs/figures/` and `06_outputs/tables/` only for global outputs, template tests, cross-project summaries, or non-project tasks.
