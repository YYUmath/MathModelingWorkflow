# CUMCM 2023 A Code Reproduction Note

## 1. Reproduction Status

| Item | Status | Confidence | Notes |
|---|---|---|---|
| Official problem statement | available | high | Local PDF and extracted text are stored under `00_raw_papers/CUMCM_2023_A/`. |
| Official attachment | available | medium-high | `附件.xlsx` exists but has not yet been deeply parsed. |
| Official result templates | available | high | `result2.xlsx` and `result3.xlsx` are present. |
| Excellent paper code | OCR snippets only | low-medium | A0165 appendix code cannot be treated as original runnable source. |
| Submitted result workbooks | not available | low | Official display page does not provide A0165's submitted templates. |

## 2. Recommended Reproduction Scope

The reliable reproduction target is a reusable heliostat-field workflow, not exact A0165 appendix code:

```text
load official constants and attachment
-> compute solar state and DNI
-> compute mirror normals and vertices
-> compute cosine, shadow/blocking, atmospheric, and truncation efficiencies
-> reproduce Problem 1 tables
-> generate Q2/Q3 candidate layouts
-> fill result templates
-> audit rated output and constraints
```

## 3. Code Architecture Recommendation

| Script | Responsibility | Input | Output |
|---|---|---|---|
| `load_heliostat_data.py` | parse official attachment and constants | `附件.xlsx`, config | normalized mirror and field tables |
| `solar_geometry.py` | compute sun altitude, azimuth, and DNI | time samples and location | solar-state table |
| `mirror_geometry.py` | compute normals, vertices, and coordinate transforms | mirror/tower/receiver tables | geometry table |
| `optical_efficiency.py` | compute component efficiencies | solar state and geometry | efficiency table |
| `solve_q1.py` | reproduce Q1 official tables | attachment and evaluator | monthly/yearly result tables |
| `layout_search.py` | run structured Q2/Q3 search | evaluator and design bounds | candidate layout tables |
| `fill_templates.py` | write official templates | final layout tables | `result2.xlsx`, `result3.xlsx` |
| `audit_results.py` | check rated output and constraints | templates and reproduced outputs | audit report |
| `run_all.py` | reproduce complete workflow | config | manifest, tables, figures, templates |

## 4. Essential Audit Checks

- Reflected center ray points to receiver center.
- Component efficiencies stay in valid ranges.
- Shadow/blocking and truncation checks have a toy-case validation.
- Q2/Q3 layouts satisfy field radius, tower exclusion, mirror-size, installation-height, and spacing constraints.
- Yearly average output meets the 60 MW rated threshold.
- Unit mirror-area output is computed with the same total mirror area used in the design table.
- `result2.xlsx` and `result3.xlsx` are filled from the final model output.

## 5. What Not To Reproduce Blindly

- A0165's exact ternary-search and Monte Carlo parameters.
- OCR appendix code as authoritative code.
- OCR-read Q2/Q3 output values without rechecking the 60 MW constraint.
- Any heuristic layout result without independent feasibility and rated-output audit.

## 6. Reusable Code Pattern

This case supports a reusable `mechanism evaluator -> optimizer -> official-template audit` code pattern. The most important preservation target is the evaluator interface, because every later optimization route depends on it.
