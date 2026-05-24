# CUMCM 2023 C Presentation Note

## Reusable Presentation Patterns

1. A pipeline figure should show the decision chain from raw data to Q1 analysis, Q2 category plan, Q3 item plan, and Q4 missing-data diagnosis.
2. Q1 figures should support later model choices: time effect, distribution, correlation, and substitute/complement relation.
3. Q2 tables should show date, weekday, category, predicted demand, replenishment quantity, price, cost, loss rate, and expected profit.
4. Q3 tables should show selected item, category, quantity, price, whether the 2.5 kg constraint is met, and category demand contribution.
5. Q4 should be a mapping table: data item, collection source, improved model component, expected benefit, feasibility/economic cost.

## Abstract-Writing Implication

A strong abstract should not simply list four problems. It should state:

```text
data cleaning and daily panel construction
-> demand relation discovery
-> category-level replenishment-pricing model
-> item-level selection and optimization
-> key decision results and validation evidence
-> missing data recommendations tied to model weaknesses
```

## Risks

- Do not overstate "profit improved" without a reproducible baseline.
- Do not present algorithm names as the contribution.
- Do not hide the Q2-to-Q3 interface: category demand and item selection must be visibly connected.
