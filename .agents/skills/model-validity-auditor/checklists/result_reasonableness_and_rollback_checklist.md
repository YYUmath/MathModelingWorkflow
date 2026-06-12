# Result Reasonableness and Rollback Checklist

## Task Completion

- [ ] Every original question has an explicit answer.
- [ ] Required output files, tables, figures, or templates are produced.
- [ ] Generated outputs match the units, time horizon, sample scope, and constraints of the problem.
- [ ] The final conclusion depends on reproducible artifacts, not unsupported interpretation.

## Reasonableness

- [ ] Key numeric results are within plausible ranges or deviations are explained.
- [ ] Results are compared with professional literature, standards, historical data, or real-world constraints when available.
- [ ] Sensitivity or robustness checks cover important parameters.
- [ ] Visual patterns do not contradict table values or written conclusions.

## Rollback Decision

- [ ] If results are numerically unstable, tune parameters or simplify the model.
- [ ] If the algorithm fails or overfits, try a baseline or alternative algorithm.
- [ ] If outputs do not answer the task, return to route design.
- [ ] If assumptions are wrong, return to domain analysis or problem understanding.
- [ ] If only the presentation is weak, revise figures, tables, or paper text without changing the model.
