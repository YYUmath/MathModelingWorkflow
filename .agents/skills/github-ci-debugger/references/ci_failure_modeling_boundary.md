# CI Failure and Modeling Boundary

Passing CI means configured checks passed. It does not prove mathematical validity, source correctness, artifact consistency, or conclusion support.

## Failure routing

| Failure evidence | Primary route |
|---|---|
| Dependency, import, linter, formatter, or ordinary unit failure | `github-ci-debugger` |
| Missing data file, output path, figure/table artifact, or run command | `code-reproduction-orchestrator` |
| Numerical instability, convergence issue, timeout from model complexity | `model-feasibility-tester` |
| Result differs from paper table, figure, or conclusion | `model-validity-auditor` |
| Plot export, label, table format, or reproducible figure failure | `visualization-designer` |
| External CI provider without accessible logs | report only unless user asks for deeper investigation |

## Report distinctions

Always separate:

1. observed log evidence
2. inferred root cause
3. code or workflow change
4. local verification
5. unverified modeling risk
