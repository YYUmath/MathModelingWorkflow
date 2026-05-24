# CUMCM 2024 C Case Study: C038 农作物种植策略优化

## 1. Source And Input Completeness

| Item | Status | Evidence | Confidence | Notes |
|---|---|---|---|---|
| Official problem statement exists and is readable | yes | `00_raw_papers/CUMCM_2024_C/CUMCM_2024_C_problem_statement.txt` | high | Extracted from official C题 PDF. |
| Official attachments exist | yes | `附件1.xlsx`, `附件2.xlsx` | high | Land/crop information and 2023 planting/statistical data copied from official archive. |
| Official result templates exist | yes | `附件3/result1_1.xlsx`, `result1_2.xlsx`, `result2.xlsx` | high | The problem explicitly requires filling these templates. |
| Official excellent paper exists | yes | C038 official page https://dxs.moe.gov.cn/zx/a/hd_sxjm_sxjmlw_2024qgdxssxjmjslwzs_2024ctlw/241104/1977952.shtml | high | Official display page. |
| Excellent paper text extractable | yes, via OCR | `C038_official_paper_ocr.txt` | medium-high | 61 page images OCRed. |
| Paper result files exist as separate artifacts | not verified | official display provides images only | low | No submitted result xlsx files were downloaded. |
| Code or supplementary materials exist | appendix snippets visible | C038 OCR appendix pages | low-medium | OCR code is not reliable as runnable source. |
| Official guidance exists | yes | `CUMCM_2024_C_official_guidance_note.md` | medium-high | Two official lectures OCRed. |

## 2. Scanned Paper Reading Note

- Reading method: official image pages downloaded and OCRed with `paddleocr-local`.
- Verifiable page range: C038 61 pages; official guidance 28 and 17 pages.
- Unverified content: exact mathematical formulas, appendix code, exact workbook outputs.
- Confidence reduction reason: OCR noise affects formulas and code; original submitted result files are unavailable.

## 3. Official Problem Requirements

| Official requirement | Paper response | Fully addressed? | Evidence source | Risk |
|---|---|---|---|---|
| Q1: deterministic 2024-2030 plan under waste and 50% discount surplus cases; fill `result1_1.xlsx` and `result1_2.xlsx` | Builds seven-year profit-maximization model with land/crop/season constraints; solves two surplus cases with DEGA | mostly | C038 OCR pages 1, 4-20 | Result workbooks are not independently verified. |
| Q2: uncertain sales, yield, cost, price, and planting risk; fill `result2.xlsx` | Adds uncertainty factors and CVaR objective; solves with DEGA | yes as author route | C038 OCR pages 1, 30+ | Official guidance allows risk modeling, but exact CVaR route is paper-specific. |
| Q3: substitutability/complementarity and correlations; simulate and compare with Q2 | Uses Spearman correlation, correlation heatmaps, and related constraints, then compares results | mostly | C038 OCR pages 1, 35+ | Need verify that correlations materially change constraints, not only plots. |
| Hard crop-land-season constraints | Lists 12 constraints including land capacity, no replanting, bean rotation, crop restrictions, fungi rules | yes | C038 OCR pages 1, 4-5 | Exact formulas need image/code verification. |
| Convenience of field management | Adds crop dispersion and area lower-bound style constraints | partially | C038 OCR pages 1, 4-5 | Thresholds are author choices; official guidance treats these as soft constraints. |

## 4. Artifact Verification

| Required artifact | Official template exists? | Paper result file exists? | Body-result consistency verified? | Evidence | Confidence impact |
|---|---|---|---|---|---|
| `result1_1.xlsx` | yes | no | no | official template copied | cannot verify paper's submitted deterministic-waste plan |
| `result1_2.xlsx` | yes | no | no | official template copied | cannot verify paper's submitted discount plan |
| `result2.xlsx` | yes | no | no | official template copied | cannot verify paper's submitted uncertainty plan |
| appendix code | not official template | snippets only | no | OCR appendix | code reproduction confidence reduced |

## 5. Evidence Confidence

| Claim or section | Evidence source | Verification status | Confidence | Limitation |
|---|---|---|---|---|
| C题 is a multi-year crop planning optimization with templates | official problem statement and attachments | verified | high | workbook schema not deeply parsed here |
| C038 uses DEGA for Q1/Q2/Q3 | C038 OCR | readable | medium-high | code not independently runnable |
| C038 uses CVaR in Q2 | C038 OCR | readable | medium-high | exact objective has OCR noise |
| C038 uses Spearman correlation in Q3 | C038 OCR | readable | medium-high | correlation constraints need reproduction |
| official guidance emphasizes MILP/solver/feasibility checks | Tan guidance OCR | readable | high | none material |

## 6. Problem Essence

This is a multi-year constrained resource-allocation problem with land, crop, season, rotation, sales-cap, and management-convenience constraints. The core challenge is to keep the optimization model faithful to agronomic and template constraints while gradually adding uncertainty and correlation.

## 7. Overall Modeling Pipeline

```text
official workbook parsing
-> land-crop-season-year decision variables
-> deterministic profit model and surplus-sales interface
-> hard/soft constraint system
-> uncertainty and risk layer
-> correlation/substitution/complementarity layer
-> feasibility and template-output audit
```

## 8. Data Flow And Result Flow

| Producer | Consumer | Interface |
|---|---|---|
| `附件1.xlsx` | constraint model | land type, area, crop suitability |
| `附件2.xlsx` | parameter model | 2023 planting, yield, cost, price, sales basis |
| decision variable table | objective and constraints | crop area by year, season, land, crop |
| production amount | sales revenue model | normal sales amount, surplus amount, discounted/wasted amount |
| uncertainty generator | Q2/Q3 model | sampled sales, yield, cost, price |
| correlation model | Q3 constraints/simulation | crop association and parameter correlation |
| optimization output | official templates | result workbook entries |

## 9. Model Interface Analysis

The most important interfaces are:

- production amount -> normal sales amount -> surplus amount,
- land/crop/season feasibility -> decision variable domain,
- Q1 deterministic plan -> Q2 uncertainty extension,
- Q2 independent uncertainty -> Q3 correlated uncertainty,
- model output -> official result templates.

Any solution that reports only profit without checking these interfaces is incomplete.

## 10. Paper Strengths

- The paper gives a whole-problem model chain from deterministic planning to uncertainty and correlation.
- It recognizes soft management constraints such as dispersion and minimum planting area.
- It uses visual evidence such as heatmaps and profit curves.
- It includes risk-oriented modeling through CVaR and sensitivity/robustness analysis.

## 11. Risks And Weaknesses

- DEGA is not the official default; official guidance warns against blind metaheuristics.
- Feasibility and approximation quality must be verified more strongly than the paper OCR allows.
- Original result workbooks are unavailable, so official-template consistency is unverified.
- Correlation heatmaps must be tied to model constraints; otherwise they are only descriptive.
- Exact results and code cannot be trusted from OCR alone.

## 12. Transferable Experience

1. Start by building the workbook-to-model data contract.
2. Separate hard agronomic constraints from soft management preferences.
3. Preserve production/sales/surplus variables as a clear interface.
4. Add uncertainty as an extension of the deterministic model, not a separate model.
5. For heuristics, require feasibility checks and quality evidence.
6. Treat official result templates as mandatory artifacts.

## 13. Non-Transferable Parts

- C038's exact DEGA operators and parameter settings.
- Reported total profits such as 21533950.7, 17925814.6, 17098212.4, and 21799420.9 yuan without reproduction.
- Exact crop-correlation coefficients and Spearman constraints.
- Exact heatmap layouts and appendix code.

## 14. Recommended Knowledge Cards

| Card | Type |
|---|---|
| `CUMCM_2024_C_crop_planning_progressive_chain` | problem_decomposition |
| `CUMCM_2024_C_workbook_to_optimization_contract` | data_processing |
| `CUMCM_2024_C_land_crop_season_milp_constraints` | model_module |
| `CUMCM_2024_C_surplus_sales_linearization_interface` | model_interface |
| `CUMCM_2024_C_uncertainty_risk_cvar_extension` | model_module |
| `CUMCM_2024_C_feasibility_template_audit_gate` | validation_pattern |
| `CUMCM_2024_C_strategy_heatmap_result_reporting` | writing_pattern |

## 15. Confidence And Limitations

Overall confidence: high for problem requirements and official guidance; medium-high for C038 model structure; medium for formulas, code, and numerical results.
