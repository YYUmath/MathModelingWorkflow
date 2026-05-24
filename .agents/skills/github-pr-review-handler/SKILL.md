---
name: github-pr-review-handler
description: Use when addressing GitHub pull request review comments, requested changes, unresolved review threads, or inline feedback in this mathematical modeling repository.
---

# GitHub PR Review Handler

Use this skill when GitHub PR review feedback needs to be triaged, implemented, answered, or routed.

## Scope

This skill adapts the external `gh-address-comments` workflow. It keeps review-thread handling while adding mathematical modeling routing and evidence boundaries.

## Workflow

1. Resolve the PR and review context.
2. Inspect unresolved, actionable review feedback.
3. Cluster feedback by file, behavior area, or modeling stage.
4. Classify each comment:
   - code implementation
   - reproducibility or artifact traceability
   - model validity
   - model interface
   - feasibility, stability, or runtime
   - figure/table evidence
   - Chinese paper writing
   - GitHub metadata or publication
5. Route mathematical or evidence issues to the relevant project skill before implementing.
6. Implement only selected or clearly requested fixes.
7. Draft replies for explanation-only comments.
8. Summarize addressed, deferred, ambiguous, and unverified items.

## Write safety

- Do not reply on GitHub, resolve threads, or submit a review unless the user explicitly asks.
- Do not blindly accept reviewer suggestions that would weaken mathematical correctness or evidence traceability.
- If comments conflict, surface the tradeoff before editing.
- If a comment is ambiguous, draft a proposed response or ask for clarification.

## Supporting files

- `checklists/pr_review_comment_triage_checklist.md`
- `templates/pr_review_resolution_summary.md`
