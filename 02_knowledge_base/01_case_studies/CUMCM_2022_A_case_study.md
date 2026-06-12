---
case_id: CUMCM_2022_A_A001
source_problem_statement: 00_raw_papers/CUMCM_2022_A/CUMCM_2022_A_problem_statement.txt
source_paper: 00_raw_papers/CUMCM_2022_A/A001_official_paper_ocr.txt
source_attachments: 00_raw_papers/CUMCM_2022_A/problem_attachment_cn/
source_result_files: not_available
source_code_or_supplement: OCR appendix snippets only
competition: CUMCM
year: 2022
problem: A
award: official excellent paper display
domain_tags: [wave_energy, marine_energy, mechanical_dynamics]
task_tags: [mechanism_modeling, differential_equation, parameter_optimization, numerical_simulation, artifact_output]
pipeline_tags: [dynamic_model_to_power_optimization]
transferability: medium-high
risk_of_blind_imitation: medium-high
problem_fit_confidence: high
evidence_confidence: medium
analysis_confidence: medium-high
---

# CUMCM 2022 A Full-Problem Case Study

## 0. Input Completeness Check

| Item | Exists? | Readable or verifiable? | Notes |
|---|---|---|---|
| Official problem statement | yes | yes | Official A-problem PDF extracted to `CUMCM_2022_A_problem_statement.txt`; text is readable. |
| Excellent paper | yes | yes, via OCR | A001 official display page contains 37 image pages OCRed with `paddleocr-local`. |
| Attachments or datasets | yes | existence verified | `附件1.gif`, `附件2.gif`, `附件3.xlsx`, `附件4.xlsx` exist. Workbook schema audit remains pending. |
| Official result templates | yes | existence verified | `result1-1.xlsx`, `result1-2.xlsx`, `result3.xlsx` exist. |
| Paper result files | no | no | No separate submitted result workbooks were found on the official display page. |
| Code or supplementary materials | appendix snippets | OCR only | A001 appendix code is visible but OCR-corrupted; do not treat as runnable source. |
| Text extraction status | mixed | usable | Problem PDF text is clean; paper and guidance are image OCR. |
| Scanned paper status | image-based display | medium-high readability | Formulas, tables, and code require image checks before reproduction. |

Scanned-paper note:

- Reading method: official display images downloaded and OCRed with `paddleocr-local`.
- Verifiable page range: A001 pages 1-37; official guidance pages 1-12.
- Unverified content: exact formulas, dense tables, appendix MATLAB-like code, and submitted result workbooks.
- Confidence reduction reason: OCR noise affects mathematical notation and code operators; official result files are unavailable.

## 1. Official Problem Requirements

The official problem asks teams to model and optimize a wave-energy device composed of a floater, oscillator, axis, and PTO system.

The four required tasks are:

| Subproblem | Official requirement | Required output artifact |
|---|---|---|
| Q1 | Build a heave-only floater-oscillator motion model and compute displacement/velocity time series for constant and nonlinear linear-damper cases. | `result1-1.xlsx`, `result1-2.xlsx`, selected values at 10, 20, 40, 60, and 100 s. |
| Q2 | Optimize linear-damper parameters for maximum average PTO output power under constant and nonlinear damping forms. | Maximum power and optimal damping parameters. |
| Q3 | Build a coupled heave and pitch model with both linear and rotational damping, then compute motion time series. | `result3.xlsx`, selected values at 10, 20, 40, 60, and 100 s. |
| Q4 | Optimize both linear and rotational damping coefficients for maximum average output power in the heave-pitch case. | Maximum power and corresponding damping coefficients. |

The problem is mechanism-first: parameters from official attachments feed dynamic equations; dynamic responses feed average power; average power feeds damping optimization.

## 2. Paper's Interpretation of the Problem

A001 interprets the problem as a coupled mechanical-dynamics modeling and single-objective parameter-optimization task.

The paper's main route is:

```text
force/torque analysis
-> heave and pitch ODE construction
-> fourth-order Runge-Kutta discretization
-> time-series simulation
-> trapezoidal approximation of average power
-> genetic algorithm search for damping parameters
-> model and reliability checks
```

The abstract reports:

- Q2 constant-damping maximum average power: 229.6819 W, optimal linear damping coefficient 37639.
- Q2 nonlinear-damping maximum average power: 230.0163 W, coefficient 81478, exponent 0.3377.
- Q4 maximum average power: 316.5807 W, optimal linear damping coefficient 58944, optimal rotational damping coefficient 98227.

These numbers are A001 paper claims and have not been independently reproduced.

## 3. Official Problem vs Paper Response

| Official requirement | Paper response | Fully addressed? | Evidence source | Risk |
|---|---|---|---|---|
| Q1 heave-only model and time-series results for two damping cases | Builds Newton-law heave model, solves with RK4, reports figures/tables and appendix code. | mostly | A001 OCR pages 5-10, appendix pages 24-28 | Submitted `result1-*.xlsx` unavailable; OCR code not runnable. |
| Q2 optimize constant and nonlinear damping for maximum average power | Defines average-power objective, uses trapezoidal approximation and genetic algorithm; reports optimum values. | yes as author route | A001 OCR pages 10-13 | Official guidance suggests stronger theoretical analysis for linear damping; numerical values not reproduced. |
| Q3 heave-pitch model and time-series results | Builds heave-pitch model and solves with RK4; appendix code appears. | mostly | A001 OCR pages 13-18, appendix pages 30-34 | Official guidance says heave-pitch modeling had many errors in submissions; A001 formulas need image/code verification. |
| Q4 optimize linear and rotational damping | Defines double-damping average-power model and uses genetic algorithm; reports optimum. | yes as author route | A001 OCR pages 18-20 | Rotational damping influence is said to be small; search quality and numerical optimum are unverified. |
| Required workbook outputs | Appendix lists code/result-style outputs but official display has no submitted workbooks. | unable to verify | source packet; A001 appendix OCR | Cannot claim body tables match official result templates. |
| Result analysis and validation | Includes model test, reliability test with parameter perturbation, model pros/cons. | partially | A001 OCR pages 21-22 | Validation is useful but not enough to verify all outputs. |

## 4. Artifact Verification

| Required artifact | Official template exists? | Paper result file exists? | Body-result consistency verified? | Evidence | Confidence impact |
|---|---|---|---|---|---|
| `result1-1.xlsx` | yes | no | no | official A attachment directory | Q1 table/template consistency unverified. |
| `result1-2.xlsx` | yes | no | no | official A attachment directory | Q1 nonlinear-damping results unverified. |
| `result3.xlsx` | yes | no | no | official A attachment directory | Q3 time-series results unverified. |
| A001 appendix code | not official template | OCR snippets only | no | A001 OCR pages 24-37 | Useful for tracing workflow, not accepted as runnable code. |
| Official guidance | yes | not applicable | not applicable | `CUMCM_2022_A_official_guidance_note.md` | Raises confidence in route-level audit. |

## 5. Evidence Confidence

| Claim or section | Evidence source | Verification status | Confidence | Limitation |
|---|---|---|---|---|
| Official task and required outputs | Official problem PDF text | verified | high | Workbook schema not yet audited. |
| A001 uses ODE + RK4 route | A001 OCR model and appendix sections | readable | medium-high | Exact equations have OCR noise. |
| A001 uses genetic algorithm for optimization | A001 OCR Q2/Q4 sections and appendix | readable | medium-high | Original code not runnable from OCR. |
| A001 reported optimal powers and coefficients | A001 abstract and result sections | paper-body claim | medium | Not independently reproduced. |
| Official guidance emphasizes theoretical analysis and concrete optimization models | Official guidance OCR | readable | medium-high | Exact formula OCR has noise. |
| A001 submitted workbooks match paper | missing submitted files | not verified | low | Do not use as artifact-level evidence. |

## 6. Problem Background and Real-World Essence

The problem concerns a wave-energy conversion device. The real-world essence is a dynamic energy conversion chain:

```text
wave excitation
-> floater and oscillator motion
-> relative displacement/velocity through PTO
-> damping work
-> average output power
-> damping design choice
```

The mathematical essence is mechanism-based dynamic modeling with parameter optimization. It is not a pure prediction, evaluation, or black-box optimization problem.

## 7. Overall Objective

Build physically interpretable motion equations for the wave-energy device and determine damping parameters that maximize average PTO output power while also generating required time-series artifacts.

## 8. Subproblem Decomposition

| Subproblem | Official requirement | Paper's mathematical task | Input | Output | Later use |
|---|---|---|---|---|---|
| Q1 | Heave-only time-series simulation under two damping laws | Two-degree heave ODE + RK4 simulation | official hydrodynamic and physical parameters; damping settings | heave displacement/velocity of floater and oscillator | Provides motion solver for Q2 power optimization. |
| Q2 | Find optimal damping for heave-only maximum average power | Average-power objective + parameter search | Q1 solver; power definition; damping ranges | maximum power and optimal damping parameters | Establishes damping-design framework. |
| Q3 | Heave-pitch time-series simulation | Four-degree or coupled heave-pitch ODE + RK4 simulation | official parameters; constant linear and rotational damping | heave/pitch displacement and velocity series | Provides motion solver for Q4 double-damping optimization. |
| Q4 | Find optimal linear and rotational damping | Combined average-power objective + two-parameter search | Q3 solver; damping ranges | maximum power and optimal damping coefficients | Final design recommendation. |

## 9. Logical Relation Among Subproblems

The logical relation is strong:

```text
Q1 creates the heave motion solver
-> Q2 wraps the Q1 solver inside an average-power optimization
-> Q3 extends the dynamic solver from heave-only to heave-pitch
-> Q4 wraps the Q3 solver inside a two-damper average-power optimization
```

This is a coherent model chain. The main weakness is that A001's optimization values and required workbook consistency cannot be verified from available artifacts.

## 10. Overall Modeling Pipeline

Official problem
-> source parameters from attachments
-> define coordinates and state variables
-> force/torque balance
-> ODE system
-> numerical solver
-> required time-series outputs
-> average-power objective
-> damping-parameter optimization
-> validation and discussion
-> final reported damping design

## 11. Data Flow and Result Flow

| Stage | Input | Method | Output | How the output is used later |
|---|---|---|---|---|
| Parameter preparation | `附件3.xlsx`, `附件4.xlsx` | Select task-specific wave frequency and physical constants | model parameters | All ODEs and optimization objectives. |
| Heave model | force law, initial equilibrium, damping form | Newton's second law; ODE construction | Q1 dynamic equations | Time-series simulation and Q2 objective. |
| Heave simulation | Q1 ODE and parameters | RK4 discretization | displacement/velocity time series | Required output and average-power calculation. |
| Heave optimization | time-series solver and power formula | trapezoidal average-power approximation + GA | optimal damping coefficients | Q2 conclusion. |
| Heave-pitch model | torque law, inertia, constraints | Newton/Lagrange-style coupled dynamics | Q3 dynamic equations | Time-series simulation and Q4 objective. |
| Heave-pitch optimization | Q3 solver and two damping coefficients | average-power objective + GA | optimal linear/rotational damping | Q4 conclusion. |
| Validation | simulation outputs | period check and parameter perturbation | model/reliability discussion | Paper credibility, but not artifact verification. |

## 12. Model Interface Analysis

| Previous module | Output | Next module | Interface method | Natural or not | Risk |
|---|---|---|---|---|---|
| Official parameter attachments | hydrodynamic and device parameters | ODE models | direct parameter substitution | natural | xlsx schema not yet audited. |
| Q1 ODE solver | heave displacement and velocity | Q2 average-power objective | relative velocity enters damping work | natural | solver accuracy and stable-window choice affect optimum. |
| Q2 objective | average power by damping parameter | GA search | objective function callback | natural but replaceable | GA may be unnecessary for linear damping; official guidance gives theoretical route. |
| Q3 ODE solver | heave and pitch states | Q4 combined power objective | linear and rotational damping work | natural | heave-pitch equations are formula-heavy and OCR-noisy. |
| Model results | reported powers and coefficients | paper conclusion | direct result statement | partially natural | numerical claims are not reproduced. |

## 13. Paper Narrative Structure

A001 follows a conventional competition-paper structure:

1. abstract with subproblem-level route and headline results;
2. problem restatement;
3. problem analysis;
4. assumptions and symbols;
5. model establishment and solution by subproblem;
6. model tests and reliability analysis;
7. model evaluation;
8. references;
9. appendix code.

The abstract is strong in tracing the whole model chain. Its main evidence weakness is that reported numerical values depend on code and result workbooks unavailable as separate artifacts.

## 14. Full-Problem Strengths

1. The solution keeps a mechanism-based chain rather than starting from black-box optimization.
2. Q1/Q2 and Q3/Q4 form clear solver-to-optimizer interfaces.
3. The paper explicitly defines average power as the optimization objective.
4. It attempts validation through period checks and parameter perturbation.
5. It includes appendix code, which improves traceability even though OCR prevents direct execution.

## 15. Full-Problem Risks and Weaknesses

1. Exact formulas and code are OCR-noisy.
2. Original result workbooks are unavailable.
3. Genetic algorithm use may obscure simpler or theoretical analysis, especially for the linear-damping case.
4. Q3/Q4 heave-pitch equations are complex and should be checked carefully; official guidance notes that this part was error-prone.
5. Reported power values and damping coefficients should not be treated as verified benchmarks.

## 16. Transferable Experience

1. Mechanism-first ODE construction before optimization.
2. Solver-to-objective interface: dynamic response feeds average power.
3. Distinguish constant damping from nonlinear velocity-dependent damping.
4. Treat required result workbooks as formal output contracts.
5. Use validation beyond just giving optimal values.

## 17. Non-Transferable Parts

1. A001's exact genetic algorithm settings.
2. A001's numerical optimum values without reproduction.
3. OCR appendix code.
4. Exact heave-pitch formulas until image-checked or reconstructed.
5. Any claim that GA is the preferred route over theoretical or deterministic optimization.

## 18. Recommended Knowledge Cards

| Card topic | Knowledge type | Tags | Transferability | Blind-imitation risk | Evidence source |
|---|---|---|---|---|---|
| Heave ODE to damping-power objective interface | model_interface | mechanism_modeling, optimization | high | medium | official problem; official guidance; A001 Q1/Q2 |
| Dynamic solver as optimization inner loop | model_module | ODE, RK4, parameter_search | medium-high | medium | A001 Q1/Q2/Q3/Q4 |
| Result-template contract for simulation outputs | data_processing / validation_pattern | artifact_output, reproducibility | high | low | official problem and templates |
| Heave-pitch coupling caution | pitfall | dynamics, coupled_motion | medium | high | official guidance review issues |
| Theoretical-analysis vs heuristic-search warning | pitfall | optimization, model_validity | high | medium-high | official guidance; A001 GA route |
| Abstract that compresses mechanism-solver-optimization chain | writing_pattern | abstract, paper_structure | medium | medium | A001 abstract |

## 19. Confidence and Limitations

Overall confidence:

- high for official problem requirements and source existence;
- medium-high for A001's broad model pipeline;
- medium for exact formulas and numerical values;
- low for submitted workbook consistency and original code reproducibility.

This case is strong enough for case-study learning, knowledge-card extraction, and a candidate mechanism-to-optimization pipeline. It is not strong enough to provide verified numerical benchmarks or runnable-code patterns without a separate reconstruction and reproduction effort.
