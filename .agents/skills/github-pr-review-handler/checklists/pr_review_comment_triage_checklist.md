# PR Review Comment Triage Checklist

| Comment type | Route |
|---|---|
| Formula, assumption, variable, model choice, conclusion support | `model-validity-auditor` |
| Stage input/output, unused result, decorative model | `model-interface-auditor` |
| Runtime, path, dependency, artifact, run command | `code-reproduction-orchestrator` |
| Candidate model feasibility, sensitivity, numerical stability | `model-feasibility-tester` |
| Figure/table clarity or conclusion support | `visualization-designer` |
| Chinese paper wording, structure, abstract, evidence expression | `chinese-paper-writer` |
| GitHub metadata, labels, branch, PR body | `github-collaboration-orchestrator` or `git-publish-orchestrator` |

Before editing:

- [ ] Actionable comments are separated from informational comments.
- [ ] Already-resolved or outdated comments are not reworked unless requested.
- [ ] Mathematical suggestions are checked against problem requirements.
- [ ] Evidence and artifact suggestions are checked against reproducible outputs.
- [ ] Scope is confirmed when unrelated changes exist.
