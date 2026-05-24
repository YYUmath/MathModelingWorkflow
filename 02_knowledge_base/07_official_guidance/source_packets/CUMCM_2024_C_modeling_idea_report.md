# CUMCM 2024 C Modeling Idea Report

## 1. Modeling Essence

The whole problem is a multi-year crop-planning optimization chain:

```text
official workbook data
-> land-crop-season-year decision variables
-> deterministic profit and surplus-sales logic
-> hard agronomic constraints and soft management constraints
-> independent uncertainty and risk
-> correlated uncertainty and crop relationships
-> official template output and feasibility audit
```

The modeling idea should therefore begin with the data contract, decision variables, and feasibility constraints. Solver choice comes later.

## 2. Candidate Route Comparison

| Route | Core idea | Data demand | Difficulty | Interpretability | Paper value | Main risk |
|---|---|---|---|---|---|---|
| conservative route | MILP-style deterministic model plus scenario sampling for uncertainty and correlation | medium | medium | high | high | may need careful linearization of surplus sales and rotation rules |
| moderate innovation route | deterministic MILP core plus CVaR or risk-penalty extension, then correlation-constrained simulation | medium-high | medium-high | medium-high | high | risk model must be traceable and not decorative |
| high-risk route | large metaheuristic or hybrid heuristic for all years, land types, uncertainty, and correlation at once | high | high | medium | medium-high | easy to produce infeasible plans or weak optimality evidence |

## 3. Recommended Main Route

Use a solver-aware moderate route filtered by official guidance:

1. Parse the official workbooks into land, crop, season, year, yield, cost, price, and expected-sales tables.
2. Define area decision variables by land, crop, season, and year.
3. Build the Q1 deterministic model with explicit production, normal-sales, surplus-sales, and profit variables.
4. Add hard constraints for land capacity, crop-land suitability, season rules, no continuous planting, and bean rotation.
5. Add soft management constraints or indicators separately, such as minimum planting area or crop dispersion.
6. Extend Q1 into Q2 through independent uncertainty sampling and a risk term such as CVaR or expected profit with risk penalty.
7. Extend Q2 into Q3 by adding parameter correlations and crop substitution/complementarity only when those relations change model variables, constraints, or scenario generation.
8. Audit the final plan against official result templates.

## 4. Backup Route

If full MILP implementation becomes unstable, use a structured heuristic only after the deterministic model contract is explicit:

- keep the same decision variables and constraints,
- use repair steps to force land capacity, suitability, no replanting, and bean rotation,
- compare heuristic output with a small MILP subproblem or relaxed bound,
- report feasibility checks before profit comparisons.

## 5. Models Or Routes To Avoid

- Treating DEGA, GA, or any metaheuristic as the first modeling decision.
- Reporting total profit without showing land, season, rotation, and template feasibility.
- Using correlation heatmaps only as illustrations without feeding them into constraints or scenario generation.
- Blending hard agronomic constraints with soft management preferences without stating which is which.
- Copying C038's exact reported profits or algorithm parameters without reproducing the official workbook workflow.

## 6. Minimum Feasibility Tests

| Test | Purpose | Expected evidence |
|---|---|---|
| workbook schema test | verify official xlsx fields become model tables | field mapping table and row/column counts |
| deterministic constraint test | verify all land/crop/season rules | infeasibility count is zero on generated plan |
| surplus-sales interface test | verify production, normal sales, surplus, and discount/waste logic | small crop-year example with equations |
| uncertainty scenario test | verify sampled sales, yield, cost, and price obey official ranges | scenario summary table |
| correlation test | verify Q3 relation changes model or scenario logic | before/after correlation or constraint evidence |
| template audit | verify official output xlsx can be filled from model output | template coverage and missing-cell report |

## 7. Training Takeaway

For future competition problems, this case should teach `modeling-idea-analyzer` to ask:

1. What official artifact must be produced?
2. What is the decision-variable granularity?
3. Which constraints are hard feasibility rules and which are soft management preferences?
4. How does each later question extend the previous model?
5. Does the chosen algorithm provide feasibility and quality evidence?
6. Are figures and tables proving the plan, or only decorating the paper?
