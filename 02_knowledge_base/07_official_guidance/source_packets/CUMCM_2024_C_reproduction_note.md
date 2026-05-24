# CUMCM 2024 C Code Reproduction Note

## 1. Reproduction Status

| Item | Status | Confidence | Notes |
|---|---|---|---|
| Official problem statement | available | high | Local PDF and extracted text are stored under `00_raw_papers/CUMCM_2024_C/`. |
| Official workbooks | available | high | `附件1.xlsx`, `附件2.xlsx`, and three result templates are present. |
| Excellent paper code | snippets only | low-medium | C038 appendix code is visible through OCR, but not available as original runnable files. |
| Submitted result workbooks | not available | low | The official display page does not provide C038's submitted xlsx outputs. |
| Formula reproduction | partial | medium | OCR noise affects formula-level fidelity. |

## 2. Recommended Reproduction Scope

The reliable reproduction target is not C038's exact DEGA code. The safer target is a reusable competition-code skeleton:

```text
load official xlsx
-> normalize land/crop/season/year tables
-> build deterministic optimization model
-> fill result1_1/result1_2 templates
-> run uncertainty scenarios
-> fill result2 template
-> run feasibility/template audit
```

## 3. Code Architecture Recommendation

| Script | Responsibility | Input | Output |
|---|---|---|---|
| `load_crop_data.py` | parse official workbooks | `附件1.xlsx`, `附件2.xlsx` | normalized csv or parquet tables |
| `build_q1_model.py` | build deterministic decision variables, objective, and constraints | normalized tables | Q1 model object and solution table |
| `solve_q1.py` | solve waste and discount surplus cases | Q1 model | `result1_1.xlsx`, `result1_2.xlsx`, profit table |
| `generate_scenarios.py` | create Q2/Q3 uncertainty scenarios | official ranges and correlation settings | scenario table |
| `solve_q2_q3.py` | solve uncertainty and correlation extensions | Q1 base model and scenarios | `result2.xlsx`, comparison tables |
| `audit_templates.py` | check official templates and feasibility | output xlsx and model tables | audit report |
| `run_all.py` | reproduce complete workflow | config | manifest, tables, figures, templates |

## 4. Essential Audit Checks

- Every land-year-season area total must stay within land capacity.
- Crop-land suitability must hold for all positive planting areas.
- No continuous same-crop planting rule must be checked by land and season.
- Bean rotation must be checked across each required three-year window.
- Production, normal sales, surplus sales, and discounted or wasted amount must reconcile.
- Official result templates must be filled without missing required cells.
- If using a heuristic, infeasible individuals must be repaired or rejected and the final plan must pass the same audit.

## 5. What Not To Reproduce Blindly

- Exact C038 DEGA operators and parameters.
- OCR appendix code as authoritative runnable source.
- Reported total profits without rebuilding the workbook-to-result chain.
- Spearman correlation constraints unless the input data and transformation are explicitly reconstructed.

## 6. Reusable Code Pattern

This case supports a reusable `workbook -> optimization -> official-template audit` pattern for problems where the required answer is an external result file. The code commander should preserve an artifact manifest that maps each output workbook, table, figure, and paper conclusion back to a script and input source.
