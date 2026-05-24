# CUMCM 2024 A Case Study: A163 板凳龙运动路径

## 1. Source And Input Completeness

| Item | Status | Evidence | Confidence | Notes |
|---|---|---|---|---|
| Official problem statement exists and is readable | yes | `00_raw_papers/CUMCM_2024_A/CUMCM_2024_A_problem_statement.txt`; official URL https://dxs.moe.gov.cn/zx/a/hd_sxjm_sthb/240605/1887443.shtml | high | Extracted from official attachment PDF. |
| Official excellent paper exists | yes | A163 official page https://dxs.moe.gov.cn/zx/a/hd_sxjm_sxjmlw_2024qgdxssxjmjslwzs_2024atlw/241104/1977935.shtml | high | The page is an official paper display page. |
| Excellent paper text extractable | yes, via OCR | `00_raw_papers/CUMCM_2024_A/A163_official_paper_ocr.txt` | medium-high | 45 page images OCRed. Text is readable; formulas and code have OCR noise. |
| Attachments or datasets exist | yes | `00_raw_papers/CUMCM_2024_A/problem_attachment_cn/` | high | Chinese official archive extracted with `D:\Program Files\7-zip\7z.exe`. |
| Official result templates exist | yes | `A题/附件/result1.xlsx`, `result2.xlsx`, `result4.xlsx` | high | Problem requires result files for Q1, Q2, Q4. |
| Paper result files exist as separate artifacts | not verified | Official paper page provides images only; paper appendix lists result files and code names | low | No downloadable submitted result files were found in the official display page. |
| Code or supplementary materials exist | partially visible | A163 appendix OCR pages 29-45 list code files and code snippets | low-medium | OCR code is not reliable as runnable code. |
| Paper tables can be verified against result files | unable to verify | Result templates exist, but A163 submitted result files are not available locally | low | Do not claim paper tables match submitted xlsx files. |
| Official post-contest guidance exists | yes | `02_knowledge_base/07_official_guidance/CUMCM_2024_A_official_guidance_note.md` | medium-high | Official guidance OCR has formula noise but clear workflow logic. |

## 2. Scanned Paper Reading Note

- Reading method: downloaded official page images, then OCR with `paddleocr-local`.
- Verifiable page range: all 45 page images are present and OCRed.
- Unverified content: exact mathematical notation in formula-heavy passages and appendix code.
- Confidence reduction reason: OCR corrupts some symbols, subscripts, and code operators. Model logic is readable, but exact formulas should be checked against images before reproduction.

## 3. Official Problem Requirements

| Official requirement | Paper response | Fully addressed? | Evidence source | Risk |
|---|---|---|---|---|
| Q1: compute every-second positions and speeds from 0 s to 300 s; save `result1.xlsx`; report selected rows in paper | Builds spiral position iteration and velocity iteration, reports tables and figure | mostly | A163 OCR pages 7-11 | Submitted xlsx cannot be verified. |
| Q2: find terminal inbound time before collision; save `result2.xlsx`; report selected state | Uses corner-to-board-line collision check; reports terminal time 412.473894 s and selected positions/speeds | mostly | A163 OCR pages 11-13 | Collision verification depends on implementation; result file absent. |
| Q3: find minimum pitch that allows the dragon head to enter the 9 m turning boundary | Uses Q1/Q2 as inner feasibility model and searches pitch; reports 0.450338 m | yes in narrative | A163 OCR pages 13-14 | Need reproduce to validate numeric precision. |
| Q4: analyze whether two-arc turning curve can be shortened, then compute states from -100 s to 100 s and save `result4.xlsx` | Proves curve length cannot be shortened by changing radius ratio, then extends iteration across spiral-arc-arc-spiral path | mostly | A163 OCR pages 14-27 | Segment case logic is complex; xlsx not verified. |
| Q5: find maximum head speed under 2 m/s handle-speed cap | Identifies target high-speed handle and uses speed scaling; reports 1.246266 m/s | yes in narrative | A163 OCR pages 27-28 | Depends on Q4 speed model correctness. |

## 4. Artifact Verification

| Required artifact | Official template exists? | Paper result file exists? | Body-result consistency verified? | Evidence | Confidence impact |
|---|---|---|---|---|---|
| `result1.xlsx` | yes | not available | no | official attachment; A163 appendix file list | Reduces result confidence from high to medium. |
| `result2.xlsx` | yes | not available | no | official attachment; A163 appendix file list | Reduces result confidence from high to medium. |
| `result4.xlsx` | yes | not available | no | official attachment; A163 appendix file list | Reduces result confidence from high to medium. |
| Appendix code files | no official downloadable files found | visible only in OCR/image appendix | no | A163 pages 29-45 | Reproduction must be rebuilt from model logic. |
| Official guidance | yes | not applicable | not applicable | official guidance page and OCR | Raises confidence in route-level logic. |

## 5. Evidence Confidence

| Claim or section | Evidence source | Verification status | Confidence | Limitation |
|---|---|---|---|---|
| The problem is a rigid linked-chain geometric kinematics problem | official problem statement; official guidance | verified | high | none |
| A163 uses position and velocity iteration as the main chain | A163 abstract, analysis, model sections | verified by OCR | medium-high | formula notation needs image check |
| Collision is treated as a boundary feasibility gate | A163 Q2; official guidance collision section | verified by OCR | medium-high | exact geometry implementation not reproduced |
| Minimum pitch is solved by outer search over collision feasibility | A163 Q3; official guidance pitch section | verified by OCR | medium-high | numeric value not independently reproduced |
| Q4 path handoff requires segment classification | A163 Q4; official guidance outbound path section | verified by OCR | medium-high | exact cases require reproduction |
| A163 numeric tables match submitted xlsx | not available | unverified | low | submitted xlsx files absent |

## 6. Problem Essence And Overall Objective

The problem asks for a deterministic geometric motion model for a long rigid linked chain constrained to move along prescribed or designed paths. The central object is not a single curve, but the propagation of position, velocity, collision feasibility, and speed limits through 223 connected boards.

The overall objective is to build a model chain that can:

1. compute every handle's position and speed from a leading-handle path,
2. detect when the physical board geometry violates non-overlap constraints,
3. search path parameters such as pitch through that feasibility gate,
4. extend the same state-iteration logic across a multi-segment turning path,
5. determine the largest admissible leading speed under a global speed cap.

## 7. Subproblem Decomposition

| Subproblem | Task type | Input | Output | Dependency |
|---|---|---|---|---|
| Q1 spiral motion | mechanism / geometric iteration | board geometry, pitch 0.55 m, head speed 1 m/s, initial position | every-second handle states | base state generator |
| Q2 collision terminal time | validation / feasibility boundary | Q1 state generator, board rectangle geometry | terminal time and state | depends on Q1 |
| Q3 minimum pitch | scalar search / constrained feasibility | Q2 collision gate, turning-space radius | minimum pitch | depends on Q1 and Q2 |
| Q4 turning route | piecewise path mechanism | pitch 1.7 m, two-arc tangency path, Q1-style iteration | -100 s to 100 s handle states | extends Q1, uses Q3 geometry |
| Q5 maximum speed | speed-limit optimization | Q4 speed model, 2 m/s cap | maximum leading speed | depends on Q4 |

## 8. Overall Modeling Pipeline

```text
Official geometry and path constraints
-> leading-handle path equation
-> follower-handle position iteration
-> follower-handle velocity iteration
-> board-rectangle collision feasibility gate
-> scalar outer search for terminal time or pitch
-> piecewise path segment classifier for turning path
-> speed-limit search or proportional scaling
-> result templates and selected paper tables
```

## 9. Data Flow And Result Flow

| Stage | Data/result produced | Used by |
|---|---|---|
| Spiral equation and head state | head position and tangent velocity over time | Q1 follower iteration |
| Position iteration | all handle coordinates | velocity iteration, collision check, result tables |
| Velocity iteration | all handle speeds | Q1/Q2/Q4 output, Q5 cap check |
| Board-corner geometry | board rectangles or key corner points | collision feasibility |
| Collision terminal state | final feasible inbound time | Q2 answer, Q3 pitch feasibility |
| Minimum pitch | feasible spiral parameter | Q3 answer and turning design context |
| Segment classifier | handle location on spiral/arc/arc/spiral | Q4 position and velocity iteration |
| Maximum speed | allowable leading speed | Q5 answer |

## 10. Model Interface Analysis

The strong interface in A163 is that each later subproblem reuses an earlier model as a callable module:

- Q1 is the state generator.
- Q2 wraps Q1 with a collision gate.
- Q3 wraps Q2 with an outer pitch search.
- Q4 generalizes Q1 from one curve to a segmented curve.
- Q5 wraps Q4 with a speed cap.

This is a clean competition-style chain because outputs are not merely displayed; they become inputs or feasibility checks for later subproblems.

Main interface risks:

- If Q2 checks only a few selected points instead of all relevant non-adjacent board interactions, Q3 inherits a false feasibility boundary.
- If Q4 segment classification is inconsistent at transition points, Q5 speed maxima may be wrong.
- If xlsx outputs are not reproducible, paper tables are not enough evidence.

## 11. Official Guidance Comparison

| Topic | Official guidance | A163 paper | Alignment |
|---|---|---|---|
| Spiral state model | Derive handle positions and speeds from spiral geometry | Uses spiral equation, arc-length relation, position and velocity iteration | aligned |
| Collision | Check non-adjacent board collision with board geometry | Focuses on early collision involving head/first-body corner points against other board lines | partially aligned; paper uses a simplification that should be audited |
| Boundary precision | Use bisection/root finding rather than coarse seconds | Uses decimal terminal time and pitch search | aligned in spirit |
| Minimum pitch | Search pitch through collision feasibility | Uses Q1/Q2 as inner models and decimal search | aligned |
| Turning curve | Discuss tangency geometry and radius-ratio length invariance | Proves no shortening by radius-ratio adjustment and sets 2:1 ratio | aligned |
| Max speed | Use bisection or scaling from a reference head speed | Uses speed proportionality after locating the largest-speed handle | aligned |

## 12. Paper Narrative Structure

The paper uses a clear whole-chain narrative:

1. Abstract states the five problem modules in order.
2. Problem analysis explains why Q1 is the base model, Q2/Q3 are feasibility extensions, Q4 is a path generalization, and Q5 is a speed-cap extension.
3. Model preparation lists assumptions and symbols before formulas.
4. Model sections follow a repeated pattern: derive geometry, define iteration/search logic, then present selected results.
5. Appendix tries to preserve code traceability, though the official display format prevents direct code execution.

## 13. Full-Problem Strengths

- The solution has a coherent dependency chain across all five questions.
- It correctly treats the problem as geometric kinematics with constraints, not as a generic optimization task.
- It turns Q2 collision and Q3 pitch into feasibility-boundary problems, which matches official guidance.
- It gives Q4 a segment-handoff model rather than treating the turning path as a disconnected special case.
- The abstract is written after the model chain is clear and captures the role of each question.

## 14. Full-Problem Risks And Weaknesses

- Paper-result files are not available, so submitted `result*.xlsx` consistency cannot be verified.
- OCR code is not reliable enough to run; reproduction requires rebuilding.
- The Q2 simplification that first collision can be represented by selected head/first-body corner checks should be independently tested.
- Q4 has many segment cases; small boundary-case errors can propagate to Q5.
- The paper's self-evaluation is thin: it names computation complexity but gives limited robustness or sensitivity evidence.

## 15. Transferable Experience

- Use a base state generator and expose it as the interface for later subproblems.
- Treat boundary events such as collision and maximum speed as feasibility gates with search.
- For a multi-segment path, create an explicit segment classifier before writing formulas.
- In the paper, present the full problem as a model chain rather than five isolated answers.
- For official-source training, keep official guidance, excellent-paper choices, and repository extraction separate.

## 16. Non-Transferable Parts

- Numeric values such as 412.473894 s, 0.450338 m, and 1.246266 m/s are case-specific and should not become generic rules.
- The two-arc S curve is imposed by the 2024 A problem and should not be generalized as a universal turning model.
- The head/first-body collision simplification should remain a case-specific choice until reproduced and compared with full rectangle intersection.
- OCR appendix code should not be treated as a reusable script.

## 17. Recommended Knowledge Cards

1. `CUMCM_2024_A_sequential_path_constraint_chain`
2. `CUMCM_2024_A_spiral_position_velocity_iteration`
3. `CUMCM_2024_A_collision_detection_as_feasibility_gate`
4. `CUMCM_2024_A_path_segment_handoff_interface`
5. `CUMCM_2024_A_after_body_abstract_model_chain`

## 18. Confidence And Limitations

Overall case-study confidence: medium-high for route logic, medium for exact formula reproduction, low for submitted xlsx consistency.

The strongest evidence comes from agreement between the official problem statement, the official guidance, and A163's broad modeling route. The weakest evidence is artifact-level verification because the official display page does not provide the actual submitted result files as separate downloadable artifacts.
