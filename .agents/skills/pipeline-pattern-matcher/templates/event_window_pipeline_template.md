# Event-Window Resource Expansion Pipeline Template

## Recommended Main Pipeline

Official task
-> state mechanism
-> binary event judgment
-> interval construction and union
-> fixed baseline calculation
-> single-resource optimization
-> multi-resource expansion
-> assignment or decomposition for large-scale cases
-> interval merge and deliverable audit

## Route Comparison

| Route | Pipeline | Strength | Risk | Implementation difficulty | Paper value | Recommendation |
|---|---|---|---|---|---|---|
| Conservative | State mechanism -> event judgment -> baseline -> limited optimization | Stable and traceable | May underperform in large scenarios | Medium | Medium |  |
| Moderate innovation | Event intervals -> multi-resource optimization -> interval union -> validation | Good balance | Requires careful overlap handling | Medium-high | High |  |
| High-risk high-reward | Full joint optimization of resources, targets, and event times | May find better strategies | High dimensionality and convergence risk | High | High |  |
| Decomposition | Assignment -> per-target or per-resource optimization -> final merge | Controls scale | May lose global optimality | Medium-high | High |  |

## Subproblem-to-Stage Mapping

| Subproblem | Official requirement | Pipeline stage | Input | Output | Later use |
|---|---|---|---|---|---|
|  |  | Baseline calculation |  |  |  |
|  |  | Single-resource optimization |  |  |  |
|  |  | Multi-resource expansion |  |  |  |
|  |  | Large-scale decomposition |  |  |  |

## Model Interface Table

| Previous stage | Output | Next stage | Interface method | Risk |
|---|---|---|---|---|
| State mechanism | Time-indexed states | Event judgment | Evaluate all objects at the same time `t` | Time or coordinate mismatch |
| Event judgment | Boolean status | Interval construction | Detect start and end or integrate indicator | Missing short windows |
| Interval construction | Valid intervals | Optimization | Use interval length or union length as objective | Double-counting overlap |
| Multi-resource results | Resource intervals | Final merge | Union or aggregate according to official objective | Wrong aggregation rule |
| Strategy output | Model variables | Deliverable table | Map variables to required fields and units | Missing or mismatched fields |

## Required Validation

- Fixed baseline is reproduced.
- Event judgment is tested on obvious true, false, and boundary cases.
- Interval union is tested separately.
- Numerical precision or search settings are checked.
- Decomposition loss is explained.
- Deliverable fields are checked against official templates.

## Routes Not to Use

- Model stacking where stages do not share a state or event interface.
- Direct summation of resource durations when intervals overlap.
- Assignment-first routes that never check whether the original global objective is preserved.
