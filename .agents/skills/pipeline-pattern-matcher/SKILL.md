---
name: pipeline-pattern-matcher
description: Match a mathematical modeling task graph with suitable full-problem modeling pipeline patterns, and manage candidate or stable pipeline maturity based on evidence count and source cases.
---

# Pipeline Pattern Matcher

Use this skill after a task graph and modeling-idea analysis have been created, or after a Case Study suggests a reusable full-problem modeling chain.

## Goal

Design or update whole-problem modeling routes before selecting detailed models for each subproblem.

Use the candidate routes, rejected models, and verification gates from `modeling-idea-analyzer` as preferred inputs when available.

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

1. Recommended main pipeline.
2. Conservative route.
3. Moderate innovation route.
4. High-risk high-reward route.
5. Subproblem-to-stage mapping.
6. Model interface table.
7. Risks of each route.
8. Routes that should not be used.
9. Pipeline maturity metadata if a pattern is created or updated.
10. Mapping from modeling-idea candidates to final pipeline routes when `modeling-idea-analyzer` was used.

## Rules

- Choose the overall structure before choosing detailed models.
- Every stage must serve the overall objective.
- Every stage should have clear input and output.
- Do not stack models only to make the paper look complex.
- If a pipeline has weak interfaces, say so explicitly.
- Do not mark a pipeline as stable from only one source case.
- Do not promote a modeling idea into a pipeline unless it has a plausible feasibility test and clear data/result/conclusion interfaces.
