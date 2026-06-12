# Internal Model Handoff Checklist

Use this checklist after the modeling route has been selected or when auditing a draft paper/codebase.

## Parameter and Variable Handoff

- [ ] The later model uses the earlier output explicitly as a parameter, constraint, scenario, group, initial value, or validation reference.
- [ ] Units and scales are consistent.
- [ ] Time horizons and sample scopes match.
- [ ] Missing values, normalization, and transformations are recorded.

## Result and Conclusion Handoff

- [ ] Each subproblem result supports a later subproblem or the final conclusion.
- [ ] No model is included only to make the paper look richer.
- [ ] Tables and figures make the result dependency visible.
- [ ] Paper text explains the dependency in modeling language, not only backend terminology.

## Failure Handling

- [ ] If a handoff is weak, decide whether to revise the model chain, demote the model to exploratory analysis, or remove it.
- [ ] If a high-risk innovative route fails the handoff check, switch to the predefined backup route.
