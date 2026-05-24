# CUMCM 2023 A Case Study: A0165 Heliostat Field Optimization

## 1. Source And Input Completeness

| Item | Status | Evidence | Confidence | Notes |
|---|---|---|---|---|
| Official problem statement exists and is readable | yes | `00_raw_papers/CUMCM_2023_A/CUMCM_2023_A_problem_statement.txt` | high | Extracted from official A题 PDF. |
| Official attachment exists | yes | `00_raw_papers/CUMCM_2023_A/problem_attachment_cn/附件.xlsx` | medium-high | Given heliostat positions for Problem 1 are present; schema not deeply parsed here. |
| Official result templates exist | yes | `result2.xlsx`, `result3.xlsx` | high | The problem explicitly requires these output files. |
| Official excellent paper exists | yes | A0165 official page https://dxs.moe.gov.cn/zx/a/hd_sxjm_sxjmlw_2023qgdxssxjmjslwzs_2023atlw/231104/1865112.shtml | high | Official display page. |
| Excellent paper text extractable | yes, via OCR | `A0165_official_paper_ocr.txt` | medium-high | 45 page images OCRed. |
| Paper result files exist as separate artifacts | not verified | official display provides images only | low | Submitted `result2.xlsx` and `result3.xlsx` are not available. |
| Code or supplementary materials exist | appendix snippets visible | A0165 OCR appendix pages | low-medium | OCR code is not reliable as runnable source. |
| Official post-contest guidance exists | yes | `CUMCM_2023_A_official_guidance_note.md` | medium-high | Wu Mengda official lecture OCRed. |

## 2. Scanned Paper Reading Note

- Reading method: official image pages downloaded and OCRed with `paddleocr-local`.
- Verifiable page range: A0165 45 pages; official guidance 44 pages.
- Unverified content: exact formulas, appendix code, image-embedded tables, and submitted result workbooks.
- Confidence reduction reason: OCR noise affects formulas and numerical tables; original `result2.xlsx` and `result3.xlsx` are unavailable.

## 3. Official Problem Requirements

| Official requirement | Paper response | Fully addressed? | Evidence source | Risk |
|---|---|---|---|---|
| Q1: calculate yearly/monthly optical efficiencies and thermal output for given heliostat positions, 6m x 6m mirrors, 4m height | Builds solar-vector, mirror-normal, shadow/blocking, truncation, optical-efficiency, and output-power model | mostly | A0165 OCR pages 1-12 | Exact component values need result-table verification. |
| Q2: design common mirror size, height, count, tower position, and heliostat positions under 60 MW rated average thermal output; fill tables and `result2.xlsx` | Uses single-objective optimization, dimensionality reduction, and ternary search | partly / uncertain | A0165 OCR pages 17-20 | OCR reads output around 43.73 MW, which appears below 60 MW; cannot verify against submitted workbook. |
| Q3: allow variable mirror sizes and heights under same rated output; fill tables and `result3.xlsx` | Keeps Q2 structure and uses Monte Carlo height adjustment | partly / uncertain | A0165 OCR pages 21-24 | OCR reads output around 44.25 MW, also apparently below 60 MW; result file unavailable. |
| Spacing and field constraints | Uses radius, tower exclusion, mirror spacing, width/height, and height constraints | mostly | A0165 OCR pages 17-21 | Need executable audit for all designed positions. |
| Result templates | Problem provides `result2.xlsx` and `result3.xlsx` | not verified | official attachments | No A0165 submitted templates available. |

## 4. Artifact Verification

| Required artifact | Official template exists? | Paper result file exists? | Body-result consistency verified? | Evidence | Confidence impact |
|---|---|---|---|---|---|
| `result2.xlsx` | yes | no | no | official template extracted | cannot verify Q2 submitted plan or rated output compliance |
| `result3.xlsx` | yes | no | no | official template extracted | cannot verify Q3 submitted plan or rated output compliance |
| appendix code | not official template | OCR snippets only | no | OCR appendix | code reproduction confidence reduced |
| Problem 1 attachment | yes | yes | not parsed here | `附件.xlsx` | source exists, but numerical reproduction is deferred |

## 5. Evidence Confidence

| Claim or section | Evidence source | Verification status | Confidence | Limitation |
|---|---|---|---|---|
| 2023A is a heliostat optical-efficiency and layout-optimization problem | official problem statement | verified | high | none material |
| A0165 uses mechanism analysis and grid/ray simulation | A0165 OCR | readable | medium-high | formula details contain OCR noise |
| A0165 uses ternary search and Monte Carlo adjustment | A0165 OCR | readable | medium-high | algorithm code is OCR only |
| official guidance warns against blind intelligent algorithms | Wu guidance OCR | readable | high | none material |
| A0165 satisfies 60 MW rated output | A0165 OCR + missing result files | not verified | low | OCR appears inconsistent with official requirement |

## 6. Problem Essence

This is a physics-driven geometric simulation problem coupled with a constrained layout optimization problem. The core challenge is to compute optical efficiency components faithfully enough to support optimization, while keeping the search space structured and auditable.

## 7. Overall Modeling Pipeline

```text
official geometry and time sampling
-> solar position and DNI
-> mirror normal and field-to-mirror coordinate transformation
-> shadow/blocking and truncation efficiency
-> optical efficiency and output power
-> rated-power-constrained layout search
-> result-template and feasibility audit
```

## 8. Data Flow And Result Flow

| Producer | Consumer | Interface |
|---|---|---|
| official problem constants | solar and field geometry model | latitude, longitude, altitude, tower/receiver dimensions |
| `附件.xlsx` | Q1 efficiency computation | given mirror coordinates |
| solar-position model | mirror normal model | sun vector at monthly/daytime sampling points |
| mirror geometry | shadow/blocking and truncation model | mirror plane, vertices, normal, reflected ray |
| optical-efficiency components | thermal-output model | component efficiencies and mirror area |
| Q1 evaluation model | Q2/Q3 optimization | objective and efficiency evaluator |
| optimization output | official templates | tower position, mirror size/height/count/positions |
| audit script | final conclusion | rated output, spacing, radius, and template compliance |

## 9. Model Interface Analysis

The most important interfaces are:

- solar vector -> mirror normal,
- field coordinate -> mirror coordinate,
- mirror normal and vertices -> shadow/blocking and truncation,
- component efficiencies -> field output power,
- Q1 evaluator -> Q2/Q3 optimizer,
- optimization output -> `result2.xlsx` and `result3.xlsx`.

If any interface is replaced by a black-box score, the paper loses traceability.

## 10. Paper Strengths

- The paper starts from physical mechanism rather than from a fashionable optimizer.
- It decomposes optical efficiency into interpretable components.
- It uses grid/ray simulation to make shadow/blocking and truncation computable.
- It tries to reduce search dimensionality before optimization.
- It includes appendix-style code snippets.

## 11. Risks And Weaknesses

- OCR-read Q2/Q3 output values appear below the official 60 MW rated requirement, so compliance cannot be trusted without result-file verification.
- Ternary search requires a credible unimodality argument; otherwise it can miss better layouts.
- Monte Carlo height adjustment is an author choice and should not be treated as a general optimality proof.
- Original result workbooks and runnable code are unavailable.
- Formula-heavy pages and code are OCR-noisy.

## 12. Transferable Experience

1. For mechanism-heavy problems, build the physical evaluator before choosing an optimizer.
2. Preserve component-level efficiency outputs, not only the final objective.
3. Use coordinate transformations as explicit model interfaces.
4. Use coarse-to-fine or structured search when the problem has strong geometry.
5. Add an artifact audit for required result templates and rated-output constraints.
6. Record when an excellent paper's author choices diverge from official guidance or apparent constraints.

## 13. Non-Transferable Parts

- A0165's exact grid resolution, ternary-search variables, and Monte Carlo settings.
- A0165's reported Q2/Q3 numerical values without image/result-file verification.
- Appendix code transcribed through OCR.
- Any claim that ternary search or Monte Carlo is generally sufficient for heliostat optimization.

## 14. Recommended Knowledge Cards

| Card | Type |
|---|---|
| `CUMCM_2023_A_optical_efficiency_component_chain` | problem_decomposition |
| `CUMCM_2023_A_mirror_coordinate_normal_interface` | model_interface |
| `CUMCM_2023_A_shadow_blocking_ray_tracing_gate` | validation_pattern |
| `CUMCM_2023_A_truncation_cone_ray_model` | model_module |
| `CUMCM_2023_A_rated_power_structured_search` | model_module |
| `CUMCM_2023_A_result_template_and_rated_output_audit` | validation_pattern |
| `CUMCM_2023_A_intelligent_algorithm_misuse_warning` | pitfall |

## 15. Confidence And Limitations

Overall confidence: high for official requirements and source existence; medium-high for A0165's broad model structure; medium for formula details; low for submitted artifact consistency and rated-output compliance.
