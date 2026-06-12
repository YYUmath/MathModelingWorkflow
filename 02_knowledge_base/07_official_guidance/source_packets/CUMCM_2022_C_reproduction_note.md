# CUMCM 2022 C Reproduction Note

## Available Reproduction Inputs

| Input | Local path | Status |
|---|---|---|
| Official problem statement | `00_raw_papers/CUMCM_2022_C/CUMCM_2022_C_problem_statement.txt` | readable |
| Official attachment | `00_raw_papers/CUMCM_2022_C/problem_attachment_cn/附件.xlsx`; working copy `00_raw_papers/CUMCM_2022_C/C_attachment.xlsx` | schema audited |
| C155 paper OCR | `00_raw_papers/CUMCM_2022_C/C155_official_paper_ocr.txt` | readable with formula/code noise |
| Official guidance OCR | `00_raw_papers/CUMCM_2022_C/official_guidance_C_ocr.txt` | readable with formula/table noise |
| Paper submitted result files | not found | unavailable |
| Paper original code files | not found as downloadable files | appendix images/OCR only |

## Reproduction Decision

Do not mark C155 as reproduced.

Reasons:

1. The official display page provides the paper as images.
2. Appendix code is visible only through OCR and contains syntax/operator noise.
3. No submitted support files or original code files from C155 were found.
4. Exact classification thresholds, clustering labels, sensitivity intervals, and association matrices were not recomputed.

## Verified Data Facts

The official attachment was inspected with workspace Python/openpyxl:

| Sheet | Rows | Columns | Notes |
|---|---:|---:|---|
| `表单1` | 59 | 5 | metadata: artifact ID, decoration, type, color, weathering |
| `表单2` | 70 | 15 | known component percentages |
| `表单3` | 9 | 16 | unknown component percentages and weathering status |

For `表单2`, 69 data rows were checked by component-sum rule:

- valid rows within 85%-105%: 67;
- invalid rows: sample `15` with sum 79.47, sample `17` with sum 71.89.

## Recommended Future Reproduction Plan

1. Build a clean data-audit script for workbook schema, missing counts, row sums, and invalid rows.
2. Implement normalization and explicit zero-handling before CLR/ILR transformation.
3. Reproduce Q1 factor tests with expected-count checks and Fisher/Yates alternatives where needed.
4. Compare at least two weathering restoration baselines:
   - transformed-space mean shift;
   - clustering/trend-stage model.
5. Implement Q2 type classification with cross-validation or repeated holdout, not only training accuracy.
6. Implement variable-selected clustering for subclasses and report cluster metrics.
7. Apply the identical preprocessing/classifier interface to Sheet 3.
8. Compare raw and transformed association matrices for Q4 and explain closure effects.

## Reusable Code Pattern Candidates

| Candidate | Maturity | Notes |
|---|---|---|
| official xlsx schema and validity audit | candidate | Useful for all attachment-driven data problems. |
| compositional preprocessing pipeline | candidate | Needs zero-handling and inverse-transform decisions. |
| classifier-to-unknown prediction interface | candidate | Strong Q2-to-Q3 reusable interface. |
| clustering stability report | candidate | Useful for subclassification tasks. |
| transformed association comparison | candidate | Useful for compositional correlation warnings. |

## Current Reproduction Confidence

| Component | Confidence |
|---|---|
| Official problem statement | high |
| Official workbook schema and invalid-row count | high |
| Broad C155 modeling route | medium-high |
| Exact formulas and tables | medium |
| Appendix code | low-medium |
| Numerical reproduction | low |
| Submitted support-file consistency | low |

## Minimal Reproduction Command Target

No runnable reproduction command exists yet. A future project-level implementation should provide a command such as:

```text
python run_all.py --case CUMCM_2022_C_composition_demo
```

The command should audit the workbook, build transformed matrices, run baseline classification/clustering/restoration checks, and export result tables and figures.
