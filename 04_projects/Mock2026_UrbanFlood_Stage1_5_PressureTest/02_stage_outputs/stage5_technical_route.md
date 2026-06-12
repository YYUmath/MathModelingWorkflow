# Stage 5 Technical Route

Skill: `pipeline-pattern-matcher`

## 1. Recommended Main Pipeline

Main route:

Synthetic storm and drainage-cell data -> dynamic water-balance recurrence -> depth/duration/exposure risk index -> integer emergency resource allocation -> scenario comparison and recommendation.

## 2. Three Candidate Routes

| Route | Overall idea | Why the model chain fits | Comparative advantage | Innovation contribution | Subproblem connection | Feasibility and time risk | Paper value | Fallback |
|---|---|---|---|---|---|---|---|---|
| Conservative baseline | Water balance + weighted risk + greedy allocation | Preserves basic hydrologic logic | More professional than pure ranking | Low | Q2 feeds Q1/Q3/Q4 | Low | Medium | None |
| Moderate innovation | Water balance + risk sensitivity + integer optimization + scenario robustness | Matches physical hazard and discrete emergency decision | Better than greedy allocation | Mechanism-to-optimization link | Strong | Medium | High | Conservative route |
| High-risk high-reward | Add downstream coupling/backwater before optimization | More realistic for C receiving upstream cells | Captures network effect | Coupled hydrologic decision model | Strong but assumption-heavy | High | High if stable | Moderate route |

## 3. Question-Level Technical Route

| Question | Selected model | Core formula or algorithm | Function | Input | Output | Downstream use | Figure/table plan | Verification gate | Fallback |
|---|---|---|---|---|---|---|---|---|---|
| Q1 | Depth-duration-exposure risk index | `Risk_j=w_hH(h_max)+w_dH(duration)+w_pP'_j+w_rR'_j` | Rank/grade flood risk | Q2 depth/duration; population; road score | Risk index and grade | Q3 objective coefficients; Q4 scenario metric | Risk ranking table; driver bar chart | Weight sensitivity and grade threshold check | Static exposure score |
| Q2 | Dynamic water-balance recurrence | `V_{t+1}=max(0,V_t+C_j(i_t/1000)A_jΔt-O_jΔt-S_free)` | Estimate ponding depth and timing | Rainfall, area, imperviousness, storage, pipe/pump capacity | Depth, duration, peak time, drainage deficit | Q1 hazard; Q3 residual risk | Depth-time curves; peak depth table | Unit conversion and mass-balance check | Single-peak volume estimate |
| Q3 | Integer resource allocation | Minimize residual risk subject to pump/barrier/team limits | Allocate emergency resources | Q1/Q2 indicators; resource table | Allocation plan | Q4 scenario comparison | Allocation matrix; residual risk table | Compare to greedy high-risk-first rule | Greedy allocation |
| Q4 | Scenario comparison | `Benefit_s=Risk_0-Risk_s`; robustness under rainfall increase | Select final response plan | Q1-Q3 outputs | Recommendation and limits | Final paper conclusion | Scenario comparison table | Same storm and metric across scenarios | Recommend conservative plan |

## 4. Internal Handoff Table

| Previous stage | Output | Next stage | Use |
|---|---|---|---|
| Q2 mechanism | depth, duration, peak time | Q1 risk | hazard indicators |
| Q1 risk | risk grade and exposure | Q3 optimization | objective coefficients |
| Q3 allocation | resource placement and residual risk | Q4 scenario | response scenario result |
| Q4 comparison | benefit and remaining risk | paper conclusion | final recommendation |

## 5. Risks and Rejected Routes

| Route or model | Decision | Reason |
|---|---|---|
| Pure weighted evaluation without Q2 | Reject | Does not preserve hydrologic mechanism |
| Deep learning prediction | Reject | No training data |
| Detailed hydraulic model | Reject for main route | Missing topology/elevation/calibration |
| Downstream coupling route | Branch | Professional but assumption-heavy |

## 6. Selected Route Decision

- Selected main route: Moderate innovation route.
- Main reason: It uses professional hydrologic balance to produce physical hazard metrics, then converts them into risk and resource decisions.
- Innovation claim: Mechanism-to-optimization coupling, not algorithm complexity.
- Evidence needed to support the claim: unit check, mass-balance check, weight sensitivity, greedy-vs-optimization comparison, rainfall +20% robustness.
- Backup route: Conservative route.
- Conditions for switching to backup: optimization objective effects are too arbitrary, resource effect assumptions fail sensitivity, or time is insufficient.

## Stage 5 Checkpoint

Decision: Accepted.

Reason: The route is concrete enough for Stage 6 expert modeling. Each question has model, formula/algorithm, input, output, downstream use, verification gate, and fallback.
