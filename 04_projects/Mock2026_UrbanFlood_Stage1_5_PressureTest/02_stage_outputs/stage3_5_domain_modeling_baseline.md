# Stage 3.5 Professional-Domain Modeling Baseline

Skill: `professional-domain-modeling-expert`

## 1. Professional Modeling Tone

- Domain: Urban drainage and waterlogging emergency response.
- Problem essence: Dynamic exceedance of drainage and storage capacity under a storm, combined with population and transportation exposure.
- Professional facts that shape modeling:
  - Urban waterlogging control should combine source reduction, drainage, storage, and emergency response.
  - Design rainfall should be represented as a temporal rainfall process, not only a total amount.
  - Pipe/pump capacity, ground storage, and drainage-cell connectivity constrain possible solutions.
  - Emergency measures have different mechanisms: pumps reduce water, barriers reduce inflow to underground space, traffic teams reduce exposure/disruption.
- Data meaning and unit constraints:
  - Area in km2 must be converted to m2.
  - Rainfall intensity in mm/h over interval duration becomes rainfall depth in m.
  - Discharge capacity in m3/s over interval duration becomes removable volume.
  - Storage in 10^4 m3 must be converted before recurrence.
- Main professional risks if generic models are used too early:
  - Weighted evaluation may rank cells without any physical water balance.
  - Optimization may allocate resources to population only, ignoring actual ponding depth.
  - A graph/route model may ignore storage, pipe capacity, and cell-specific hydrology.

## 2. Question-Level Domain Modeling Directions

| Question | Professional interpretation | Key domain variables | Mechanism or constraint | Formula or relation sketch | Recommended modeling direction | Formula-stacking risk | Next expert skill |
|---|---|---|---|---|---|---|---|
| Q1 | Risk is hazard multiplied by exposure and criticality | `h_max`, duration, `P_j`, road score, storage deficit | Risk should reflect physical ponding plus exposed people/roads | `Risk_j = w_h H(h_max) + w_d H(duration) + w_p P'_j + w_r R'_j` with sensitivity to weights | Evaluation with threshold grading informed by Q2 | Ranking directly from arbitrary weights without hydrology | `evaluation-modeling-expert` |
| Q2 | Waterlogging is a mass-balance exceedance problem | `i_t`, `A_j`, runoff coefficient, `Q_pipe`, `Q_pump`, `S_j`, `V_t` | Inflow exceeding outflow/storage accumulates as ponding | `V_{j,t+1}=max(0,V_{j,t}+C_j i_t A_j Δt-Q_out Δt-S_free)` with unit conversions | Mechanism recurrence / simulation | Using black-box prediction without observed depth data | `mechanism-modeling-expert`, `simulation-modeling-expert` |
| Q3 | Emergency response is discrete capacity/exposure reduction | mobile pump assignment, barrier count, traffic teams, risk reduction | Resources are integer-limited and effects differ by mechanism | Minimize `Σ exposure_j * residual_risk_j + λ resource_cost` subject to resource limits | Mixed-integer or enumerative optimization | Treating all resources as one generic score | `optimization-modeling-expert` |
| Q4 | Recommendation must compare scenarios under same storm | scenario outputs, residual depth/risk, road disruption | Scenarios must use comparable metrics | `Benefit_s = Risk_no_action - Risk_s` and robustness under higher rainfall | Scenario evaluation and decision table | Comparing scenarios with inconsistent indicators | `evaluation-modeling-expert`, `visualization-designer` |

## 3. Formula or Mechanism Sketches

| Sketch | Domain basis | Variables and units | Possible formula form | Required evidence | Risk |
|---|---|---|---|---|---|
| Effective runoff volume | Rainfall over catchment produces runoff depending on imperviousness | `i_t` mm/h, `A_j` m2, `Δt` h, runoff coefficient `C_j` | `I_{j,t}=C_j * (i_t/1000) * A_j * Δt` | Justified mapping from imperviousness to `C_j` | Overconfident runoff coefficient |
| Drainage outflow volume | Pipe and pump capacity cap removal | `Q_pipe`, `Q_pump` m3/s, `Δt` s | `O_{j,t}=min(V_{j,t}+I_{j,t}, (Q_pipe+Q_pump+Q_mobile)xΔt)` | Capacity table and deployment decision | Ignores downstream backwater |
| Ponding state recurrence | Storage fills before visible ponding | `S_j` m3, `V_j,t` m3 | `V_{pond,j,t}=max(0, V_raw - S_j)` | Effective storage assumptions | Double-counting storage |
| Risk grade | Hazard exposure and criticality | depth, duration, population, road score | weighted index plus threshold grading | Weight sensitivity | Arbitrary grading |
| Resource allocation | Emergency actions reduce hazard/exposure | integer resources | MIP or enumerative search | Resource effect assumptions | False precision |

## 4. Professionally Plausible vs Forced Routes

| Route or model idea | Domain fit | Why plausible or forced | Keep / revise / reject |
|---|---|---|---|
| Hydrologic balance -> risk evaluation -> resource optimization | High | Preserves rainfall-runoff-drainage mechanism and decision flow | Keep |
| Static AHP/TOPSIS risk ranking only | Medium-low | Useful baseline but ignores time-varying ponding | Revise |
| LSTM ponding prediction | Low | No historical depth series in synthetic data | Reject |
| Generic shortest path traffic model | Low-medium | Traffic team allocation matters, but no road network or flow data | Reject for main route |
| Mixed-integer resource allocation using residual risk | High | Matches discrete resources and scenario comparison | Keep |

## 5. Handoff to Modeling Idea Analyzer

- Professional constraints that must be preserved:
  - Use rainfall process, not only total rainfall.
  - Preserve units and volume/discharge conversion.
  - Separate physical hazard reduction from exposure/disruption reduction.
  - Avoid arbitrary resource effectiveness without sensitivity.
- Candidate modeling directions:
  - Conservative: Q2 simplified water-balance recurrence, Q1 weighted risk, Q3 greedy or enumerative allocation.
  - Moderate innovation: Q2 dynamic recurrence feeding Q1/Q3, Q3 integer optimization, Q4 robustness under rainfall increase.
  - High-risk: simplified hydraulic network coupling with downstream backwater, if enough topology is added.
- Directions that should not be used:
  - Pure machine learning prediction without observed training data.
  - Risk ranking based only on population.
  - Traffic network optimization without road network data.
- Evidence needed before route commitment:
  - Assumed runoff coefficient mapping.
  - Effective ponding area for depth conversion.
  - Resource effect assumptions and sensitivity.

## Stage 3.5 Checkpoint

Decision: Accepted.

Reason: The modeling baseline provides professional formulas and constraints before generic model selection. It identifies forced routes and gives clear handoff to Stage 4.
