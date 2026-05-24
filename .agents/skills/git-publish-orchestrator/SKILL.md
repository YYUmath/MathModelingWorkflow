---
name: git-publish-orchestrator
description: Use when staging, committing, pushing, creating branches, or opening GitHub pull requests for this mathematical modeling repository.
---

# Git Publish Orchestrator

Use this skill for the local-to-GitHub publication flow. It adapts the external `yeet` workflow with this repository's strict Git submission boundary and modeling artifact checks.

## Scope

This skill manages branch, staging, commit, push, and PR creation. It does not decide whether modeling work is scientifically complete.

## Workflow

1. Confirm intended publication scope.
2. Run `git status --short`.
3. Inspect changed, deleted, renamed, and untracked files.
4. Classify files as current task, generated current-task artifact, unrelated user change, or uncertain.
5. If unrelated or uncertain files exist, do not use `git add .`; ask or stage explicit paths.
6. Check whether modeling deliverables require:
   - reproduction commands
   - artifact manifest
   - figure/table output paths
   - paper output paths
   - validity audit
   - AI usage record
7. Create or select branch.
8. Stage only intended files.
9. Commit with a concise message.
10. Push with tracking.
11. Open a draft PR unless the user explicitly asks for ready-for-review.
12. Summarize branch, commit, PR, validation, and residual risk.

## Hard rules

- Never stage unrelated user changes silently.
- Never run `git add .` when unrelated or uncertain changes exist unless the user explicitly confirms after seeing the risk.
- Do not overwrite raw data, raw papers, official attachments, or official templates.
- During live competitions, do not publish content that violates competition rules.
- If final modeling validity is unknown, say so in the PR summary.

## Supporting files

- `checklists/git_submission_boundary_checklist.md`
- `templates/pr_publish_scope_template.md`
