# LaTeX Layout Review

Project: `Mock2026_UrbanFlood_Stage1_5_PressureTest`

Date: 2026-05-28

## 1. Build Result

| Item | Result |
|---|---|
| Source | `08_paper/urban_flood_pressure_test_draft.tex` |
| Final PDF | `08_paper/urban_flood_pressure_test_draft.pdf` |
| Compiler used | `pdflatex` |
| Compile passes | 2 |
| Page count | 7 |
| Final PDF size | about 870 KB |
| Fatal errors | none |
| Overfull/underfull warnings | none detected |

## 2. Issues Found and Fixed

| Issue | First-Pass Symptom | Fix |
|---|---|---|
| Title line break | The last character of the title was isolated on a new line. | Manually split the title into two balanced lines and adjusted title size. |
| Figure language | Matplotlib figures used English labels and titles. | Updated `05_code/run_all.py` to generate Chinese chart titles, axes, legends, and scenario labels. |
| PNG inclusion instability | `xelatex` generated XDV but `xdvipdfmx` crashed in this local Windows TeX Live environment. | Converted figures to JPEG and used `pdflatex`, which compiled successfully. |

## 3. Visual QA Result

Rendered previews were checked for:

1. first-page title, abstract, and section entry;
2. symbol table and formulas;
3. figure/table pages;
4. Chinese labels and units;
5. obvious overlap, clipping, or unreadable content.

No obvious layout defect remains after the final pass.

## 4. Residual Notes

The PDF is suitable as a pressure-test draft for manual review. For a real contest paper, the next layout refinements should be content-driven rather than pure formatting: add a route diagram, annotate key figure thresholds, and include a code/artifact appendix.
