# CUMCM 2023 B Case Study: B477 Multibeam Survey-Line Design

## 1. Source And Input Completeness

| Item | Status | Evidence | Confidence | Notes |
|---|---|---|---|---|
| Official problem statement exists and is readable | yes | `00_raw_papers/CUMCM_2023_B/CUMCM_2023_B_problem_statement.txt` | high | Extracted from official B题 PDF. |
| Official attachment exists | yes | `00_raw_papers/CUMCM_2023_B/problem_attachment_cn/附件.xlsx` | high | Bathymetry grid with coordinates in nautical miles and depths in meters. |
| Official result templates exist | yes | `result1.xlsx`, `result2.xlsx` | high | Required for Problems 1 and 2. |
| Official excellent paper exists | yes | B477 official page | high | Official display page with 50 image pages. |
| Excellent paper text extractable | yes, OCR | `B477_official_paper_ocr.txt` | medium-high | Formulas, code, and dense tables contain OCR noise. |
| Paper result files exist as separate artifacts | not verified | official display provides images only | low | Submitted `result1.xlsx` and `result2.xlsx` from B477 are unavailable. |
| Code or supplementary materials exist | appendix snippets visible | B477 OCR pages 21-50 | low-medium | OCR code is not reliable as runnable source. |
| Official post-contest guidance exists | yes | `CUMCM_2023_B_official_guidance_note.md` | high | Official lecture by 薛毅, 78 pages OCRed. |

## 2. Scanned Paper Reading Note

- Reading method: official image pages downloaded and OCRed with `paddleocr-local`.
- Verifiable page range: B477 paper 50 pages; official guidance 78 pages.
- Unverified content: exact formulas, appendix code, image-embedded numerical tables, and submitted result workbooks.
- Confidence reduction reason: OCR noise affects formulas and code; original B477 result workbooks are not available.

## 3. Official Problem Requirements

| Official requirement | Paper response | Fully addressed? | Evidence source | Risk |
|---|---|---|---|---|
| Q1: build slope-plane coverage-width and adjacent-overlap model; compute table values and save `result1.xlsx` | Derives a 2D geometric model and reports that shallow-side lines can leak | mostly | B477 OCR pages 1-8 | Submitted `result1.xlsx` unavailable; exact formula verification limited. |
| Q2: build 3D rectangular-area coverage-width model for direction angle beta; compute table and save `result2.xlsx` | Extends Q1 with depth, slope, and direction-angle parameters | mostly | B477 OCR pages 8-10 | Submitted `result2.xlsx` unavailable; angle formulas need audit. |
| Q3: design shortest complete-coverage line set with 10%-20% overlap in a simple sloped rectangle | Uses greedy/iterative parallel-line design and reports 34 lines | mostly | B477 OCR pages 11-13 | Official guidance says coordinates and direction justification must be explicit. |
| Q4: use bathymetry grid to design lines minimizing length, leakage, and >20% overlap | Uses interpolation/random forest, regional splitting, and modified moth-flame search; reports 434662 m length, 0.04% leakage, 21998 m over-20% overlap | partly | B477 OCR pages 14-20 | The author route is more black-box than official guidance; original result files and runnable code unavailable. |

## 4. Artifact Verification

| Required artifact | Official template exists? | Paper result file exists? | Body-result consistency verified? | Evidence | Confidence impact |
|---|---|---|---|---|---|
| `result1.xlsx` | yes | no | no | official template extracted | Cannot verify B477 submitted Q1 table. |
| `result2.xlsx` | yes | no | no | official template extracted | Cannot verify B477 submitted Q2 table. |
| `附件.xlsx` | yes | yes | basic schema checked | workbook dimensions 253 x 203 | Source data exists; full numerical reproduction deferred. |
| appendix code | not official template | OCR snippets only | no | paper OCR pages 21-50 | Useful for idea tracing, not accepted as runnable code. |

## 5. Evidence Confidence

| Claim or section | Evidence source | Verification status | Confidence | Limitation |
|---|---|---|---|---|
| 2023B is a geometry-driven multibeam survey-line planning problem | official problem statement | verified | high | none material |
| B477 uses 2D and 3D slope geometry before route planning | B477 OCR | readable | medium-high | formula OCR noise |
| B477 uses greedy parallel-line planning for Q3 | B477 OCR | readable | medium-high | exact coordinates not verified |
| B477 uses interpolation/random forest and modified moth-flame search for Q4 | B477 OCR | readable | medium | code is OCR only and not independently runnable |
| Official guidance favors partition-plane fitting, contour-aligned lines, and actual overlap audit | official guidance OCR | readable | high | OCR diagrams may be noisy, but text is clear |
| B477 numerical Q4 metrics are correct | B477 OCR + missing artifacts | not verified | low-medium | no submitted route file or executable reproduction |

## 6. Problem Essence

This is a geometric coverage and route-design problem. The core is not "choose an optimizer"; it is to define multibeam swath width and overlap under slope, connect those definitions to measuring-line spacing, and verify leakage and excessive overlap on the actual seabed grid.

## 7. Overall Modeling Pipeline

```text
official bathymetry and swath geometry
-> Q1 2D slope coverage and overlap formula
-> Q2 3D direction-angle coverage formula
-> Q3 simple sloped rectangle line spacing and direction proof
-> Q4 bathymetry partition and local plane fitting
-> line generation inside each region
-> actual overlap / leakage / over-20% audit
-> route-length and result-template reporting
```

## 8. Data Flow And Result Flow

| Producer | Consumer | Interface |
|---|---|---|
| official constants | Q1/Q2 geometry model | opening angle, slope, center depth, nautical-mile conversion |
| Q1 slope model | Q2 direction model | asymmetric left/right swath width and overlap definition |
| Q2 coverage model | Q3 line spacing | coverage width under chosen line direction |
| official bathymetry grid | Q4 preprocessing | x/y coordinates and depth matrix |
| local fitted plane | regional line planner | plane slope, normal direction, line direction, spacing |
| line planner | overlap/leakage audit | line coordinates, swath boundaries, depth at sampled points |
| audit metrics | paper conclusion | total line length, leakage area ratio, over-20% overlap length |

## 9. Model Interface Analysis

The strong interface is the geometry-to-route chain: coverage width and overlap formulas directly determine spacing. The weak interface in B477 is Q4: random forest, gradient estimation, regional splitting, and moth-flame search are described, but the submitted route coordinates and executable code are unavailable. Official guidance provides a cleaner interface: fit local planes, derive each plane's normal direction, place lines along approximate contours, then audit actual overlap on grid/interpolated data.

## 10. Paper Narrative Structure

B477 follows a readable progression: abstract, problem restatement, subproblem analysis, assumptions, symbols, Q1/Q2 geometry, Q3 greedy route, Q4 complex-surface route, evaluation, appendix code. Its abstract clearly links each problem to a modeling stage, but some language promotes black-box search results more strongly than the available evidence supports.

## 11. Full-Problem Strengths

1. It treats Q1 and Q2 as formula foundations for later route planning.
2. It recognizes that overlap-rate definition on a slope cannot be copied blindly from flat seabed geometry.
3. It uses result-oriented metrics for Q4: total route length, leakage ratio, and over-20% overlap length.
4. It includes code snippets and workflow diagrams, which improves traceability compared with purely verbal papers.

## 12. Full-Problem Risks And Weaknesses

1. B477's Q4 heuristic route is not reproducible from OCR alone.
2. The modified moth-flame algorithm is an author choice, not official guidance.
3. Original submitted `result1.xlsx` and `result2.xlsx` are unavailable, so template consistency cannot be verified.
4. Regional boundary handling is identified by the paper itself as a weakness.
5. Official guidance warns that nonparallel or curved lines require a rigorous overlap definition; this should not be hand-waved.

## 13. Transferable Experience

- First build a geometry evaluator, then plan routes.
- Keep overlap definition explicit and compatible with the chosen line geometry.
- For complex bathymetry, partition the area by contour behavior before fitting local models.
- Use the actual grid or interpolation to audit overlap and leakage after planning.
- Report route metrics as auditable quantities, not only plots.

## 14. Non-Transferable Parts

- B477's exact numerical result, because submitted route/result files are not available.
- The specific random-forest and moth-flame implementation, because it is OCR-only and not official guidance.
- Any claim that 34 lines or a specific route length is generally optimal outside this exact geometry.

## 15. Recommended Knowledge Cards

1. `CUMCM_2023_B_slope_swath_geometry_chain`
2. `CUMCM_2023_B_asymmetric_overlap_interface`
3. `CUMCM_2023_B_parallel_line_spacing_route`
4. `CUMCM_2023_B_partition_plane_fitting_route`
5. `CUMCM_2023_B_overlap_leakage_audit_gate`
6. `CUMCM_2023_B_curve_line_overlap_pitfall`
7. `CUMCM_2023_B_contour_route_reporting`

## 16. Confidence And Limitations

Problem fit confidence is medium-high: official problem, paper, and guidance are all available. Numerical-result confidence is lower because submitted result files and runnable code are unavailable. Skill-update confidence is medium: several geometry and audit ideas are strong, but algorithm-specific lessons should remain card-level until repeated by more official cases.
