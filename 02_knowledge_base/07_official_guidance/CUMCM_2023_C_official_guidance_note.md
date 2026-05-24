# CUMCM 2023 C Official Guidance Note

## Source

| Field | Value |
|---|---|
| source | 2023 全国大学生数学建模竞赛 C 题讲评：蔬菜类商品自动定价与补货决策 |
| speaker | 王志勇 |
| official URL | https://dxs.moe.gov.cn/zx/a/hd_sxjm_sxjmstjp_2023sxjmstjp/231207/1869893.shtml |
| local OCR | `00_raw_papers/CUMCM_2023_C/official_guidance_wang_ocr.txt` |
| reading method | official image pages downloaded and OCRed with `paddleocr-local` |
| verifiable range | 58 article pages |
| confidence | high for main text, medium for dense formula/table details |

## Official Problem Emphasis

The lecture frames the problem as a perishable retail decision problem. The central modeling difficulty is not only demand forecasting. A good solution should connect demand, price, replenishment, cost, loss rate, item selection, and operational constraints.

## Problem 1 Guidance

Reusable points:

- Preprocess abnormal records, discounts, returns, and items without meaningful sales continuity.
- Aggregate transaction records into daily category-level and item-level panels before distribution or correlation analysis.
- Consider time effects in sales patterns.
- Description and visualization alone are insufficient; distribution laws should have statistical meaning.
- Correlation analysis should respect method assumptions.

Training implication:

Problem 1 should create usable state variables and relationship evidence for later pricing and replenishment models, not merely decorate the paper with exploratory figures.

## Problem 2 Guidance

Reusable points:

- Establish replenishment and pricing decisions under the objective of maximum profit.
- Analyze whether sales, replenishment, and price are related from both qualitative and quantitative viewpoints.
- If relationships exist, build explicit quantitative models.
- It is encouraged to treat replenishment and price as coupled decisions.
- The sales volume and replenishment quantity interface must be mathematically clear.
- Future one-week results should include concrete replenishment quantities and prices, and should reflect weekday/weekend differences.
- Forecast-period wholesale prices are unknown, so cost-plus rate and cost prediction should be handled carefully.
- When historical replenishment is unknown, estimating historical replenishment through sales and loss rate is a reasonable route.

Training implication:

The reusable pipeline is `demand distribution/forecast -> price elasticity -> cost/loss -> replenishment and price optimization -> weekday/weekend result audit`.

## Problem 3 Guidance

Reusable points:

- Build an item-selection model under the 27-33 item constraint and 2.5 kg minimum display requirement.
- Consider substitutability and complementarity among items.
- Quantify item diversity and category demand satisfaction.
- Q3 may borrow ideas from Q2, but category-level and item-level decisions must be distinguished.
- Different model or optimization schemes should be compared when possible.
- Item data are sparse; the guidance example does not force the same distribution-fitting strategy used at category level.

Training implication:

Q3 should not simply downscale Q2. It needs an item selection layer, a category service or demand-satisfaction layer, and a mixed discrete-continuous decision layer.

## Problem 4 Guidance

Reusable points:

- New data suggestions should include how each data type improves the model.
- Suggested data can include operational data such as daily replenishment, inventory tables, and daily loss rates; external data such as weather; and consumer data.
- Data collection feasibility and economic cost should be discussed.

Training implication:

Q4 is not a casual brainstorming paragraph. It should connect missing variables to concrete improvements in demand estimation, price elasticity, loss modeling, inventory state, or customer response.

## Official Method Route Shown In The Lecture

The lecture illustrates one possible route:

```text
daily data aggregation and anomaly processing
-> time-effect decomposition and distribution fitting
-> correlation and price-demand relation analysis
-> category-level newsvendor / price-elastic demand optimization
-> item-level selection and service-level constrained optimization
-> data collection suggestions tied to model weaknesses
```

The shown route uses interpretable inventory and economic modeling ideas such as lognormal distribution fitting, price elasticity, a newsvendor-style formulation, cost prediction, and simulated annealing. These are guidance examples, not exclusive required methods.

## Do Not Generalize Blindly

- Do not treat Prophet, simulated annealing, or newsvendor formulas as mandatory for every retail planning problem.
- Do not use a black-box optimizer before defining demand, cost, loss, and service constraints.
- Do not claim that a high forecast score alone proves the replenishment and pricing decision is valid.
- Do not write Q4 as a list of external factors without explaining how each data item enters a model.
