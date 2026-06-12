# Stage 6 Expert Model Design

Skills: `mechanism-modeling-expert`, `evaluation-modeling-expert`, `optimization-modeling-expert`

## 1. Q2 Mechanism Model: Rainfall-Runoff-Drainage Balance

### Suitability

Q2 is a mechanism-modeling problem because the key result is not a statistical forecast but the time-varying balance among rainfall inflow, storage, pipe/pump drainage, and residual ponding.

### Variables

| Symbol | Meaning | Unit |
|---|---|---|
| `i_t` | rainfall intensity in interval t | mm/h |
| `A_j` | area of cell j | m2 |
| `C_j` | runoff coefficient | dimensionless |
| `S_j` | ground storage of cell j | m3 |
| `Q_j` | pipe plus fixed pump capacity | m3/s |
| `V_{j,t}` | ponding volume at end of interval t | m3 |
| `h_{j,t}` | ponding depth at end of interval t | m |

### Core Formula

The synthetic pressure test uses:

`C_j = 0.20 + 0.70 rho_j`

`I_{j,t} = C_j * (i_t / 1000) * A_j * Delta t`

`O_{j,t} = min(V_{j,t} + I_{j,t}, (Q_pipe,j + Q_pump,j + Q_mobile,j) * Delta t_s)`

`V_{j,t+1} = max(0, V_{j,t} + I_{j,t} - O_{j,t} - S_j)`

`h_{j,t} = V_{j,t} / A_eff,j`

where `A_eff,j = 0.18 A_j` is a synthetic effective ponding area assumption.

### Validation Gate

- Unit conversion from mm/h, km2, and m3/s must be checked.
- `V_{j,t}` must remain nonnegative.
- Peak time should occur near the rainfall peak unless drainage/storage changes it.
- Sensitivity to runoff coefficient and drainage capacity is required before formal use.

## 2. Q1 Evaluation Model: Hazard-Exposure-Criticality Risk Index

### Suitability

Q1 is an evaluation problem because it converts mechanism outputs and exposure attributes into comparable risk grades.

### Core Formula

`Risk_j = 0.35 H(h_max,j) + 0.20 H(duration_j) + 0.25 P'_j + 0.20 R'_j`

where `H(.)`, `P'`, and `R'` are normalized indicators.

### Risk Grades

| Risk index | Grade |
|---|---|
| 0.00-0.25 | low |
| 0.25-0.50 | medium |
| 0.50-0.75 | high |
| >0.75 | severe |

### Validation Gate

- Weight sensitivity is required because the weights are synthetic.
- Risk grade thresholds are illustrative and should not be treated as official standards.
- Risk must use Q2 physical hazard outputs rather than only static exposure.

## 3. Q3 Optimization Model: Emergency Resource Allocation

### Suitability

Q3 is an optimization problem because mobile pumps, barriers, and traffic-control teams are discrete resources with deployment limits.

### Decision Variables

| Variable | Meaning |
|---|---|
| `x_j` | 1 if a mobile pump is assigned to cell j |
| `b_j` | number of temporary barriers assigned to cell j |
| `y_j` | 1 if a traffic-control team is assigned to cell j |

### Objective

Minimize synthetic residual total risk:

`min sum_j ResidualRisk_j(x_j, b_j, y_j)`

### Constraints

- `sum_j x_j <= 3`
- `x_j in {0,1}`
- `sum_j b_j <= 6`
- `b_j in {0,1,2}`
- `sum_j y_j <= 4`
- `y_j in {0,1}`

### Algorithm

The pressure test uses enumerative search over the top five risk cells. This is acceptable because the synthetic problem is small and supports a transparent comparison against a greedy baseline.

### Validation Gate

- Compare optimized allocation with greedy high-risk-first allocation.
- Check whether resource effects are mechanism-consistent.
- If resource-effect assumptions dominate the decision, branch back to Stage 8 for sensitivity testing.

## 4. Q4 Scenario Evaluation

Q4 compares:

1. No action.
2. Greedy baseline allocation.
3. Optimized combined allocation.

Scenario benefit is:

`Benefit_s = Risk_no_action - Risk_s`

The scenario metric is synthetic residual risk index, so conclusions must state that this is a pressure-test metric rather than a real city decision score.

## Stage 6 Checkpoint

Decision: Accepted.

Reason: Each subproblem has variables, formulas or algorithms, assumptions, validation gates, and downstream use. The project can enter internal handoff audit and feasibility testing.
