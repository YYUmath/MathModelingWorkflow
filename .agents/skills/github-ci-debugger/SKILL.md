---
name: github-ci-debugger
description: Use when GitHub Actions, PR checks, CI jobs, workflow runs, or check logs fail for this mathematical modeling repository.
---

# GitHub CI Debugger

Use this skill for GitHub Actions and PR check failures. It adapts the external `gh-fix-ci` workflow while preserving this repository's modeling reproducibility boundaries.

## Scope

This skill diagnoses CI evidence. It does not decide that a model is valid just because CI passes.

## Workflow

1. Resolve repository, PR, branch, commit, and failing check.
2. Inspect CI status and logs.
3. Separate failure type:
   - environment, dependency, import, formatting, or ordinary unit failure
   - missing data, missing artifact, path, or run command failure
   - numerical instability, convergence, runtime, or parameter sensitivity failure
   - result mismatch with paper, figure, table, or conclusion
   - external provider failure
4. Route when needed:
   - reproducibility or artifact failure -> `code-reproduction-orchestrator`
   - numerical/model feasibility failure -> `model-feasibility-tester`
   - conclusion or result support failure -> `model-validity-auditor`
   - figure/table export failure -> `visualization-designer`
5. Propose a focused fix tied to observed log evidence.
6. Implement only when the requested scope is clear.
7. Run the most relevant local verification available.
8. Summarize observed logs, inferred root cause, fix, verification, and residual risk.

## Guardrails

- Do not overclaim root cause when logs are incomplete.
- Do not treat non-GitHub Actions checks as fully inspectable unless their logs are available.
- Do not update model results merely to satisfy CI without preserving traceability.
- Do not publish or merge based only on CI success when modeling validity remains unaudited.

## Supporting files

- `references/ci_failure_modeling_boundary.md`
- `templates/ci_failure_report_template.md`
