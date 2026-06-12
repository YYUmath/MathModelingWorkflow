---
case_id: CUMCM_2022_B_B030
source_problem_statement: 00_raw_papers/CUMCM_2022_B/CUMCM_2022_B_problem_statement.txt
source_paper: 00_raw_papers/CUMCM_2022_B/B030_official_paper_ocr.txt
source_attachments: not_required_or_not_found
source_result_files: not_available
source_code_or_supplement: OCR appendix snippets only
competition: CUMCM
year: 2022
problem: B
award: official excellent paper display
domain_tags: [uav_formation, passive_localization, bearing_only_geometry]
task_tags: [geometric_modeling, ambiguity_resolution, iterative_adjustment, simulation_validation]
pipeline_tags: [bearing_only_localization_to_formation_adjustment]
transferability: medium-high
risk_of_blind_imitation: high
problem_fit_confidence: high
evidence_confidence: medium
analysis_confidence: medium-high
---

# CUMCM 2022 B Full-Problem Case Study

## 0. Input Completeness Check

| Item | Exists? | Readable or verifiable? | Notes |
|---|---|---|---|
| Official problem statement | yes | yes | Official B-problem PDF extracted to `CUMCM_2022_B_problem_statement.txt`; text is readable. |
| Excellent paper | yes | yes, via OCR | B030 official display page contains 42 image pages OCRed with `paddleocr-local`. |
| Attachments or datasets | no B-specific attachment found | not applicable | The official archive includes `B题.pdf` but no B data attachment or result template. |
| Official result templates | no | not applicable | B problem does not require spreadsheet output artifacts. |
| Paper result files | no | no | No separate submitted support files were found on the official display page. |
| Code or supplementary materials | appendix snippets | OCR only | B030 appendix code is visible but OCR-corrupted; do not treat as runnable source. |
| Text extraction status | mixed | usable | Problem PDF text is clean; paper and guidance are image OCR. |
| Scanned paper status | image-based display | medium-high readability | Formulas, tables, and code require image checks before reproduction. |

Scanned-paper note:

- Reading method: official display images downloaded and OCRed with `paddleocr-local`.
- Verifiable page range: B030 pages 1-42; official guidance pages 1-52.
- Unverified content: exact formulas, dense diagrams, appendix Python code, and any paper support materials.
- Confidence reduction reason: OCR noise affects mathematical notation and code operators; original submitted files are unavailable.

## 1. Official Problem Requirements

The official problem asks teams to design bearing-only passive localization and formation-adjustment schemes for UAV formation flight under electromagnetic-silence constraints.

| Subproblem | Official requirement | Artifact expectation |
|---|---|---|
| Q1(1) | For a 10-UAV circular formation, FY00 at the center and two known accurate circle UAVs transmit. Build a localization model for a deviated receiving UAV. | Mathematical localization model using direction-angle information. |
| Q1(2) | A deviated UAV receives signals from FY00, FY01, and several unknown-numbered circle UAVs. Determine how many additional transmitters are needed for effective localization. | Minimum transmitter count and reasoning. |
| Q1(3) | Given initial polar positions, design a multi-round adjustment scheme. Each round can choose FY00 and at most three circle UAVs to transmit; other UAVs adjust from received direction information until nine UAVs are evenly distributed on some circle. | Concrete adjustment scheme and final positions or adjustment results. |
| Q2 | For other formations such as a cone formation with equal adjacent spacing, design a bearing-only passive adjustment scheme. | Generalized formation-adjustment strategy. |

The problem essence is geometric information control: only local bearing-angle observations should drive localization and adjustment.

## 2. Paper's Interpretation of the Problem

B030 interprets the problem as a chained geometric localization and iterative adjustment task.

The paper's route is:

```text
circle formation geometry
-> case-classified sine-theorem localization model
-> enumeration or simulation for localization feasibility
-> reference-UAV selection for circular adjustment
-> angle update then radius update
-> cone formation decomposed into circular groups
-> special handling of points not fitting the circular groups
```

Key paper claims:

1. Q1(1) uses six localization model cases based on relative angular order and solves by enumeration.
2. Q1(2) reports that one additional transmitter besides FY00 and FY01 is sufficient under the paper's assumptions.
3. Q1(3) chooses FY02, FY05, and FY08 as references, adjusts angles first, then radii, and reports adjusted positions close to a radius near 98 m.
4. Q2 decomposes a cone formation into groups around FY05 and handles FY11/FY15 separately.

These are B030 author choices and are not independently reproduced.

## 3. Official Problem vs Paper Response

| Official requirement | Paper response | Fully addressed? | Evidence source | Risk |
|---|---|---|---|---|
| Q1(1) build localization model from known accurate transmitters | Builds sine-theorem-based localization cases and enumerates possible relative positions. | mostly | B030 OCR pages 5-12; official guidance pages 8-18 | Exact formulas require image verification; six-case route may be more complex than necessary. |
| Q1(2) determine additional unknown transmitters needed | Claims one additional transmitter is sufficient by resolving relative position and identity ambiguity, then reusing Q1(1). | yes as author route | B030 OCR pages 12-16; official guidance pages 19-21 and 38 | B030 assumes receiver knows its own number; simulation support files are unavailable. |
| Q1(3) design multi-round circular adjustment | Uses FY02/FY05/FY08 as reference UAVs, adjusts reference relation, angle coordinates, then radius coordinates. | mostly | B030 OCR pages 17-23 | The radius-98 target is an author choice; official guidance uses a different standard-angle route. |
| Q2 design adjustment for cone formation | Converts the cone formation into circular groups centered at FY05 and separately treats FY11/FY15. | partially | B030 OCR pages 23-26 | No official initial data are given; paper uses structural design and simulation-style demonstration. |
| Respect bearing-only constraints | The paper states signal/angle modeling, but some result interpretation uses generated coordinates and support simulations. | mostly | B030 OCR pages 1-4, 11-16, 17-23 | Must verify each adjustment stage uses coordinates only for design or validation, not forbidden receiver input. |
| Reproducible code/results | Appendix code visible by OCR. | unable to verify | B030 OCR pages 27-42 | OCR code is not runnable source; result tables not independently reproduced. |

## 4. Artifact Verification

| Required artifact | Official template exists? | Paper result file exists? | Body-result consistency verified? | Evidence | Confidence impact |
|---|---|---|---|---|---|
| B problem statement | yes | not applicable | yes for text extraction | official `B题.pdf` | High confidence in problem requirements. |
| B-specific data attachment | no | not applicable | not applicable | official archive listing | No external data schema audit needed. |
| B-specific result template | no | not applicable | not applicable | official archive listing | Focus is model and scheme validity. |
| B030 support files | not official template | no | no | official display page and OCR appendix | Simulation accuracy and code results remain unverified. |
| B030 appendix code | not official template | OCR snippets only | no | B030 OCR pages 27-42 | Useful for workflow tracing, not executable evidence. |
| Official B guidance | yes | not applicable | not applicable | `CUMCM_2022_B_official_guidance_note.md` | Raises confidence in route-level audit. |

## 5. Evidence Confidence

| Claim or section | Evidence source | Verification status | Confidence | Limitation |
|---|---|---|---|---|
| Official task constraints | Official problem PDF and official guidance OCR | verified/readable | high | Guidance formulas still OCR-noisy. |
| B030 uses sine theorem and case classification | B030 OCR model sections | readable | medium-high | Exact formulas need image checks. |
| One additional transmitter is sufficient | B030 OCR Q1(2) and official guidance summary | official-aligned | medium-high | B030 simulation not reproduced. |
| B030 adjusted positions near radius 98 m | B030 OCR table 7-3 | paper-body claim | medium | No runnable code or support result file. |
| Q2 cone decomposition around FY05 | B030 OCR Q2 section | readable | medium | One route, not official exclusive method. |
| B030 appendix code correctness | OCR appendix | not verified | low | OCR syntax is corrupted. |

## 6. Problem Background and Real-World Essence

The problem concerns UAV formation flight under electromagnetic silence. The real-world essence is not general coordinate fitting, but information-limited formation correction:

```text
few UAVs transmit
-> other UAVs receive only bearing-angle relationships
-> each receiver localizes or adjusts from its own local observations
-> formation geometry is restored without global communication
```

The mathematical essence is bearing-only geometry plus constrained information flow.

## 7. Overall Objective

Build localization and adjustment schemes that use only allowed direction-angle information to restore circular and cone-like UAV formations.

## 8. Subproblem Decomposition

| Subproblem | Official requirement | Paper's mathematical task | Input | Output | Later use |
|---|---|---|---|---|---|
| Q1(1) | Known accurate transmitters localize receiver | Bearing-only geometric localization | known transmitter positions, received angle relations | receiver polar coordinate or possible coordinate set | Base localization module for Q1(2) and adjustment schemes. |
| Q1(2) | Unknown-number transmitter count | Symmetry and identity ambiguity resolution | FY00/FY01 plus one or more unknown transmitter angle signals | minimum additional transmitter count | Determines information sufficiency. |
| Q1(3) | Circular adjustment from initial table | Multi-round signal selection and update | initial polar table, allowed transmitters per round | adjusted circular formation | Demonstrates scheme design under constraints. |
| Q2 | Cone formation adjustment | Structural decomposition and iterative adjustment | ideal cone geometry and spacing | generalized adjustment strategy | Extends bearing-only adjustment to noncircular formations. |

## 9. Logical Relation Among Subproblems

The logical relation is strong:

```text
Q1(1) establishes the bearing-only localization primitive
-> Q1(2) adds unknown-transmitter identity resolution
-> Q1(3) wraps localization/angle relations into a circular formation adjustment strategy
-> Q2 extends the adjustment idea by decomposing another formation into geometric substructures
```

The chain is coherent, but the paper-specific Q1(3) and Q2 choices should not be copied without checking information availability and geometric fit.

## 10. Overall Modeling Pipeline

Official problem
-> bearing-angle information audit
-> circular geometry coordinate system
-> localization primitive
-> unknown transmitter ambiguity resolution
-> adjustment-round signal contract
-> iterative angle/radius correction
-> cone-formation structural decomposition
-> validation by simulation or geometry sanity check
-> paper conclusion tied to allowed observations

## 11. Data Flow and Result Flow

| Stage | Input | Method | Output | How the output is used later |
|---|---|---|---|---|
| Source audit | official statement and guidance | identify allowed information | direction-angle-only constraints | Gates all models. |
| Q1(1) localization | known transmitter positions and angles | sine theorem / circle intersection | receiver position estimate or candidate set | Base model for later localization. |
| Q1(2) ambiguity resolution | FY00/FY01 and unknown transmitter observations | symmetry comparison of angle patterns | transmitter identity or sufficient ambiguity break | Enables Q1(1) reuse. |
| Q1(3) adjustment | initial polar table and signal limits | reference selection, iterative angle/radius updates | adjusted circular positions | Demonstrates concrete scheme. |
| Q2 extension | cone geometry | circular-group or equilateral-triangle decomposition | groupwise adjustment strategy | Shows transfer to noncircular formations. |
| Validation | simulated or reported positions | coordinate/angle comparison | feasibility discussion | Supports but does not prove correctness. |

## 12. Model Interface Analysis

| Previous module | Output | Next module | Interface method | Natural or not | Risk |
|---|---|---|---|---|---|
| Problem reading | allowed observations | localization model | angle-only input contract | natural | Easy to violate by using coordinates directly. |
| Q1(1) localization | receiver position or candidate positions | Q1(2) | reuse after identity ambiguity is resolved | natural | Ambiguity layer must not be skipped. |
| Q1(2) identity resolution | known extra transmitter identity or sufficient signal count | localization conclusion | selects correct geometry case | natural | Receiver self-number assumption must be stated. |
| Q1(3) reference selection | reference UAVs and target geometry | iterative adjustment | defines transmitters per round | natural but case-specific | Reference choice can be arbitrary without justification. |
| Q1(3) adjusted positions | circular formation state | Q2 extension | analogy to circular subgroups | partially natural | Cone formation has different structure and may need its own invariant. |
| Appendix code | reported computations | reproducibility claim | OCR code snippets | weak | Not runnable from OCR. |

## 13. Paper Narrative Structure

B030 follows the standard competition-paper flow:

1. abstract with route and headline conclusions;
2. problem restatement;
3. problem analysis by subproblem;
4. assumptions and symbols;
5. Q1(1) localization model;
6. Q1(2) transmitter-count and ambiguity model;
7. Q1(3) circular adjustment model;
8. Q2 cone-formation extension;
9. model evaluation and references;
10. appendix code.

The narrative is valuable because it keeps Q1(1) as the primitive used by later parts. Its main weakness is that several claims depend on OCR-only code and unavailable support files.

## 14. Full-Problem Strengths

1. The paper treats the problem as geometry and information flow, not as a generic optimizer.
2. It connects localization, transmitter sufficiency, and adjustment rather than treating subproblems as isolated.
3. It identifies the unknown-transmitter issue in Q1(2) as a symmetry/identity problem.
4. It gives a concrete multi-step circular adjustment procedure.
5. It attempts to extend the circular idea to cone formation by geometric decomposition.

## 15. Full-Problem Risks and Weaknesses

1. Exact formulas and code are OCR-noisy.
2. The original support files and runnable code are unavailable.
3. B030's radius-98 target and FY02/FY05/FY08 reference choice are case-specific and should not be generalized.
4. Q2's circular-group decomposition is plausible but not the only official-aligned route.
5. Reported simulation accuracy and final coordinates are paper claims, not independently reproduced evidence.
6. Any future reuse must explicitly check the non-sharing and transmitter/receiver role constraints.

## 16. Transferable Experience

| Transferable item | Where it transfers | Required guardrail |
|---|---|---|
| Bearing-angle-to-position interface | passive localization and geometric sensing problems | State exactly which angle observations are available to the receiver. |
| Unknown identity before localization | symmetric formations, anonymous beacons, ambiguous sensors | Resolve ambiguity before applying a coordinate formula. |
| Adjustment-round signal contract | formation correction and distributed control problems | Specify transmitters, receivers, observations, and updated variables each round. |
| Geometry decomposition for general formations | structured formations with repeated shapes | Use the target formation's own invariants, not a forced circular analogy. |
| Official constraint audit | all bearing-only formation problems | Check no distance, coordinate, shared information, or simultaneous transmit/receive violation enters the model. |

## 17. Non-Transferable Parts

1. B030's exact six localization formulas without image verification.
2. The reported 10500-sample simulation results.
3. The appendix code as executable source.
4. The radius-98 target circle as a general final-state rule.
5. The specific FY02/FY05/FY08 reference selection.
6. The specific FY05-centered cone grouping as the only Q2 solution.

## 18. Recommended Knowledge Cards

| Card | Type | Purpose |
|---|---|---|
| `CUMCM_2022_B_bearing_angle_to_position_interface` | model_interface | Preserve the angle-observation-to-position contract. |
| `CUMCM_2022_B_circular_formation_passive_localization` | model_module | Store the reusable circular bearing-only localization module. |
| `CUMCM_2022_B_formation_adjustment_task_chain` | problem_decomposition | Capture the sequence from localization to adjustment to extension. |
| `CUMCM_2022_B_bearing_only_geometry_ambiguity_warning` | pitfall | Prevent using coordinates, sharing angles, or skipping ambiguity resolution. |
| `CUMCM_2022_B_adjustment_convergence_and_geometry_validation` | validation_pattern | Store minimal validation checks for adjustment schemes. |

## 19. Confidence and Limitations

This case study has high confidence on official problem requirements and medium-high confidence on the route-level comparison between B030 and official guidance. It has only medium confidence on formula-level details and low confidence on code/result reproducibility because the original support files are unavailable and appendix code is OCR-corrupted.
