# Stage 1 Problem Understanding

Skill: `problem-understanding-researcher`

## 1. Problem Reading Summary

- Real-world background: A synthetic medium-sized city has recurring urban waterlogging during short-duration heavy rainfall. The task concerns drainage cells, low-lying junctions, pipe/pump capacity, and emergency resources.
- Core task: Evaluate flood risk, estimate rainfall-runoff and ponding behavior, allocate emergency resources, and compare response scenarios.
- Final deliverables: Risk grades, mechanism formulas, resource allocation plan, scenario comparison, and final recommendation.
- Data and attachments: Synthetic catchment table, synthetic rainfall hyetograph, and synthetic emergency resource table.
- Required output files or formats: Tables and formula descriptions in this pressure test; no official workbook or code artifact is required.
- Time, space, unit, or policy constraints: 3-hour storm, six drainage cells, runoff/drainage in m3/s or m3 per interval, ponding depth in m, and emergency resources limited by quantity and deployment rules.

## 2. Question-by-Question Requirement Table

| Question | What it asks | Preliminary modeling direction | Input available | Output required | Hidden constraints | Success criterion |
|---|---|---|---|---|---|---|
| Q1 | Evaluate waterlogging risk for each cell | evaluation + classification | Catchment, exposure, road importance, rainfall scenario | Risk index, grade, driver explanation | Risk index must be physically interpretable and not only weighted by population | Ranking reflects exposure, drainage deficit, storage, and critical-road impact |
| Q2 | Estimate runoff, drainage, ponding volume/depth over time | mechanism analysis + simulation | Rainfall hyetograph, area, impervious ratio, storage, pipe/pump capacity | Recurrence formulas, peak depth, peak time, sensitivity | Unit conversion and storage balance must be explicit | Ponding estimates follow rainfall-runoff-drainage balance |
| Q3 | Allocate pumps, barriers, and traffic-control teams | optimization + resource allocation | Q1/Q2 risk outputs, resource quantities, cell attributes | Decision variables, objective, constraints, allocation plan | Resource effects must map to risk/depth/road disruption, not arbitrary scores | Plan reduces severe exposure better than a naive rule |
| Q4 | Compare response scenarios and recommend plan | scenario analysis + decision evaluation | Outputs of Q1-Q3 | Scenario table, reduction estimate, final recommendation | Scenario results must be comparable under same storm and metrics | Recommendation includes limits and rollback conditions |

## 3. Background and Literature Notes

| Source | Source type | Key information | Modeling implication | Reliability |
|---|---|---|---|---|
| 国办发〔2021〕11号《加强城市内涝治理的实施意见》 | State Council policy guidance | Urban flooding governance should use system methods and combine source reduction, drainage, storage, and emergency response | Model should not only rank risk; it should preserve drainage, storage, and emergency dimensions | High |
| “十四五”城市排水防涝体系建设行动计划 | MOHURD/NDRC/MWR action plan | Emphasizes drainage system construction, weak-point treatment, and city-specific implementation | Q3 resource allocation should target weak cells and critical nodes | High |
| 城市暴雨强度公式编制和设计暴雨雨型确定技术导则 | Technical guide by MOHURD/CMA | Design rainfall should be based on intensity-duration-frequency and rainfall profile analysis | Q2 should treat rainfall hyetograph as a time-varying input rather than a single total rainfall | High |
| 海绵城市建设技术指南 | MOHURD technical guide | Low-impact development and source control reduce runoff and delay peak flow | E park-sponge cell should have different runoff behavior from highly impervious cells | High |

## 4. Modeling Implications Without Model Selection

- Variables likely needed: rainfall intensity, interval rainfall, catchment area, impervious ratio, runoff coefficient, pipe discharge capacity, pump capacity, storage volume, ponding volume, ponding depth, population exposure, road importance, resource allocation variables.
- Constraints likely needed: nonnegative ponding volume, drainage cannot exceed available water or capacity, at most one mobile pump per cell, barrier/team deployment limits, scenario consistency.
- Data gaps: no elevation grid, no pipe network topology beyond downstream labels, no real rainfall frequency, no observed water depth, no traffic flow data.
- Domain assumptions to verify: runoff coefficient mapping from impervious ratio, cell effective ponding area, pump effect on depth, barrier effect on underground-space risk, traffic team effect on disruption.
- Possible task types, without committing to models: evaluation, hydrologic balance, dynamic simulation, mixed-integer allocation, scenario comparison, visualization.

## Stage 1 Checkpoint

Decision: Accepted.

Reason: Every question has a target, preliminary modeling direction, input, output, hidden constraint, and success criterion. The workflow can enter Stage 2.
