# Perishable Retail Demand Pricing Replenishment Pipeline

| Field | Value |
|---|---|
| pattern_id | `perishable_retail_demand_pricing_replenishment_pipeline` |
| source_case | `02_knowledge_base/01_case_studies/CUMCM_2023_C_case_study.md` |
| source_material | CUMCM 2023 C official problem, C228 official excellent paper, official guidance |
| maturity | candidate |
| evidence_count | 1 |
| transferability | medium-high |
| risk_of_blind_imitation | medium-high |

## Applicable Problem Features

- Goods are perishable, sales and replenishment are daily decisions, and unsold inventory may be lost.
- Historical transactions include date, item, sales quantity, sales price, wholesale cost, discount or return markers, and loss rates.
- The final decision must include both pricing and replenishment quantities.
- Price affects demand, while cost and loss affect replenishment-profit balance.
- Item-level decisions are constrained by display capacity, item count, minimum display quantity, or diversity requirements.

## Pipeline

```text
official transaction/cost/category/loss data
-> clean returns, discounts, abnormal prices, and low-continuity items
-> aggregate category and item daily panels
-> analyze time effects, distribution laws, correlations, substitutes/complements
-> estimate or justify demand-price relationship
-> forecast or model future demand and cost with weekday/weekend awareness
-> build category-level replenishment-pricing profit model
-> refine into item selection and item-level decisions under space/display constraints
-> audit profit, demand satisfaction, loss handling, and weekday/weekend result pattern
-> propose missing data tied to concrete model improvements
```

## Stage Mapping

| Stage | Input | Output | Audit focus |
|---|---|---|---|
| Data panel construction | sales, category, wholesale price, loss rate | daily category/item panel | discount, return, abnormal price, and missingness handling |
| Demand structure analysis | daily panel | time effects, distributions, correlations | not only descriptive plots |
| Price-demand interface | sales quantity and prices | elasticity or other quantitative relation | method assumptions and causality caveat |
| Category decision | demand/cost/loss relation | one-week category price and replenishment plan | replenishment-price coupling, weekday/weekend differences |
| Item decision | recent available items and category targets | selected items, item quantities, item prices | 27-33 item count, 2.5 kg minimum, category demand satisfaction |
| Result audit | decision tables and profit formula | supported conclusion | no unsupported "profit improvement" claim |
| Missing-data diagnosis | model weaknesses | data collection recommendations | each data item must improve a model component |

## Blind-Imitation Risks

- Using LSTM, Prophet, PSO, NSGA-II, or simulated annealing as the pattern itself. The reusable pattern is the demand-price-replenishment interface.
- Forecasting sales first and optimizing later without showing how price changes demand.
- Treating item-level Q3 as a simple copy of category-level Q2.
- Ignoring returns, discounts, loss rates, and unavailable products.
- Listing weather, competitor, or consumer data in Q4 without explaining how each enters the model.
