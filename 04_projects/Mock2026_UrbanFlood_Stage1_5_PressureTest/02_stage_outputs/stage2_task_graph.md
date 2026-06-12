# Stage 2 Task Graph

Skill: `task-graph-classifier`

## 1. Subproblem Task Graph

| Subproblem | Goal | Primary task tags | Secondary task tags | Dependencies | Later use |
|---|---|---|---|---|---|
| Q1 risk evaluation | Rank and grade six cells by waterlogging risk | evaluation | classification, visualization | Uses rainfall scenario and static cell attributes | Provides priority weights and baseline risk for Q3/Q4 |
| Q2 ponding mechanism | Estimate runoff, drainage, storage, and ponding over time | mechanism | simulation, sensitivity_analysis | Uses rainfall hyetograph and catchment/drainage capacities | Provides depth, duration, peak time, and drainage deficit for Q1/Q3/Q4 |
| Q3 resource allocation | Allocate pumps, barriers, and traffic-control teams | optimization | resource_allocation, robustness_analysis | Uses Q1 risk and Q2 ponding indicators | Produces emergency plan for Q4 |
| Q4 scenario comparison | Compare no action, drainage-only, and combined response | evaluation | scenario_analysis, writing | Uses Q1-Q3 outputs | Produces final recommendation and limitations |

## Comparison Against Stage 1 Preliminary Directions

| Question | Stage 1 direction | Stage 2 refinement |
|---|---|---|
| Q1 | evaluation + classification | Kept; classification is secondary because grade assignment follows risk index |
| Q2 | mechanism analysis + simulation | Kept; dynamic recurrence is required due to hyetograph |
| Q3 | optimization + resource allocation | Kept; should be mixed-integer or enumerative because resources are discrete |
| Q4 | scenario analysis + decision evaluation | Kept; scenario analysis depends on comparable metrics from Q1-Q3 |

## 2. Whole-Problem Structure

This is a multi-stage problem. The strongest route is:

Rainfall and cell attributes -> ponding mechanism -> risk indicators -> resource allocation -> scenario comparison and recommendation.

- Final decision or conclusion: Which cells are most vulnerable and how limited emergency resources should be deployed.
- Strongest candidate for modeling innovation: Q2-Q3 connection, where a professional ponding balance feeds a resource optimization model.
- Stable baseline parts: Q1 weighted evaluation and Q4 scenario table.
- Earlier-to-later influence: Q2 depth/duration should feed Q1 risk and Q3 optimization; Q3 allocation should feed Q4 scenario comparison.

## 3. Knowledge Retrieval Plan

| Subproblem | Knowledge to retrieve |
|---|---|
| Q1 | evaluation-modeling-expert rules for indicator direction, weighting sensitivity, risk grade interpretation |
| Q2 | professional-domain-modeling-expert hydrologic balance, mechanism-modeling-expert recurrence/simulation checks |
| Q3 | optimization-modeling-expert resource allocation constraints and discrete decisions |
| Q4 | visualization-designer scenario table and model-validity-auditor conclusion support |

## 4. Skill Routing

Next skills:

1. `domain-knowledge-analyst`
2. `professional-domain-modeling-expert`
3. `modeling-idea-analyzer`
4. `pipeline-pattern-matcher`

## Stage 2 Checkpoint

Decision: Accepted.

Reason: The graph reveals dependencies and modeling leverage. It does not merely restate the four questions.
