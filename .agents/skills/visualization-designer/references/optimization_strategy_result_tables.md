# Optimization Strategy Result Tables

Use this reference when an optimization problem's main deliverable is a strategy, schedule, allocation, route, or set of decision variables.

## Purpose

A strategy result table should connect three things:

1. The resource or object receiving a decision.
2. The decision variables or derived action parameters.
3. The effect, constraint check, or objective contribution.

This makes the result traceable from model output to paper conclusion and official deliverable.

## Recommended Columns

- Resource ID or object ID.
- Task or target ID.
- Decision variables.
- Derived variables needed for interpretation.
- Time or order fields when scheduling matters.
- Effect metric or objective contribution.
- Constraint check fields if the constraint is easy to violate.

## When Tables Are Enough

Tables are strong when the result is mainly numeric and readers need to check feasibility. They work well for allocations, schedules, optimized parameters, and official template outputs.

## When Tables Are Not Enough

Add figures when the result depends on spatial relationships, temporal evolution, network structure, or trade-off curves. For event-window problems, consider adding a time-axis plot or interval chart if the overlap structure matters.

## Common Problems

- A table lists decision values but no effectiveness metric.
- A table lists objective values but not the strategy that produced them.
- The table uses different fields or units from the official deliverable.
- Multi-resource results omit target IDs or action order.
- Constraint violations are hidden because no check column is shown.

## APMCM 2024 Chinese Optimization Table Candidates

Source basis: APMCM 2024 Chinese track official problem statements A and C. Evidence level is official problem statements only; use as table-design references for similar optimization tasks.

### Engineering shape optimization table

Use when the output is an optimized set of structural or geometric parameters.

| Scheme | Structural parameters | Binary layout | Objective or proxy value | Area/volume change | Constraint check | Improvement vs baseline |
|---|---|---|---:|---:|---|---:|

The table should show both the optimized decision variables and why the scheme is better. If comparing several shape families, keep the objective and constraint columns identical across all rows.

### Logistics optimization table

Use when the output is a transport, routing, vehicle, or allocation plan.

| Scenario/company | Source | Destination | Route or transfer node | Mode | Vehicle type | Load | Time | Cost | Constraint check |
|---|---|---|---|---|---|---:|---:|---:|---|

### Cooperation-benefit table

Use when comparing independent operation with joint operation.

| Metric | Independent operation | Cooperative operation | Difference | Interpretation |
|---|---:|---:|---:|---|
| Total cost |  |  |  | Whether cooperation lowers the objective |
| Vehicle use |  |  |  | Whether consolidation reduces empty or inefficient trips |
| High-cost mode use |  |  |  | Whether air or urgent transport is avoided |
| Transfer complexity |  |  |  | Whether the cheaper plan is harder to implement |

Do not report only the savings percentage. Show the strategy change that produced the savings.
