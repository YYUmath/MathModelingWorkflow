# Optical Efficiency Structured Search Pipeline

## Metadata

| Field | Value |
|---|---|
| pattern_id | `optical_efficiency_structured_search_pipeline` |
| maturity | candidate |
| evidence_count | 1 |
| validation_status | needs_reaudit |
| validation_evidence | `02_knowledge_base/00_indices/CUMCM_2023_A_targeted_reaudit.md` |
| source_cases | `CUMCM_2023_A_case_study` |
| source_type | official problem + official excellent paper + official guidance |
| created | 2026-05-17 |

## Problem Features

Use this pattern when:

- a physical mechanism evaluator must be built before optimization,
- output depends on multiple interpretable efficiency or loss components,
- geometry and coordinate transformations are central,
- a later optimization problem reuses the evaluator from an earlier calculation problem,
- official output templates or rated constraints must be satisfied.

## Stage Mapping

| Stage | Model role | Output |
|---|---|---|
| source geometry | define field, receiver, object, and time-sampling constants | coordinate system and parameter set |
| physical state evaluator | compute sun or external driver state | vector or state table |
| object-interface model | compute normals, vertices, and coordinate transforms | geometry contract |
| component-loss gates | compute shadow, blocking, truncation, or other losses | component efficiencies |
| aggregate output model | combine components into total output and unit-area output | objective and indicator table |
| structured search | optimize design variables using problem structure | candidate layout/design |
| artifact audit | verify rated constraints and output templates | compliance report |
| presentation layer | show component contributions and design tradeoffs | figures/tables tied to conclusions |

## Interface Table

| Producer | Consumer | Interface |
|---|---|---|
| official constants | physical evaluator | location, time, receiver, field, and object parameters |
| physical evaluator | object-interface model | sun vector or external driver vector |
| object-interface model | component-loss gates | local coordinates, vertices, normals, rays |
| component-loss gates | aggregate output model | efficiency components |
| aggregate output model | optimizer | reusable score/evaluator |
| optimizer | artifact audit | design variables and objective values |
| artifact audit | paper conclusion | feasibility and compliance evidence |

## Verification Gates

- Coordinate systems and units are defined before simulation.
- Each component efficiency has its own input, output, and validation check.
- The optimizer consumes the same evaluator used in the calculation subproblem.
- Rated output constraints are checked separately from the maximized objective.
- Required result templates can be filled from model output.
- Any coarse-to-fine or unimodal search has evidence for the chosen reduction.
- Black-box heuristic use is rejected unless variables, constraints, and fitness are explicit.

## Unsuitable Problems

- Pure data-fitting tasks without physical component models.
- Problems where the objective is directly observed and no mechanism evaluator is needed.
- Layout problems with no reliable geometry or feasibility constraints.

## Blind-Imitation Risks

- Treating a grid or Monte Carlo approximation as exact without convergence evidence.
- Optimizing unit-area output while missing the required total-output constraint.
- Using a popular intelligent algorithm before defining parameters and feasibility.
- Reporting only final output power without component-efficiency explanation.

## Maturity Note

This pattern remains a candidate and is currently marked `needs_reaudit`.

Targeted re-audit:

```text
02_knowledge_base/00_indices/CUMCM_2023_A_targeted_reaudit.md
```

Allowed use:

1. mechanism-evaluator case reference with explicit caveats;
2. coordinate/interface and component-efficiency pitfall reference;
3. candidate route in route comparison only when rated-output and template audit are listed as required gates.

Forbidden use until reproduction:

1. problem-fit exemplar;
2. numerical benchmark;
3. product scoring rubric;
4. Skill rule evidence;
5. stable or validated pipeline evidence.

Promotion requires a runnable heliostat workflow that audits Problem 1 efficiency tables, Q2/Q3 rated-output compliance, layout constraints, and official result templates.
