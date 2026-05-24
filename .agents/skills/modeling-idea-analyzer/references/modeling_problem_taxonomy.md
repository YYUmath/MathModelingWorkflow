# Modeling Problem Taxonomy

Use this taxonomy to describe the modeling essence before selecting detailed methods.

## Non-Exclusive Task Types

| Task type | Core question | Typical outputs | Common risks |
|---|---|---|---|
| Evaluation | Which object, scheme, or state is better? | scores, ranks, grades, weights | arbitrary indicators, unsupported weights |
| Prediction | What will happen under time, space, or condition change? | forecasts, intervals, risk values | weak validation, extrapolation beyond data |
| Optimization | What decision minimizes or maximizes an objective under constraints? | decision variables, objective value, Pareto set | infeasible constraints, decorative objectives |
| Mechanism | What real-world relationship explains the phenomenon? | equations, state variables, parameters | invented mechanisms, unverifiable parameters |
| Simulation | What happens under repeated random or agent-based scenarios? | distributions, scenario outcomes | opaque rules, no validation |
| Classification or clustering | Which group or pattern does an object belong to? | labels, clusters, anomaly scores | labels not meaningful, weak feature design |
| Graph or network | How do nodes, flows, paths, or connections behave? | paths, centrality, communities, robustness | graph not justified by real relationships |
| Data processing | How are raw inputs transformed into model-ready data? | cleaned tables, features, templates | leakage, hidden assumptions |
| Validation | How reliable is the result? | sensitivity, robustness, error, comparison | validation disconnected from conclusions |

## Modeling Essence Questions

Ask these before choosing methods:

1. What is the decision object?
2. What is being predicted, evaluated, optimized, classified, or simulated?
3. What must be delivered to answer the official problem?
4. Which variables are observed, inferred, assumed, or decision variables?
5. Which constraints are hard constraints and which are preferences?
6. Which result from one subproblem must feed the next?
7. What would make a model invalid even if it runs?
