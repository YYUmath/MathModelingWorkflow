# CUMCM 2022 A Reproduction Note

## Available Reproduction Inputs

| Input | Local path | Status |
|---|---|---|
| Official problem statement | `00_raw_papers/CUMCM_2022_A/CUMCM_2022_A_problem_statement.txt` | readable |
| Official attachments | `00_raw_papers/CUMCM_2022_A/problem_attachment_cn/附件1.gif`; `附件2.gif`; `附件3.xlsx`; `附件4.xlsx` | files exist; workbook schema audit pending |
| Official result templates | `result1-1.xlsx`; `result1-2.xlsx`; `result3.xlsx` | files exist |
| A001 paper OCR | `00_raw_papers/CUMCM_2022_A/A001_official_paper_ocr.txt` | readable with formula/code noise |
| Official guidance OCR | `00_raw_papers/CUMCM_2022_A/official_guidance_A_ocr.txt` | readable with formula noise |
| Paper submitted result files | not found | unavailable |
| Paper original code files | not found as downloadable files | appendix images/OCR only |

## Reproduction Decision

Do not mark A001 as reproduced.

Reasons:

1. The official display page provides the paper as images.
2. Appendix code is visible only through OCR and contains symbol/operator noise.
3. No submitted `result1-1.xlsx`, `result1-2.xlsx`, or `result3.xlsx` files from A001 were found.
4. Paper tables and reported optimal values cannot be checked against submitted artifacts.
5. The `paddleocr-local` OCR environment does not include `openpyxl`, so workbook schema audit should be performed in a suitable project environment before formal reproduction.

## Completed Synthetic Interface Validation

Date: 2026-05-25

Script:

```text
05_scripts/reproduce_cumcm_2022_a_wave_synthetic.py
```

Report:

```text
06_outputs/tables/cumcm_2022_a_wave_synthetic/reproduction_report.md
```

Generated artifacts:

1. `parameter_table.csv`;
2. `damping_scan.csv`;
3. `solver_comparison.csv`;
4. `power_window_sensitivity.csv`;
5. `time_series_sample.csv`;
6. `artifact_manifest.csv`;
7. `power_scan.svg`;
8. `reproduction_report.md`.

Validation result:

1. the synthetic heave-only ODE chain runs end to end;
2. RK4 was checked against `scipy.integrate.solve_ivp`;
3. the average-power objective is computed from relative velocity;
4. the best damping in the synthetic grid is not a boundary point;
5. step-size and averaging-window sensitivity were recorded.

Boundary:

This is not an A001 exact reproduction. The synthetic parameters are not paper parameters, the official result workbooks are not filled, and the A001 numerical claims remain unreproduced. This run supports the pipeline as a `validated_reference` only.

## Recommended Future Reproduction Plan

1. Audit `附件3.xlsx`, `附件4.xlsx`, and the official result templates using a spreadsheet-capable environment.
2. Rebuild the heave-only ODE from the official statement and official guidance, not from OCR code.
3. Verify the linear-damping case against a deterministic or analytical baseline before using a genetic algorithm.
4. Implement:
   - Q1 constant and nonlinear damping simulation;
   - Q2 average-power objective and damping optimization;
   - Q3 heave-pitch simulation;
   - Q4 double-damping optimization.
5. Compare reproduced headline values against A001 only as paper-body claims:
   - Q2 constant damping: 229.6819 W, `Ch = 37639`;
   - Q2 nonlinear damping: 230.0163 W, coefficient `81478`, exponent `0.3377`;
   - Q4: 316.5807 W, `Ch = 58944`, `Cp = 98227`.
6. Export official result templates and verify selected paper rows against generated files.

## Reusable Code Pattern Candidates

| Candidate | Maturity | Notes |
|---|---|---|
| ODE solver to average-power objective | candidate | Should become a template only after a clean implementation is tested. |
| Official xlsx template export | candidate | Needs workbook schema audit. |
| Dynamic model sanity checks | candidate | Period and perturbation checks need code-level implementation. |

## Current Reproduction Confidence

| Component | Confidence |
|---|---|
| Official problem statement | high |
| Broad A001 modeling route | medium-high |
| Exact formulas | medium |
| Appendix code | low-medium |
| Numerical reproduction | low |
| Submitted workbook consistency | low |
