# Decomposition and Deliverable Traceability Checklist

Use this checklist when a solution decomposes a large optimization problem or depends on result files, templates, code appendices, or other external artifacts.

## Decomposition Validity

- [ ] The original global objective is stated before decomposition.
- [ ] Each decomposed subproblem has a clear role in the global objective.
- [ ] Proxy objectives are justified and compared with the original objective.
- [ ] Coupling constraints between decomposed parts are not ignored.
- [ ] The final merge rule is mathematically consistent with the original objective.
- [ ] The solution states what optimality may be lost through decomposition.

## Assignment and Scheduling

- [ ] Assignment variables have clear meanings.
- [ ] Resource capacity constraints are enforced.
- [ ] Timing or spacing constraints are checked after merging subproblems.
- [ ] A locally optimal assignment is not claimed as a proven global optimum without evidence.

## Deliverable Traceability

- [ ] Official deliverable files or templates are identified.
- [ ] Every required field maps to a model variable or computed result.
- [ ] Units and naming conventions match the official requirement.
- [ ] External result files can be read and are consistent with paper tables.
- [ ] If result files are missing or not verifiable, confidence is reduced.

## Reproducibility

- [ ] Code, data, parameters, and random seeds are available or limitations are stated.
- [ ] Numerical settings that affect conclusions are recorded.
- [ ] Final conclusions are supported by formulas, tables, figures, code outputs, or cited sources.
