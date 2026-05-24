# CUMCM 2023 C Reproduction Note

## Reproduction Status

| Item | Status | Confidence | Notes |
|---|---|---|---|
| official attachments | readable | high | four xlsx files are available and schema-checked |
| C228 code | not available as runnable files | low | paper appendix lists code filenames only |
| C228 result workbooks | not available | low | appendix lists support files, but official display does not expose them |
| official guidance formulas/results | OCR readable | medium | formulas and table values may contain OCR noise |

## Official Attachment Schema

| File | Rows | Columns | Use |
|---|---:|---:|---|
| `attachment1_category_info.xlsx` | 252 | 4 | item-category mapping |
| `attachment2_sales_detail.xlsx` | 878504 | 7 | transaction sales, returns, discounts, prices |
| `attachment3_wholesale_price.xlsx` | 55983 | 3 | item-day wholesale cost |
| `attachment4_loss_rate.xlsx` | 7 and 252 | 3 | category and item loss rates |

## Reusable Code Architecture For Future Practice

```text
load_raw_data.py
-> build_daily_panel.py
-> analyze_q1_patterns.py
-> estimate_price_demand.py
-> forecast_cost_demand.py
-> optimize_category_plan.py
-> optimize_item_plan.py
-> audit_decision_tables.py
-> run_all.py
```

## Required Artifact Manifest For A Reproduction

| Artifact | Purpose |
|---|---|
| cleaned daily category panel | Q1/Q2 model input |
| cleaned daily item panel | Q1/Q3 model input |
| price-demand parameter table | Q2/Q3 interface |
| forecast evaluation table | forecast evidence |
| category decision table | Q2 answer |
| item decision table | Q3 answer |
| profit and service audit table | conclusion support |
| data suggestion mapping table | Q4 answer |

## Reproduction Cautions

- Do not accept C228's profit improvement values without rerunning code.
- Do not OCR appendix code into runnable code without line-by-line repair and tests.
- If using LSTM or a heuristic optimizer, preserve seed, hyperparameters, objective definition, constraints, and baseline comparison.
- If using official-guidance examples, distinguish them from required official answers.
