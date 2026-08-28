---
name: pipeline-pattern-matcher
description: Match a mathematical modeling task graph with suitable full-problem modeling pipeline patterns, and manage candidate or stable pipeline maturity based on evidence count and source cases.
---

# Pipeline Pattern Matcher

Use this skill after a task graph and modeling-idea analysis have been created, or after a Case Study suggests a reusable full-problem modeling chain.

## Goal

Design or update whole-problem modeling routes before selecting detailed models for each subproblem.

Use the candidate routes, rejected models, and verification gates from `modeling-idea-analyzer` as preferred inputs when available.

For competition use, turn candidate ideas into a concise route hypothesis that
is concrete enough to guide expert modeling and feasibility testing without
pretending that detailed question models and algorithms are already final.

## Pipeline maturity rule

When creating or updating a Pipeline Pattern, record:

1. evidence_count
2. maturity
3. source_cases
4. should_update_after_more_cases

Use maturity values:

- candidate: supported by one or very few cases.
- stable: supported by multiple consistent cases and successful reuse.

A first-source Pipeline Pattern should normally be marked as candidate.

## Required output

1. Provisional main pipeline hypothesis.
2. Conservative route.
3. Moderate innovation route.
4. High-risk high-reward route.
5. Subproblem-to-stage mapping.
6. Model choice rationale and horizontal comparison.
7. Question-chain fit and internal handoff table.
8. Innovation contribution and evidence needed to support it.
9. Question-level provisional route table.
10. Compact route-hypothesis diagram or ordered route table.
11. Risks of each route.
12. Routes that should not be used.
13. Pipeline maturity metadata if a pattern is created or updated.
14. Mapping from modeling-idea candidates to final pipeline routes when `modeling-idea-analyzer` was used.

Use this table for competition route-hypothesis design:

| Question | Candidate model family or tactical choice | Status | Function | Input | Output | Downstream use | Expected evidence | Verification gate | Fallback |
|---|---|---|---|---|---|---|---|---|---|

## Rules

- Choose the overall structure before choosing detailed models.
- Every stage must serve the overall objective.
- Every stage should have a clear modeling role, result use, and output.
- Do not stack models only to make the paper look complex.
- If a pipeline has weak question-chain fit or internal handoff, say so explicitly.
- Do not mark a pipeline as stable from only one source case.
- Do not promote a modeling idea into a pipeline unless it has a plausible feasibility test, clear model-choice rationale, and clear data/result/conclusion support.
- Do not output only route names. The route must show what each question does, how it is solved, and how it supports later questions and the paper.
- Mark detailed model, algorithm, solver, parameter, and figure choices as provisional until the corresponding question passes reproducible comparison and human review.
- Update the route hypothesis after each accepted question baseline; do not silently preserve an early route when question-level evidence contradicts it.
