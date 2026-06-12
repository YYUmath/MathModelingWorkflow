# Business Optimization to QUBO Pipeline

## Metadata

| Field | Value |
|---|---|
| pattern_id | `business_optimization_to_qubo_pipeline` |
| maturity | candidate |
| evidence_count | 1 |
| validation_evidence | `06_outputs/apmcm_reference_drafts/2024_cn_optimization_batch/APMCM_2024_CN_C_qubo_logistics_extraction.md` |
| source_cases | `APMCM_2024_CN_C` |
| source_type | official problem statement only; no official excellent paper full text or post-contest guidance found |
| created | 2026-06-03 |

## Problem Features

Use this pattern when:

- the real task is a business, logistics, allocation, scheduling, or routing optimization problem,
- the statement explicitly asks for QUBO, CIM, simulated annealing, or a similar solver-specific framework,
- decisions can be represented by binary variables,
- hard constraints can be encoded as penalty terms,
- solver outputs must be decoded back into business strategies.

## Stage Mapping

| Stage | Model role | Output |
|---|---|---|
| business object parsing | identify supply, demand, resource, route, cost, and timing objects | normalized business data |
| interpretable baseline | express original optimization variables, objective, and constraints | readable business optimization model |
| binary encoding | map decisions to binary variables | binary variable dictionary |
| penalty construction | convert constraints to QUBO penalty terms | QUBO objective terms |
| solver comparison | run required solver families or baselines | candidate binary solutions |
| decode and audit | map solutions back to original business units | feasible strategy and constraint audit |
| scenario comparison | compare independent/cooperative or baseline/improved cases | benefit table and limitation note |
| generalization | propose another scenario and estimate bit scale | QUBO transfer argument |

## Interface Table

| Producer | Consumer | Interface |
|---|---|---|
| business data | baseline optimization | supply-demand, costs, capacity, timing |
| baseline optimization | QUBO encoding | decision variables and constraint families |
| QUBO solver | decode audit | binary solution vector |
| decode audit | result table | route, mode, vehicle, load, cost, feasibility |
| scenario comparison | paper conclusion | cost reduction plus strategy change evidence |

## Verification Gates

- The business model is understandable before QUBO notation appears.
- Every QUBO penalty term maps to a named business constraint.
- Decoded solver output satisfies original supply, demand, capacity, timing, and exclusivity constraints.
- Penalty coefficient sensitivity is checked or at least bounded.
- Random solver stability is reported when using stochastic solvers.
- Cooperation benefits are explained by strategy changes, not only by a savings percentage.

## Unsuitable Problems

- Continuous optimization problems where binary encoding destroys resolution.
- Problems where QUBO is not requested and does not improve fit or feasibility.
- Cases where original constraints cannot be decoded and checked after solving.

## Blind-Imitation Risks

- Treating QUBO matrix construction as a complete solution.
- Hiding business constraints inside unexplained penalty weights.
- Reporting QUBO objective values without original-cost recomputation.
- Using a solver-specific framework to replace, rather than support, modeling thought.

## Maturity Note

This is a candidate pattern from one official APMCM problem statement. It needs official excellent-paper evidence or reproducible small-case code before promotion beyond candidate maturity.
