# Linked Rigid-Body Path Iteration Pipeline

## Metadata

| Field | Value |
|---|---|
| pattern_id | `linked_rigid_body_path_iteration_pipeline` |
| maturity | candidate |
| evidence_count | 1 |
| source_cases | `CUMCM_2024_A_case_study` |
| source_type | official problem + official excellent paper + official guidance |
| created | 2026-05-16 |

## Problem Features

Use this pattern when:

- the object is a connected chain or linked rigid-body system,
- a leading point moves on a known or parameterized path,
- follower states are determined by fixed geometry constraints,
- feasibility depends on collision, boundary, or speed constraints,
- later subproblems optimize a scalar/path parameter through those feasibility checks.

## Stage Mapping

| Stage | Model role | Output |
|---|---|---|
| leading path model | define the leading point's path and speed | leading state over time |
| follower position iteration | propagate fixed-distance constraints | all handle or joint positions |
| follower velocity iteration | propagate velocities by differentiated constraints or geometric angle relations | all speeds |
| physical feasibility gate | collision, boundary, or speed-cap check | feasible/infeasible state |
| outer search | bisection/root search over time, pitch, speed, or path parameter | boundary value |
| segment handoff | classify which path segment each follower belongs to | consistent piecewise state |
| paper-output layer | required tables, templates, figures, conclusions | reproducible artifacts |

## Interface Table

| Producer | Consumer | Interface |
|---|---|---|
| leading path model | follower position iteration | leading position and path coordinate |
| position iteration | velocity iteration | handle coordinates and local tangent information |
| position iteration | collision gate | board/joint geometry |
| collision gate | outer search | feasibility boolean and boundary distance |
| segment classifier | piecewise position/velocity iteration | segment id and local coordinate |
| speed iteration | speed-cap search | maximum follower speed |

## Verification Gates

- Distance constraint residual for adjacent handles.
- Velocity consistency check against finite differences.
- Collision checker on synthetic overlap/non-overlap cases.
- Boundary search convergence tolerance.
- Segment transition continuity near path joints.
- Full output contract against required templates.

## Unsuitable Problems

- Problems where objects are independent points rather than linked bodies.
- Problems where the path is learned from data and not geometrically specified.
- Problems where feasibility is not determined by physical geometry.
- Problems where a static evaluation model is sufficient.

## Blind-Imitation Risks

- Reusing a case-specific collision simplification without proof.
- Treating a given path shape as optimal when it was imposed by the problem.
- Reporting selected tables while failing to generate required full result files.
- Letting complex formulas hide missing reproducible code.
