# Stage 4 Modeling Ideas

Skill: `modeling-idea-analyzer`

## 1. Modeling Essence

The problem is a coupled urban waterlogging decision problem: a rainfall-runoff-drainage mechanism generates physical hazard, risk evaluation translates hazard and exposure into priorities, and resource optimization selects emergency actions under discrete constraints.

## 2. Question-Level Model Options

| Question | Candidate model | Core formula or algorithm | Function in solution | Inputs | Outputs | Advantage | Main risk | Decision |
|---|---|---|---|---|---|---|---|---|
| Q1 | Weighted risk index with threshold grading | `Risk=w_h H+w_d D+w_p P+w_r R` | Rank and grade cells | Q2 depth/duration, exposure, road score | Risk index and grade | Clear and paper-friendly | Weight arbitrariness | Keep as baseline |
| Q1 | Entropy/TOPSIS evaluation | Normalized matrix + entropy weights + closeness | Alternative ranking | Indicators from Q2 and exposure | Ranking and sensitivity | More objective weighting | May look mechanical and hide domain meaning | Branch only |
| Q2 | Dynamic water-balance recurrence | `V_{t+1}=max(0,V_t+I_t-O_t-S_free)` | Estimate ponding evolution | Rainfall, area, runoff coefficient, storage, capacity | Depth, duration, peak time | Domain-faithful and explainable | Simplifies hydraulics | Keep |
| Q2 | SWMM-like detailed hydraulic simulation | Network hydraulic routing | More realistic drainage simulation | Pipe topology, elevations, roughness | Node depth and flow | Professional realism | Data unavailable | Reject for this mock task |
| Q3 | Integer resource allocation | Minimize residual weighted risk under resource constraints | Allocate pumps/barriers/teams | Q1/Q2 outputs, resources | Allocation plan | Matches discrete resources | Resource effect assumptions | Keep |
| Q3 | Greedy high-risk-first allocation | Sort by risk and assign resources | Baseline comparison | Q1 risk ranking | Simple plan | Transparent baseline | May waste resources on low-effect cells | Keep as baseline |
| Q4 | Scenario comparison table | `Benefit=Risk_no_action-Risk_s` | Compare response plans | Q1-Q3 outputs | Recommendation | Clear paper evidence | Depends on same metric consistency | Keep |

## 3. Candidate Routes

### Route A: Conservative and Stable

- Core idea: Simplified Q2 water-balance recurrence, Q1 weighted risk index, Q3 greedy allocation, Q4 scenario table.
- Model choice reason: It directly answers all questions with clear formulas and low implementation risk.
- Horizontal advantage: Better than pure static evaluation because it includes drainage balance.
- Question-chain fit: Q2 feeds Q1 and Q3; Q3 feeds Q4.
- Innovation value: Low; mostly reliable baseline.
- Required data: Provided synthetic tables plus assumed runoff coefficient mapping.
- Risks: Greedy allocation may not be globally best.
- Minimum feasibility test: Compute one interval manually and verify unit conversion.

### Route B: Moderate Innovation

- Core idea: Dynamic water-balance recurrence, risk evaluation using depth/duration/exposure, integer optimization for emergency resources, scenario robustness under rainfall +20%.
- Model choice reason: It preserves professional hydrologic logic while adding decision optimization.
- Horizontal advantage: Improves over greedy allocation by considering resource effect and constraints.
- Question-chain fit: Strong; Q2 state variables drive Q1/Q3/Q4.
- Innovation value: Moderate; mechanism-to-optimization route improves realism and paper value.
- Required data: Same as synthetic data plus defensible resource effect assumptions.
- Risks: Resource effect coefficients need sensitivity analysis.
- Minimum feasibility test: Compare optimized allocation with greedy allocation on residual risk.

### Route C: High-Risk High-Reward

- Core idea: Add downstream coupling and queue/backwater effect between cells before optimizing resources.
- Model choice reason: Downstream C receives flow from A/B/D, so coupling may be realistic.
- Horizontal advantage: Captures network effects missed by independent cells.
- Question-chain fit: Strong if topology and hydraulic assumptions are credible.
- Innovation value: High, but data-limited.
- Required data: More precise elevations, conduit capacity, downstream water levels.
- Risks: May become false precision because topology is synthetic and incomplete.
- Minimum feasibility test: Add one coupling coefficient and test sensitivity; abandon if results are unstable.

## 4. Route Comparison

| Route | Model choice reason | Horizontal advantage | Innovation level | Question-chain fit | Data demand | Implementation difficulty | Validation plan | Paper presentation value | Main failure risk | Fallback | Decision |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Conservative | Directly answers all questions | Includes mechanism unlike pure ranking | Baseline | Good | Low | Low | Manual unit check + scenario sanity | Medium | Greedy allocation weak | None needed | Keep |
| Moderate innovation | Mechanism feeds optimization | Better than greedy and still explainable | Moderate | Strong | Medium | Medium | Compare against greedy + rainfall sensitivity | High | Resource effect assumptions | Conservative route | Select |
| High-risk high-reward | Adds downstream coupling | More realistic if data supports it | High | Strong but fragile | High | High | Coupling sensitivity | High | False precision | Moderate route | Branch only |

## 5. Technical Route Sketch

| Question | Selected or candidate model | Core formula or algorithm | Input | Output | Downstream use | Expected figure/table | Minimum verification |
|---|---|---|---|---|---|---|---|
| Q1 | Weighted risk index with sensitivity | Weighted normalized hazard/exposure score | Q2 depth/duration, population, road score | Risk rank and grade | Objective coefficients for Q3; scenario metric for Q4 | Risk map/table | Weight perturbation |
| Q2 | Dynamic water balance | Inflow-outflow-storage recurrence | Rainfall, area, imperviousness, capacities | Depth, duration, peak time | Q1 hazard and Q3 residual risk | Depth-time curves | Unit and mass-balance check |
| Q3 | Integer optimization plus greedy baseline | Min residual risk subject to resource limits | Q1/Q2 outputs, resources | Allocation plan | Q4 scenario comparison | Allocation table | Compare with greedy |
| Q4 | Scenario comparison | Benefit and residual risk table | Q1-Q3 outputs | Final recommendation | Paper conclusion | Scenario table | Same metric across scenarios |

## 6. Unsuitable Models

| Model or route | Why it is tempting | Why it is unsuitable |
|---|---|---|
| LSTM or deep learning prediction | Sounds advanced | No historical training data or observed water depth |
| Pure AHP/TOPSIS only | Easy to write | Does not explain ponding mechanism |
| Detailed hydraulic simulation as main route | Professional-looking | Missing pipe topology, elevation, roughness, calibration |
| Traffic network optimization | Relevant to road disruption | No road network or traffic demand data |

## 7. Recommendation

- Main route: Route B, dynamic water-balance recurrence -> depth/duration risk index -> integer resource allocation -> scenario comparison.
- Backup route: Route A, same mechanism but greedy allocation.
- Branch route: Route C only if topology/coupling assumptions are added and sensitivity is stable.
- Next skills: `mechanism-modeling-expert`, `evaluation-modeling-expert`, `optimization-modeling-expert`, `model-feasibility-tester`.

## Stage 4 Checkpoint

Decision: Branch.

Reason: Route B should be the main route, Route A should remain as fallback, and Route C should remain as a high-risk branch only if more topology evidence is added.
