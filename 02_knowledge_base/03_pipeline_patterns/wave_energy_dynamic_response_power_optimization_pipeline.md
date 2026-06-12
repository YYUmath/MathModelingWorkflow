# Wave Energy Dynamic Response Power Optimization Pipeline

| Field | Value |
|---|---|
| pipeline_id | wave_energy_dynamic_response_power_optimization_pipeline |
| source_case | `02_knowledge_base/01_case_studies/CUMCM_2022_A_case_study.md` |
| contest | CUMCM |
| maturity | validated_reference |
| evidence_count | 1 |
| source_cases | `CUMCM_2022_A_case_study` |
| validation_evidence | `06_outputs/mock_judging_2022_abc_first_pass.md`; `06_outputs/tables/cumcm_2022_a_wave_synthetic/reproduction_report.md` |
| should_update_after_more_cases | yes, before `reusable_template` or `stable_pipeline` promotion |

## 1. Why This Pattern Is Worth Storing

This pipeline captures a reusable mechanism-to-optimization chain:

```text
physical excitation
-> dynamic response model
-> numerical state solver
-> energy or power objective
-> damping or design parameter optimization
-> artifact export and validation
```

The pattern is useful for mechanism-based design problems where the final decision is not a direct prediction but an optimized physical parameter.

## 2. Applicable Problem Features

Use this pattern when:

1. the problem gives physical parameters, excitation terms, damping/stiffness/inertia, or force/torque laws;
2. the required result includes dynamic states over time;
3. the final objective is average power, work, efficiency, or another function of simulated states;
4. parameter optimization must be justified through model outputs;
5. output templates or selected time-point tables are required.

## 3. Unsuitable Problems

Do not use this pattern when:

1. no physical mechanism is given or defensible;
2. data-driven forecasting is the main task;
3. the objective is a static score or ranking unrelated to dynamic states;
4. model parameters cannot be identified or reasonably assumed;
5. the time series is only decorative and not used in the final decision.

## 4. Recommended Main Pipeline

```text
1. Source and parameter audit
2. Coordinate and state-variable definition
3. Force/torque balance and ODE construction
4. Numerical or analytical solution of dynamic response
5. Required time-series artifact export
6. Instantaneous power and average-power objective
7. Parameter optimization with baseline comparison
8. Sensitivity or physical sanity validation
9. Paper conclusion tied to artifacts and code outputs
```

## 5. Conservative Route

| Stage | Method | Advantage | Risk |
|---|---|---|---|
| Dynamic model | Newton-law ODE with clearly defined variables | Interpretable and close to official mechanism | Formula derivation must be careful. |
| Solver | Verified ODE solver or RK4 with step-size check | Reproducible | Runtime may increase if embedded in optimization. |
| Optimization | Grid search, golden-section, or deterministic low-dimensional search | Easy to explain and verify | May be slower for multi-parameter nonlinear cases. |
| Validation | Period sanity check and parameter perturbation | Directly tied to physics | Does not prove full correctness. |

## 6. Moderate Innovation Route

| Stage | Method | Advantage | Risk |
|---|---|---|---|
| Dynamic model | ODE plus analytical steady-state treatment where possible | Strong paper presentation | Algebra may be hard and OCR/source formulas must be checked. |
| Optimization | Hybrid theoretical baseline plus numerical refinement | Balances rigor and computation | Requires clear interface between theory and simulation. |
| Validation | Compare solver output with analytical special case | Stronger verification | Only available for simplified damping forms. |

## 7. High-risk High-reward Route

| Stage | Method | Advantage | Risk |
|---|---|---|---|
| Dynamic model | Full coupled nonlinear heave-pitch model | Richer physical realism | High derivation and implementation risk. |
| Optimization | Global heuristic search over coupled parameters | Can handle nonlinear objectives | May become decorative if no baseline or convergence check is provided. |
| Validation | Multi-parameter sensitivity and artifact replay | Strong if implemented well | Time-consuming and easy to overstate. |

## 8. Subproblem-to-stage Mapping

| Subproblem role | Pipeline stage | Input | Output |
|---|---|---|---|
| Dynamic simulation | ODE construction and solver | physical parameters, excitation, damping form | state time series |
| Artifact generation | Result export | state time series and official template schema | filled workbook or export table |
| Design optimization | Average-power objective | state time series, damping parameters | optimal parameter values |
| Validation | Sanity/sensitivity checks | solver outputs and key parameters | confidence and limitation statement |

## 9. Model Interface Table

| Previous stage | Output | Next stage | Interface requirement |
|---|---|---|---|
| Parameter audit | parameter table | ODE model | correct frequency row, units, and signs |
| ODE model | state derivatives | solver | explicit first-order system or validated solver form |
| Solver | state time series | power objective | relative velocity or angular velocity must be available |
| Power objective | average power by parameter | optimizer | objective and interval must be fixed |
| Optimizer | best parameter and output value | paper conclusion | include validation and avoid overclaim |

## 10. Risks of Blind Imitation

1. Copying a heuristic algorithm without deriving the objective.
2. Treating OCR appendix code as runnable code.
3. Reporting optimal values without checking the official result templates.
4. Ignoring theoretical analysis when the linear case has exploitable structure.
5. Extending a heave-only model to coupled motion without correct coordinates and inertia terms.

## 11. Minimum Feasibility Test

Before using this route formally:

1. implement the simplest linear-damping ODE;
2. compare RK4 output against a library solver or analytical steady-state check;
3. compute average power for a small grid of damping values;
4. verify that the optimum is not a numerical artifact of the time window or step size;
5. export at least one official template-compatible table.

## 12. Maturity Note

This pattern is a validated reference, not a stable pipeline.

Validation evidence:

1. one official-source case study: `CUMCM_2022_A_case_study`;
2. one first-pass mock-judging review: `06_outputs/mock_judging_2022_abc_first_pass.md`;
3. one synthetic heave-only ODE-to-power feasibility run: `06_outputs/tables/cumcm_2022_a_wave_synthetic/reproduction_report.md`.

What the synthetic run validates:

1. a parameter table can feed an explicit heave-only ODE;
2. fixed-step RK4 can be checked against `scipy.integrate.solve_ivp`;
3. relative velocity can feed an instantaneous and average-power objective;
4. a damping grid can produce a traceable baseline optimum;
5. step-size and averaging-window sensitivity can be recorded before using the result in a paper.

Important boundary:

The synthetic run does not reproduce A001's exact formulas, official result workbooks, appendix code, or reported numerical optima. It supports `validated_reference`, but not `reusable_template`, `stable_pipeline`, or `SKILL.md` rule promotion.
