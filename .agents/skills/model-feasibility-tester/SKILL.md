---
name: model-feasibility-tester
description: Test candidate mathematical modeling routes with minimal reproducible code, small experiments, runtime checks, numerical stability checks, and basic output figures or tables.
---

# Model Feasibility Tester

Use this skill after a candidate model or modeling route has been proposed.

## Goal

Test whether a proposed model is practical before committing to it.

Feasibility testing should compare route levels when needed: baseline, moderate innovation, and high-risk options. The goal is to decide whether to proceed, revise, branch, simplify, or fall back before formal coding.

For competition work, use this skill inside the active question's refinement
loop. Compare serious candidates under the same data, constraints, metrics, and
output contract, then recommend whether one may be promoted to the
`current_best` question baseline. `Current_best` means best supported among the
tested candidates, not globally optimal.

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
12. Candidate status decision: candidate / feasibility_passed / current_best / rejected.
13. Evidence-based reason for promotion and explicit fallback trigger.
14. Downstream contract and question-route update required if promoted.

## Rules

- Do not claim a model is feasible without running or outlining a minimal reproducible test.
- Do not hide failure.
- Report errors honestly.
- Prefer simple baselines before complex models.
- Do not reject a moderate innovation route only because it is more complex; compare whether it improves task completion, realism, robustness, or paper value.
- Do not keep a complex route if the added part does not improve evidence or decision quality over a baseline.
- If the task belongs to `04_projects/<project_name>/`, save feasibility figures to `04_projects/<project_name>/06_figures/` and tables to `04_projects/<project_name>/07_tables/`.
- Use root-level `06_outputs/figures/` and `06_outputs/tables/` only for global outputs, template tests, cross-project summaries, or non-project tasks.
- Do not compare candidates on different data splits, constraints, metrics, or result definitions unless the difference is explicitly part of the experiment.
- Do not promote a candidate when it only runs successfully; its outputs must also answer the question, pass required checks, and improve the evidence or decision quality over retained alternatives.
- Preserve failed and superseded comparisons in the audit record instead of rewriting the history as if the winner were known in advance.

## Supporting files

- `templates/feasibility_comparison_report.md`
- `../../../02_knowledge_base/00_indices/nature_skills_latest_integration_2026-08-28.md` for optional statistical-reporting and experiment-record reference patterns.

External statistics or experiment-recording practices may improve transparent
comparison design, uncertainty reporting, and failure preservation. They do
not replace the problem-specific baseline comparison, domain-range sanity
check, or current-best promotion rule.
