# Modeling Schema Library

This is a lightweight schema library inspired by hierarchical modeling-method-library ideas. It supports retrieval of modeling schemas before selecting detailed algorithms.

Each schema is a reusable modeling idea, not a mandatory method.

## Schema Format

| Field | Meaning |
|---|---|
| Essence | The underlying mathematical problem |
| Inputs | Data, assumptions, and parameters needed |
| Core model | Modeling structure |
| Outputs | What it produces |
| Best for | Conditions where it fits |
| Avoid when | Conditions where it is risky |
| Next module | Natural downstream model or paper section |

## Common Schemas

### Indicator Evaluation Schema

- Essence: evaluate objects using multiple indicators.
- Inputs: indicator data, direction, weights, normalization rule.
- Core model: entropy weight, AHP, TOPSIS, PCA-based evaluation, fuzzy comprehensive evaluation.
- Outputs: score, ranking, sensitivity of weights.
- Best for: scheme selection, regional assessment, quality scoring.
- Avoid when: indicators are arbitrary or output must be causal.
- Next module: robustness of weights, policy explanation.

### Forecast-Then-Optimize Schema

- Essence: predict demand or state, then optimize decisions.
- Inputs: historical data, forecast variables, constraints, decision variables.
- Core model: regression/time-series/ML forecast feeding optimization.
- Outputs: predicted demand plus decision plan.
- Best for: scheduling, resource allocation, capacity planning.
- Avoid when: forecast uncertainty is ignored.
- Next module: scenario analysis, robust optimization.

### Mechanism-To-Optimization Schema

- Essence: derive state equations or mechanism constraints, then optimize decisions.
- Inputs: physical relationships, parameters, feasible domain, objective.
- Core model: mechanism equations plus constrained optimization.
- Outputs: feasible decisions and interpretable trade-offs.
- Best for: engineering, physics, traffic, ecology, energy.
- Avoid when: mechanism variables cannot be estimated or verified.
- Next module: parameter sensitivity, feasibility test.

### Linked Rigid-Body Path Iteration Schema

- Essence: propagate the state of a connected rigid-body chain from a leading point moving on a known or parameterized path, then use physical feasibility gates to locate boundary events or admissible parameters.
- Inputs: leading-point path equation, initial state, fixed link/board geometry, path or speed parameters, collision or speed constraints, required result templates.
- Core model: leading-state generator -> follower position iteration -> follower velocity iteration -> collision/speed feasibility gate -> bisection or root search over time, pitch, path parameter, or leading speed.
- Outputs: all joint/handle positions and speeds, terminal feasible time, admissible path parameter, maximum feasible speed, reproducible result tables.
- Best for: linked-chain motion, path-constrained engineering geometry, geometric kinematics with hard collision or speed limits.
- Avoid when: objects are independent points, the path is not geometrically specified, feasibility is qualitative only, or a problem-specific collision checker cannot be built.
- Next module: mechanism-modeling-expert for equations, model-feasibility-tester for residual and boundary tests, model-interface-auditor for state-generator-to-feasibility interfaces.
- Evidence: `CUMCM_2024_A_case_study`, official guidance note, and candidate pipeline `linked_rigid_body_path_iteration_pipeline`.

### Simulation-To-Evaluation Schema

- Essence: simulate uncertain scenarios, then evaluate strategies.
- Inputs: scenario rules, distributions, strategy set, evaluation metrics.
- Core model: Monte Carlo, queueing, agent-based, cellular automata.
- Outputs: distribution of outcomes and strategy comparison.
- Best for: uncertainty, congestion, epidemics, stochastic demand.
- Avoid when: simulation rules are invented without validation.
- Next module: sensitivity and risk analysis.

### Graph-Mechanism Schema

- Essence: represent relationships as nodes, edges, paths, or flows.
- Inputs: network construction rule, node/edge attributes, flow or connectivity data.
- Core model: shortest path, max flow, centrality, community, robustness.
- Outputs: key paths, nodes, partitions, network risk.
- Best for: logistics, communication, contagion, transportation.
- Avoid when: graph edges have no real-world meaning.
- Next module: optimization or intervention strategy.

### Classification-Then-Decision Schema

- Essence: group objects first, then make differentiated decisions.
- Inputs: features, labels or clustering criteria, decision rules.
- Core model: clustering/classification plus downstream evaluation or optimization.
- Outputs: object types and type-specific decisions.
- Best for: user grouping, risk grading, pattern recognition.
- Avoid when: groups are not interpretable or not used later.
- Next module: tailored strategy or policy recommendation.
