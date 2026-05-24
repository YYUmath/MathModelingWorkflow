# CUMCM 2024 B Modeling Idea Report

## 1. Modeling Essence

The whole problem is a quality-control economic decision chain:

```text
sampling evidence
-> defect-rate belief or bound
-> inspection/disassembly/replacement strategy
-> expected profit/cost
-> uncertainty-aware rerun
```

The modeling idea should therefore start from information state and decision objective, not from a single statistical or optimization method.

## 2. Candidate Route Comparison

| Route | Core idea | Data demand | Difficulty | Interpretability | Paper value | Main risk |
|---|---|---|---|---|---|---|
| conservative route | official-guidance style `(n,L)` sampling plan + expected-profit enumeration + interval/worst-case Q4 | low-medium | medium | high | high | may be less innovative, but strongest official alignment |
| moderate innovation route | Q2 exact enumeration + Q3 state-decision dynamic programming + Q4 Bayesian or interval uncertainty | medium | medium-high | medium-high | high | must audit state interfaces and avoid unverified optimality |
| high-risk route | stochastic dynamic programming or POMDP over latent quality states | high | high | medium | medium-high | easy to overbuild and lose contest clarity |

## 3. Recommended Main Route

Use the moderate route, filtered by official guidance:

1. Q1: formulate a sampling plan with sample size and defect-count threshold; show confidence/risk through OC curve or binomial calculation.
2. Q2: enumerate feasible inspection/disassembly strategies; define expected-profit indicator before ranking.
3. Q3: build production graph states and decisions; use DP or structured enumeration only after quality-state interfaces are explicit.
4. Q4: propagate sampling uncertainty by interval/worst-case bounds or posterior distributions; compare how decisions change.

## 4. Backup Route

If DP implementation becomes unstable, use the official-guidance simplification:

- group semi-product stage decisions,
- treat all-part inspection vs no-part inspection as main branches,
- carry detected qualified semi-products as known-good inputs to final assembly,
- present result as a good structured strategy rather than claiming global optimum.

## 5. Models Or Routes To Avoid

- A sample-size formula that does not use the observed number of defectives.
- A Q4 route that treats sampled defect rates as exact known constants.
- A production decision table that mixes batch-average profit and qualified-product profit.
- A black-box optimizer that outputs strategies without explaining inspection, disassembly, and customer-return logic.
- Machine-learning prediction models; the problem is not data-rich prediction.

## 6. Minimum Feasibility Tests

| Test | Purpose | Expected evidence |
|---|---|---|
| sampling boundary test | verify accept/reject rule changes with defect count | small table of `(n, defective_count, decision, risk)` |
| Q2 strategy enumeration test | verify all strategy codes and profit definitions | 16-row table for one official scenario |
| disassembly interface test | ensure uninspected recycled parts are inspected | trace for one defective-return scenario |
| Q3 small graph test | verify DP or enumeration on a toy two-stage graph | reproducible strategy and profit |
| Q4 uncertainty test | compare point-rate and worst-case/posterior decisions | decision-change table |

## 7. Training Takeaway

For future competition problems, this case should teach `modeling-idea-analyzer` to ask:

1. What information does sampling create?
2. Which downstream decisions consume that information?
3. Is quality status known, uncertain, or reset by inspection?
4. What economic indicator is being optimized?
5. Does uncertainty change the selected strategy?
