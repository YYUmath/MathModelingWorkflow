# CUMCM 2023 C Case Study: C228 Vegetable Pricing And Replenishment

## 1. Source And Input Completeness

| Item | Status | Evidence | Confidence | Notes |
|---|---|---|---|---|
| Official problem statement exists and is readable | yes | `00_raw_papers/CUMCM_2023_C/CUMCM_2023_C_problem_statement.txt` | high | Extracted from official C problem PDF. |
| Official attachments exist | yes | four xlsx files under `00_raw_papers/CUMCM_2023_C/problem_attachment_cn/` | high | Category info, sales details, wholesale price, and loss rate are readable. |
| Official result templates exist | no explicit template | official problem asks for concrete decisions but no separate result workbook | high | Unlike 2023A/B, no result template workbook was found in the official C attachment. |
| Official excellent paper exists | yes | C228 official display page | high | Official display page with 70 article image pages. |
| Excellent paper text extractable | yes, OCR | `C228_official_paper_ocr.txt` | medium-high | Formula and table OCR may contain noise. |
| Paper result files exist as separate artifacts | not verified | official display provides image pages only | low | C228 appendix lists code/support files, but original files are unavailable. |
| Code or supplementary materials exist | appendix file list only | C228 OCR pages 31-35 | low-medium | The official display shows names of code/results, not runnable source files. |
| Official post-contest guidance exists | yes | `CUMCM_2023_C_official_guidance_note.md` | high | Official lecture by 王志勇, 58 pages OCRed. |

## 2. Scanned Paper Reading Note

- Reading method: official image pages downloaded and OCRed with `paddleocr-local`.
- Verifiable page range: C228 paper 70 article pages; official guidance 58 article pages.
- Unverified content: exact formulas, dense tables, appendix code, original optimization outputs, and C228 support files.
- Confidence reduction reason: OCR noise affects mathematical notation, item names, table values, and algorithm details.

## 3. Official Problem Requirements

| Official requirement | Paper response | Fully addressed? | Evidence source | Risk |
|---|---|---|---|---|
| Q1: analyze distribution laws and mutual relationships of category and item sales | Uses time-series decomposition, ACF, sales distribution analysis, partial correlation, and FP-Growth association analysis | mostly | C228 OCR pages 1, 7-16 | Some item-level association conclusions depend on OCR tables and support files unavailable for rerun. |
| Q2: at category level, analyze sales and cost-plus pricing relationship; give daily replenishment and pricing strategy for 2023-07-01 to 2023-07-07 maximizing profit | Uses double-log demand elasticity, LSTM cost/sales forecasts, price correction, and GBest-PSO optimization | mostly | C228 OCR pages 17-23 and appendices | Official guidance stresses weekday/weekend differences and replenishment-price coupling; C228's reported profit improvement is not independently verified. |
| Q3: for 2023-07-01 item-level plan, choose 27-33 available items with at least 2.5 kg per item and maximize revenue while satisfying category demand | Uses recent available items, filters slow movers, VIKOR demand scoring, and NSGA-II mixed encoding optimization | mostly | C228 OCR pages 24-27 and Appendix D | The exact Pareto selection and support files are unavailable; some constraints in OCR are hard to verify. |
| Q4: propose additional data and explain how they help the previous decisions | Suggests competitor pricing, consumer expected prices/sensitivity, income and consumption data | partly | C228 OCR pages 28-29 | Suggestions focus on pricing-side factors; official guidance also emphasizes operational inventory, daily replenishment, daily loss, weather, and feasibility/economy. |

## 4. Artifact Verification

| Required artifact | Official template exists? | Paper result file exists? | Body-result consistency verified? | Evidence | Confidence impact |
|---|---|---|---|---|---|
| category and item decision tables | no separate official template | appendix tables visible in paper OCR | no | C228 Appendix C/D OCR | Numerical result confidence is low-medium. |
| official sales detail attachment | yes | yes | schema verified | 878504 rows, 7 columns | Input data confidence high. |
| official wholesale price attachment | yes | yes | schema verified | 55983 rows, 3 columns | Input data confidence high. |
| official loss-rate attachment | yes | yes | schema verified | category and item sheets | Input data confidence high. |
| C228 appendix code/support files | not official template | names listed only | no | appendix file list includes `lstm.py`, `double_log.py`, `nsga_ii.py`, `spo.py`, result xlsx/docx files | Useful for workflow tracing, not accepted as runnable reproduction. |

## 5. Evidence Confidence

| Claim or section | Evidence source | Verification status | Confidence | Limitation |
|---|---|---|---|---|
| 2023C is a perishable retail demand-pricing-replenishment decision problem | official problem statement | verified | high | none material |
| C228 uses data cleaning, daily aggregation, ACF, partial correlation, and FP-Growth in Q1 | C228 OCR | readable | medium-high | exact association tables are OCR only |
| C228 uses double-log demand elasticity plus LSTM forecasts in Q2 | C228 OCR | readable | medium-high | code and training logs unavailable |
| C228 uses PSO/NSGA-II optimization routes | C228 OCR | readable | medium | original code unavailable |
| Official guidance emphasizes coupling between replenishment and price | official guidance OCR | readable | high | none material |
| C228 numerical decisions are optimal | C228 OCR + missing artifacts | not verified | low-medium | no runnable support files or submitted artifacts |

## 6. Problem Essence

This is a perishable retail decision chain. Sales are uncertain and time-dependent; price influences demand; replenishment is constrained by unknown future wholesale prices, loss rate, display requirement, and item availability. The modeling essence is to connect demand estimation, price response, replenishment quantity, loss handling, and item portfolio selection into one auditable profit decision.

## 7. Overall Objective

Use historical transaction, cost, category, and loss-rate data to explain sales patterns, then produce category-level and item-level replenishment and pricing decisions that maximize profit while preserving demand satisfaction and operational feasibility.

## 8. Subproblem Decomposition

| Subproblem | Role in whole solution | Required interface |
|---|---|---|
| Q1 distribution and relationship analysis | builds demand and relationship evidence | daily category/item panel, time effects, correlations, substitutable/complementary relationships |
| Q2 category decision | converts demand and price relationship into one-week category replenishment and price decisions | forecast demand/cost, loss rate, price elasticity, profit function |
| Q3 item decision | refines category plan into item selection and item-level quantities/prices | available items, category demand satisfaction, 27-33 item count, 2.5 kg display minimum |
| Q4 data suggestions | identifies missing variables that would improve future decisions | link each data item to demand, price, inventory, loss, or customer response model |

## 9. Logical Relation Among Subproblems

```text
official transaction/cost/loss/category data
-> Q1 daily aggregation, time-effect and relation analysis
-> Q2 category-level demand-price-cost-loss model
-> Q2 one-week replenishment and pricing decisions
-> Q3 item availability and selection under space/display constraints
-> Q3 item-level replenishment and pricing decisions
-> Q4 missing-data diagnosis based on model weaknesses
```

## 10. Overall Modeling Pipeline

C228's author route:

```text
data cleaning and natural joins
-> time/distribution/correlation/association analysis
-> double-log demand elasticity estimation
-> LSTM forecast of category cost and sales
-> price-elasticity correction
-> PSO category profit optimization
-> recent item filtering and VIKOR demand scoring
-> NSGA-II mixed decision optimization
-> data collection suggestions
```

Official guidance route:

```text
daily aggregation and abnormal/discount/return handling
-> time-effect decomposition and distribution fitting
-> correlation and price-demand relation analysis
-> price-elastic newsvendor or equivalent profit model
-> cost/loss/replenishment interface
-> item selection with diversity and service constraints
-> feasibility-aware data collection suggestions
```

## 11. Data Flow And Result Flow

| Producer | Consumer | Interface |
|---|---|---|
| attachment 1 category info | all aggregation stages | item to category mapping |
| attachment 2 sales detail | Q1/Q2/Q3 demand estimation | date, item, quantity, price, sale/return, discount flag |
| attachment 3 wholesale price | Q2/Q3 cost estimation | date-item wholesale cost |
| attachment 4 loss rate | Q2/Q3 replenishment-profit model | category/item loss rate |
| Q1 relationship analysis | Q2 and Q3 model selection | time effects, correlations, substitutes/complements |
| Q2 category optimization | Q3 category demand target | daily category quantity, price, margin/profit target |
| Q3 item optimization | final paper conclusion | selected items, item quantity, price, expected profit/demand satisfaction |
| Q4 missing-data diagnosis | future workflow improvement | inventory, replenishment, loss, weather, competitor, consumer data |

## 12. Model Interface Analysis

The strong interface is the economic decision chain: sales demand, price elasticity, cost, loss, and replenishment quantity all enter the profit expression. The weak interface risk is black-box stacking. LSTM forecasts, PSO, and NSGA-II are only meaningful if their inputs and constraints are consistent with the demand-price-replenishment relation. Official guidance provides the safer interface rule: define the replenishment-price coupling first, then choose a forecasting or optimization method.

## 13. Paper Narrative Structure

C228 has a competition-style flow: abstract, problem restatement, assumptions, symbols, data preprocessing, Q1 analysis, Q2 elasticity/forecast/optimization, Q3 item selection/optimization, Q4 suggestions, robustness/advantages/limitations, references, appendices. Its abstract is useful because it states the model chain and not just a problem list, but some claims about profit improvement and algorithm performance require unavailable support files.

## 14. Full-Problem Strengths

1. It connects data cleaning with later decision reliability rather than treating preprocessing as a formality.
2. It recognizes that price affects demand and introduces an explicit demand elasticity layer.
3. It distinguishes category-level continuous decisions from item-level mixed discrete-continuous decisions.
4. It lists support files and code modules, improving traceability even though the files are unavailable.
5. It includes a limitation about missing cross-price elasticity, which is a real weakness in retail pricing.

## 15. Full-Problem Risks And Weaknesses

1. LSTM, PSO, and NSGA-II results are not independently reproducible from the official display.
2. The author route may overemphasize advanced algorithms relative to the official guidance's interpretable economic inventory route.
3. Q4 suggestions are narrower than the official guidance because operational inventory and daily replenishment/loss data are underemphasized.
4. Profit improvement claims depend on unverified model outputs and should not be generalized.
5. OCR noise limits exact formula and appendix table verification.

## 16. Transferable Experience

- Convert high-frequency transactions into daily panels before modeling.
- Keep discount, return, loss rate, and item availability as explicit fields.
- Treat price-demand relation as an interface between forecasting and optimization.
- Separate category planning from item planning.
- Audit whether one-week decisions reflect weekday/weekend patterns.
- In Q4, explain how each extra data source would change a model component.

## 17. Non-Transferable Parts

- C228's exact LSTM parameters, PSO/NSGA-II settings, and numerical decisions.
- The claim that LSTM is preferable to Prophet, ARIMA, or simpler baselines in every retail contest problem.
- The exact selected item list outside the 2023C data.
- The specific profit uplift values without runnable code and support files.

## 18. Recommended Knowledge Cards

1. `CUMCM_2023_C_demand_price_replenishment_chain`
2. `CUMCM_2023_C_retail_transaction_daily_panel`
3. `CUMCM_2023_C_price_demand_replenishment_interface`
4. `CUMCM_2023_C_category_newsvendor_elastic_pricing`
5. `CUMCM_2023_C_item_selection_service_level_optimization`
6. `CUMCM_2023_C_workday_weekend_result_audit`
7. `CUMCM_2023_C_black_box_forecast_optimizer_pitfall`
8. `CUMCM_2023_C_data_collection_reasoning_pattern`

## 19. Confidence And Limitations

Problem fit confidence is high because official problem statement, attachments, official excellent paper, and official guidance are all available. Model and numerical-result confidence is medium because C228 is OCR-only and original support files are unavailable. Skill-update confidence is medium: the decision-chain pattern is valuable, but method-specific claims should remain card-level until repeated across more official cases.
