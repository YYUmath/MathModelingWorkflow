# CUMCM 2024 B Reproduction Note

## 1. Available Reproduction Evidence

| Item | Status | Confidence | Notes |
|---|---|---|---|
| official problem statement | available | high | `00_raw_papers/CUMCM_2024_B/CUMCM_2024_B_problem_statement.txt` |
| official excellent paper body | OCR available | medium-high | `00_raw_papers/CUMCM_2024_B/B159_official_paper_ocr.txt` |
| official guidance | OCR available | medium-high | `00_raw_papers/CUMCM_2024_B/official_guidance_ocr.txt` |
| appendix code | visible in OCR | low-medium | code snippets are OCR noisy and should be reimplemented rather than copied |
| original submitted code files | not available | low | no downloadable code package was found in the official display page |
| result files | not available | low | no separate result artifacts were found |

## 2. Reproduction Boundary

Do not claim B159's numerical tables are reproduced until independent scripts run against the official problem parameters.

The correct reproduction target for training is:

1. rebuild the logic,
2. reproduce representative official-guidance style calculations,
3. compare approximate paper values only as sanity references,
4. keep paper-specific numerical claims marked as unverified if source code/result files are absent.

## 3. Recommended Code Architecture

```text
cumcm_2024_b_reproduction/
├─ run_all.py
├─ q1_sampling_plan.py
├─ q2_expected_profit_enumeration.py
├─ q3_state_decision_dp.py
├─ q4_uncertainty_propagation.py
├─ data/
│  └─ official_parameters.yaml
└─ outputs/
   ├─ q1_sampling_boundaries.csv
   ├─ q2_strategy_table.csv
   ├─ q3_strategy_trace.csv
   └─ q4_decision_change_table.csv
```

## 4. Reproduction Gates

| Gate | Check |
|---|---|
| parameter gate | all costs, prices, defect rates, and losses trace to the official table |
| sampling gate | `(n, L)` or equivalent rule records both sample size and defect-count threshold |
| strategy gate | Q2 has a complete strategy-code table before selecting a maximum |
| interface gate | disassembled uninspected parts cannot be reused as known-good parts |
| uncertainty gate | Q4 changes only the defect-rate input representation, not unrelated model logic |
| output gate | every result table includes indicator definition and unit |

## 5. Code Pattern Worth Preserving

The reusable code idea is a small decision engine with explicit state fields:

```text
item_type
quality_state: unknown / known_good / known_bad
inspection_status
stage
cost_so_far
expected_profit
```

This is more reusable than OCR-copying the paper's appendix scripts.

## 6. Non-Reproducible Or Low-Confidence Parts

- Exact B159 formula expressions copied from OCR.
- Appendix R/Python snippets with corrupted operators or variable names.
- Reported profit values unless independently recomputed.
- Any claim that B159's submitted files matched paper tables.
