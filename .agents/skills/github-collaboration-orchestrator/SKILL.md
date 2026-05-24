---
name: github-collaboration-orchestrator
description: Use when handling GitHub repository, issue, pull request, branch, review, CI, or publication work in this mathematical modeling repository, especially when the task must be routed to PR review handling, CI debugging, Git publishing, or modeling-domain review.
---

# GitHub Collaboration Orchestrator

Use this skill as the project-level entrypoint for GitHub work. It adapts the external GitHub plugin's broad triage workflow to this mathematical modeling repository.

## Scope

This skill handles GitHub collaboration context and routing. It does not choose mathematical models, approve paper conclusions, or replace final modeling audits.

## Workflow

1. Resolve the operating context: repository, issue, PR, branch, commit, or local checkout.
2. Identify the task type:
   - repository, issue, or PR triage
   - PR review comments or requested changes
   - CI or GitHub Actions failure
   - branch, commit, push, or PR publication
   - modeling, code, figure, paper, or reproducibility issue discovered through GitHub
3. Route immediately:
   - PR review comments -> `github-pr-review-handler`
   - CI or GitHub Actions failure -> `github-ci-debugger`
   - branch/commit/push/PR publication -> `git-publish-orchestrator`
   - model validity issue -> `model-validity-auditor`
   - model interface issue -> `model-interface-auditor`
   - code reproducibility or artifact issue -> `code-reproduction-orchestrator`
   - figure or table issue -> `visualization-designer`
   - Chinese paper issue -> `chinese-paper-writer`
4. Keep GitHub evidence separate from modeling evidence.
5. Summarize what was inspected, what was routed, and what remains unresolved.

## Project guardrails

- Do not treat GitHub comments, CI success, or PR approval as mathematical validity.
- During live competitions, do not search or reuse current-year problem answers, GitHub repositories, forums, blogs, social media, or chat group content.
- Use GitHub tools for collaboration state; use project skills for modeling, evidence, artifacts, paper logic, and final audit.
- Before any staging or publishing action, route to `git-publish-orchestrator`.

## Supporting files

- `references/project_github_routing_rules.md`
- `checklists/github_context_resolution_checklist.md`
