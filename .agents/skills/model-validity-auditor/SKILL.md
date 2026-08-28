---
name: model-validity-auditor
description: Audit a mathematical modeling solution for problem fit, assumptions, variables, formulas, algorithms, reproducibility, result support, and blind-imitation risk.
---

# Model Validity Auditor

Use this skill before entering final paper writing or when reviewing a proposed modeling route.

## Goal

Find mathematical, logical, reproducibility, and blind-imitation risks.

When formal results already exist, also decide whether the solution can move forward, needs revision, should tune parameters, should try another algorithm, or should return to route selection.

## Audit dimensions

1. Problem fit.
2. Assumption validity.
3. Variable and symbol consistency.
4. Formula correctness.
5. Algorithm suitability.
6. Model-choice rationale and alternative comparison.
7. Code reproducibility.
8. Result and conclusion support.
9. Result reasonableness against task requirements and domain/professional expectations.
10. Sensitivity or robustness analysis.
11. Blind-imitation risk.

## Required output

### 1. Overall judgment

- Ready for paper writing:
- Main risk level:
- Highest-priority issues:

### 2. Issue table

| ID | Issue | Severity | Location | Revision suggestion |
|---|---|---|---|---|

### 3. Mathematical validity review

### 4. Result reasonableness and task-completion review

### 5. Reproducibility review

### 6. Blind-imitation review

### 7. Rollback or revision decision

State one of:

- proceed to paper,
- revise assumptions or formulas,
- tune parameters,
- try another algorithm,
- simplify to baseline,
- switch to backup route,
- return to problem understanding or route design.

### 8. Revision priority

## Rules

- Do not approve unsupported conclusions.
- Do not accept formulas without definitions or sources.
- Do not accept code results that cannot be reproduced.
- Do not accept model choices that only imitate excellent papers without problem-specific justification.
- Do not approve a result only because code ran successfully.
- Do not reject a moderate innovation route solely because it is more complex; reject it when the added complexity lacks evidence, feasibility, realism, or paper value.

## Supporting files

- `checklists/final_reproducibility_closure_checklist.md`
- `checklists/result_reasonableness_and_rollback_checklist.md`
- `../../../02_knowledge_base/00_indices/nature_skills_latest_integration_2026-08-28.md` for optional external reference patterns in statistical reporting, citation verification, consistency review, and reviewer-style issue discovery.
- `references/statistics_and_pre_review_localization.md`
- `templates/pre_review_issue_action_tracker.md`

Use those external patterns to expose omissions, inconsistent terminology,
unfair comparisons, weak citations, or unsupported claims. The final judgment
must still be grounded in the current problem, formal model, code outputs,
official requirements, and this audit's dimensions.
