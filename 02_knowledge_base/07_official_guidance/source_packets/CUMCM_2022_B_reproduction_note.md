# CUMCM 2022 B Reproduction Note

## Available Reproduction Inputs

| Input | Local path | Status |
|---|---|---|
| Official problem statement | `00_raw_papers/CUMCM_2022_B/CUMCM_2022_B_problem_statement.txt` | readable |
| Official B attachment or data file | not found | not applicable |
| Official result template | not found | not applicable |
| B030 paper OCR | `00_raw_papers/CUMCM_2022_B/B030_official_paper_ocr.txt` | readable with formula/code noise |
| Official guidance OCR | `00_raw_papers/CUMCM_2022_B/official_guidance_B_ocr.txt` | readable with formula noise |
| Paper submitted result files | not found | unavailable |
| Paper original code files | not found as downloadable files | appendix images/OCR only |

## Reproduction Decision

Do not mark B030 as reproduced.

Reasons:

1. The official display page provides the paper as images.
2. Appendix code is visible only through OCR and contains syntax/operator noise.
3. No submitted support files or original code files from B030 were found.
4. Simulation tables and final adjustment results cannot be checked against original generated artifacts.
5. Dense formulas should be rederived from the official problem and guidance rather than copied from OCR.

## Recommended Future Reproduction Plan

1. Rebuild the Q1(1) localization primitive from the official statement and official guidance.
2. Implement two baseline geometric routes:
   - polar circle-intersection model;
   - sine-theorem model for selected angular-order cases.
3. Generate synthetic circular formations and verify that angle observations recover known receiver coordinates.
4. Implement Q1(2) ambiguity resolution for one additional unknown transmitter and test across receiver IDs.
5. Implement a circular adjustment prototype:
   - signal-selection table per round;
   - receiver-local angle generation;
   - angle/radius or standard-angle update;
   - residual table against target uniform circle.
6. Implement a cone-formation prototype based on structural invariants, preferably six-sector or equilateral-triangle cells.
7. Produce:
   - convergence trace;
   - initial/adjusted/ideal overlay figure;
   - information-use audit table;
   - final geometry residual table.

## Reusable Code Pattern Candidates

| Candidate | Maturity | Notes |
|---|---|---|
| angle-observation generator | candidate | Useful for verifying that coordinate data are not used directly by the receiver. |
| bearing-only localization primitive | candidate | Should become a script only after formula and ambiguity tests pass. |
| signal-round contract table | candidate | Could become a template for formation-adjustment projects. |
| geometry residual exporter | candidate | Useful for paper tables and validity audits. |

## Current Reproduction Confidence

| Component | Confidence |
|---|---|
| Official problem statement | high |
| Broad B030 modeling route | medium-high |
| Exact formulas | medium |
| Appendix code | low-medium |
| Numerical reproduction | low |
| Submitted support-file consistency | low |

## Completed Minimal Synthetic Reproduction

A synthetic bearing-only feasibility run now exists. It is not a reproduction of B030's exact formulas, coordinates, or simulation results.

Run command:

```text
python 05_scripts/reproduce_cumcm_2022_b_bearing_synthetic.py
```

Output report:

```text
06_outputs/tables/cumcm_2022_b_bearing_synthetic/reproduction_report.md
```

Generated artifacts include:

1. receiver-local angle observations;
2. localization residuals;
3. unknown-transmitter residual ranking;
4. signal-round contract;
5. information-use audit;
6. geometry residual audit;
7. formation overlay SVG;
8. artifact manifest.

Important finding:

The localization interface works on the synthetic case, but the unknown-transmitter example records symmetry ambiguity. One extra signal is not treated as universally sufficient without additional assumptions or observations.

## Minimal Reproduction Command Target

The synthetic command above satisfies the first minimal feasibility target. A future full project-level implementation should extend it toward:

```text
python run_all.py --case CUMCM_2022_B_geometry_demo
```

The command should generate angle observations, run localization and adjustment, and export residual tables and figures.
