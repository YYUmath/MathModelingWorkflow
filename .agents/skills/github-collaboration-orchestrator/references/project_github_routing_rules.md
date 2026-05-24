# Project GitHub Routing Rules

## GitHub layer position

GitHub skills belong to the engineering collaboration layer. They may reveal problems, coordinate review, inspect CI, and publish work, but they do not replace the mathematical modeling workflow.

## Routing table

| GitHub signal | Primary route | Secondary route |
|---|---|---|
| PR metadata, labels, issue summary | `github-collaboration-orchestrator` | none |
| Inline review comment | `github-pr-review-handler` | domain skill based on comment type |
| Requested changes | `github-pr-review-handler` | `model-validity-auditor` if mathematical |
| Failing GitHub Actions check | `github-ci-debugger` | `code-reproduction-orchestrator` or `model-feasibility-tester` |
| Broken run command or missing artifact | `code-reproduction-orchestrator` | `github-ci-debugger` if discovered by CI |
| Result mismatch with paper conclusion | `model-validity-auditor` | `code-reproduction-orchestrator` |
| Figure/table complaint | `visualization-designer` | `chinese-paper-writer` if narrative issue |
| PR body, commit, branch, push | `git-publish-orchestrator` | `github-collaboration-orchestrator` |

## Evidence rule

When GitHub reveals a problem, record the source as collaboration evidence. Do not convert it into modeling evidence unless the relevant project skill verifies the data, formula, code output, figure, table, or conclusion.

## Live competition rule

GitHub may be used for the team's own repository workflow. It must not be used to search public current-year competition answers, issue discussions, forks, solutions, or commentary.
