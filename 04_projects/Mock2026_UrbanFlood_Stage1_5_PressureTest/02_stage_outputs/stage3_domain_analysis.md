# Stage 3 Domain Analysis

Skill: `domain-knowledge-analyst`

## 1. Domain Background

Urban waterlogging is not only a statistical ranking problem. Authoritative guidance frames it as a system involving source reduction, drainage network discharge, storage and detention, emergency response, and coordination between drainage infrastructure and surrounding water systems.

For this synthetic problem, the relevant domain boundary is a simplified urban drainage-cell system under a 3-hour storm.

## 2. Real-World Essence

The core real-world issue is whether rainfall-generated runoff exceeds the combined capacity of ground storage, pipe drainage, pump drainage, and emergency response. Risk is high when excess water appears in cells with high population exposure, critical road nodes, low storage, high imperviousness, or weak drainage.

## 3. Modeling Objects

- Drainage cells A-F.
- Rainfall hyetograph.
- Runoff generation by imperviousness and rainfall intensity.
- Drainage capacity from pipes and pumps.
- Ponding volume and depth.
- Emergency resources: pumps, barriers, traffic-control teams.
- Exposure: population and road importance.

## 4. Decision Objectives

- Identify high-risk cells.
- Estimate depth/duration/peak-time behavior.
- Allocate resources to reduce severe exposure and protect critical roads.
- Provide an interpretable scenario recommendation.

## 5. Variable Table

| Variable or indicator | Real-world meaning | Possible unit | Role in modeling | Notes |
|---|---|---|---|---|
| `i_t` | rainfall intensity in interval t | mm/h | external forcing | Synthetic hyetograph |
| `A_j` | catchment area of cell j | km2 or m2 | converts rainfall depth to volume | Must convert units |
| `rho_j` | impervious ratio | dimensionless | controls runoff coefficient | Higher means faster runoff |
| `S_j` | ground depression/storage capacity | m3 | buffers water before ponding | Synthetic table gives 10^4 m3 |
| `Q_pipe,j` | pipe drainage capacity | m3/s | base drainage outflow | Capacity limit |
| `Q_pump,j` | fixed pump capacity | m3/s | extra drainage outflow | Can be augmented by mobile pumps |
| `V_j,t` | ponding volume | m3 | state variable | Nonnegative |
| `h_j,t` | ponding depth | m | risk indicator | Requires effective ponding area assumption |
| `P_j` | exposed population | persons or 10^4 persons | risk exposure | For Q1/Q3 |
| `R_j` | road importance | 1-5 | risk exposure | For Q1/Q3 |

## 6. Domain Constraints

- Drainage outflow cannot exceed available water plus inflow in a time interval.
- Pipe and pump capacities are upper bounds, not guaranteed full removal if upstream water is insufficient.
- Mobile pumps are discrete resources and cannot be assigned fractionally in a real emergency plan.
- Barriers mainly reduce underground-space/entry risk, not rainfall-runoff generation.
- Traffic-control teams reduce exposure/disruption, not physical ponding depth.
- Downstream concentration toward C can create coupled risk; treating cells as independent is a simplification.

## 7. Mechanism Relationships

| Relationship | Explanation | Possible model | Risk |
|---|---|---|---|
| Rainfall to runoff | Rainfall depth over area generates runoff depending on imperviousness and losses | runoff coefficient or effective rainfall relation | Coefficient mapping may be arbitrary |
| Runoff to ponding | Inflow minus drainage and storage creates ponding volume | mass-balance recurrence | Unit errors can dominate |
| Drainage capacity | Pipe/pump capacities cap outflow | capacity-constrained outflow | Ignores surcharge/backwater |
| Risk exposure | Depth/duration plus population/road importance creates risk | weighted risk or threshold grade | Weights can hide assumptions |
| Emergency allocation | Pumps reduce water volume, barriers/teams reduce exposure/disruption | discrete optimization | Effects may be hard to quantify |

## 8. Modeling Implications

- Q2 should precede or at least inform Q1; a purely static risk score would ignore the rainfall-drainage mechanism.
- Q1 should combine physical hazard and exposure, not only population.
- Q3 should use Q2 depth/duration and Q1 exposure to define objective coefficients.
- Q4 should compare scenarios under the same storm and risk metrics.

## 9. Need for Professional-Domain Modeling Expert

Yes. The problem needs `professional-domain-modeling-expert` because generic evaluation/optimization would likely miss hydrologic balance, unit conversion, drainage capacity, storage, downstream coupling, and the professional distinction between physical hazard reduction and exposure/disruption reduction.

## 10. Knowledge Gaps

- No real city terrain or elevation.
- No pipe network hydraulic model.
- No observed water depth calibration.
- No official local rainfall intensity formula.
- No traffic flow or underground-space data.

## Stage 3 Checkpoint

Decision: Accepted.

Reason: Domain variables, mechanisms, constraints, and professional modeling implications are clear enough to enter Stage 3.5.
