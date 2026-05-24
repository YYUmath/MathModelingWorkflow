# CUMCM 2023 C Modeling Idea Report

## Modeling Essence

The whole problem is a perishable retail decision chain. The main modeling interface is:

```text
demand under time and price effects
-> replenishment quantity under loss and unknown future cost
-> price under cost-plus and demand response
-> item portfolio under display and diversity constraints
-> profit and demand-satisfaction audit
```

## Candidate Routes

| Route | Core idea | Strength | Main risk | Evidence |
|---|---|---|---|---|
| Conservative official-guidance route | daily panel, time effect, distribution fitting, price elasticity, newsvendor-style profit model, simulated annealing or structured search | interpretable and close to official lecture | may be less impressive if not supported by strong visuals and baseline tests | official guidance |
| Moderate innovation route | interpretable demand-price interface plus tested forecast baseline set, then constrained optimization | balances evidence and performance | requires careful interface audit | official guidance plus C228 |
| High-risk high-reward route | LSTM/GBest-PSO/NSGA-II or other black-box forecasting-optimization stack | can produce rich algorithm narrative | high risk of decorative algorithm stacking and weak reproducibility | C228 author choice |

## Recommended Main Route For Future Similar Problems

Use the moderate innovation route:

1. Build a daily category/item panel with explicit discount, return, cost, and loss fields.
2. Establish a price-demand relation or a defensible demand model.
3. Forecast future cost and baseline demand with at least one interpretable baseline.
4. Optimize category decisions with explicit profit and loss terms.
5. Convert category decisions into item-level selection under item-count, display, and category service constraints.
6. Audit daily results and explain missing data by model component.

## Routes To Avoid

- Forecast-only solutions that do not optimize price and replenishment together.
- Optimizer-first solutions with undefined demand, cost, and loss interfaces.
- Q3 solutions that simply rank top-selling items without satisfying the 27-33 item and 2.5 kg constraints.
- Q4 answer lists that do not state how each data source improves a model.
