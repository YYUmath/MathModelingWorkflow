# CUMCM 2024 A Modeling Idea Report

## Scope

This is a retrospective modeling-idea analysis for training. It uses the official problem statement, official guidance, and official A163 excellent paper display. It does not propose copying A163; it extracts reusable route logic.

## Modeling Essence

The problem is a geometric kinematics and feasibility-boundary problem for a long rigid linked chain. The essence is:

```text
leading path -> connected-body state propagation -> physical feasibility gate -> scalar/path parameter search
```

## Candidate Modeling Schemas

| Schema | Fit | Data demand | Feasibility | Interpretability | Paper value | Risk |
|---|---|---|---|---|---|---|
| Deterministic geometric iteration | high | low-medium: board sizes and path equations | high | high | high | formula and boundary-case complexity |
| Full rectangle collision with segment intersection | high | medium: all board corners | medium | high | high | more code and runtime |
| Selected-corner collision simplification | medium | low | high | medium | medium | may miss edge cases if not justified |
| Simulation-only animation | low | medium | medium | medium | low | may produce visuals without proof |
| Black-box prediction / ML | very low | high | low | low | low | no training data and poor problem fit |

## Route Comparison

| Route | Description | Recommended use | Verification gate |
|---|---|---|---|
| Conservative route | Spiral state iteration + full rectangle collision + bisection for boundary time and pitch | Best default for new teams if time allows | compare selected tables and collision boundary stability |
| Moderate route | A163-style position/velocity iteration + targeted collision candidates after geometric proof | Good when proof of first-collision candidate is strong | test against full rectangle checks on sampled times |
| High-risk route | Direct continuous optimization over path and speed with all constraints | Only if team has robust computational geometry code | independent feasibility checker and runtime budget |

## Rejected Routes

- Do not start from an optimization model before defining state propagation.
- Do not use machine learning; there is no data-generating process or training target.
- Do not treat each question as independent. Q2/Q3/Q5 depend on Q1/Q4 state modules.
- Do not use only visual plots to prove no collision.

## Recommended Main Route For Similar Problems

1. Build a leading-state generator from the path equation.
2. Build follower-state iteration using rigid-link distances.
3. Build velocity propagation from differentiating the state constraints or from tangent/angle relations.
4. Build a collision feasibility checker over full board geometry.
5. Wrap the checker with bisection/root search for boundary events.
6. For piecewise paths, add a segment classifier and transition tests before solving final outputs.

## Minimum Feasibility Tests

| Test | Purpose |
|---|---|
| two-board toy chain on a simple curve | verify position iteration |
| finite-difference vs analytic speed on selected handles | verify velocity propagation |
| rectangle intersection on synthetic crossing/non-crossing cases | verify collision checker |
| pitch monotonicity spot check | verify scalar search is meaningful |
| segment boundary continuity test | verify Q4-style handoff |
