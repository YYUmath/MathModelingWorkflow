# Validation and Metrics

This file records validation methods and metrics for optimization-modeling-expert.

## General validation principles

1. Validate whether the model answers the original subproblem.
2. Validate numerical stability.
3. Validate sensitivity to key parameters.
4. Compare with a baseline when possible.
5. Use visualizations to support, not replace, quantitative validation.
6. Explain limitations honestly.

## Update rule

Add metrics or validation approaches only when they are reusable beyond a single paper.

## APMCM 2024 Chinese Optimization Validation Candidates

Source basis: APMCM 2024 Chinese track official problem statements A and C. Evidence level is official problem statements only; keep these as reference-level validation rules.

### Constraint recomputation

For optimization outputs, recompute feasibility in the original problem units:

1. Engineering parameters: range constraints, fixed dimensions, binary layout feasibility, area/volume or proxy-objective values.
2. Logistics decisions: supply-demand balance, capacity, timing, mutually exclusive route or mode choices, total cost.
3. Scenario comparisons: identical objective units and identical constraint checks across baseline and extension scenarios.

### QUBO-specific validation

When using QUBO, CIM, simulated annealing, or another stochastic solver:

1. Decode binary variables back to the original business decision.
2. Recompute original cost and hard constraints after decoding.
3. Report infeasible-solution filtering rules.
4. Test penalty coefficient sensitivity.
5. Repeat stochastic solver runs and report stability, feasible rate, or objective spread.
6. Compare with a small exact baseline, grid search, manual feasible plan, or MILP sanity check when possible.

The QUBO objective value alone is not enough evidence that the original optimization problem has been solved correctly.

### QUBO attachment-derived validation additions

Source basis: APMCM 2024 Chinese track C official problem-package attachments. These are background/tutorial/reference materials, not official excellent papers.

For QUBO penalty models:

1. Test that each penalty is zero on feasible assignments and positive on representative infeasible assignments.
2. Report why penalty weights are large enough relative to original objective coefficients.
3. Check whether penalty weights dominate the objective so strongly that useful cost differences disappear.

For subQUBO or decomposition routes:

1. State why the full QUBO is too large for the available solver.
2. Explain how variables are selected for the subproblem.
3. Recompute the full original objective and constraints after each subproblem update.
4. Compare the decomposition result against a full solve on a smaller instance when possible.
