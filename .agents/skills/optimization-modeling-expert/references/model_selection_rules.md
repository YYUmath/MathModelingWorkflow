# Model Selection Rules

This file records selection rules for optimization-modeling-expert.

## General decision criteria

Choose a model based on:

1. Whether the model answers the subproblem.
2. Whether required data are available.
3. Whether assumptions are acceptable.
4. Whether results are interpretable.
5. Whether implementation is feasible.
6. Whether validation can be performed.
7. Whether the method fits the whole-problem modeling pipeline.

## Update rule

Add new selection rules only when they are generally useful across future problems.

## APMCM 2024 Chinese Optimization Candidates

Source basis: APMCM 2024 Chinese track official problem statements A and C. Evidence level is official problem statements only; no official excellent-paper full text or post-contest guidance was available during extraction. Keep these as reference-level rules until more source cases confirm them.

### Engineering or geometry-driven optimization

When an optimization problem starts from diagrams, structural dimensions, or engineering parameters, first build a parameter-to-performance function before choosing the optimization algorithm.

Check:

1. Whether every decision variable can be traced to a diagram, table, attachment, or explicit assumption.
2. Whether the objective is the true target or a proxy target.
3. Whether the proxy target is suitable for relative comparison only.
4. Whether continuous variables, binary variables, fixed parameters, and derived quantities are separated.
5. Whether final results can be recomputed in the original units.

### Mixed continuous-binary optimization

For small binary design choices, prefer enumeration or an exact baseline before using a heuristic algorithm. A heuristic is justified only when scale, nonlinearity, or black-box evaluation makes simpler methods inadequate.

Useful baseline logic:

```text
enumerate small binary choices
-> solve continuous subproblem under each binary choice
-> compare objective values and constraint checks
-> only add heuristic search if the baseline is insufficient
```

### QUBO and solver-driven optimization

When a problem explicitly requires QUBO, CIM, or another solver-specific framework, first express the original business optimization model in interpretable variables and constraints. Then encode it as binary variables and penalty terms.

QUBO should be considered when:

1. The core decisions are naturally binary or can be discretized without destroying the problem meaning.
2. Hard constraints can be represented by interpretable penalty terms.
3. The problem statement requires a QUBO/CIM framework, or the combinatorial structure justifies it.

Do not use QUBO only to make a solution look novel.

### QUBO tutorial and attachment-derived refinements

Source basis: APMCM 2024 Chinese track C official problem-package attachments. These are background/tutorial/reference materials, not official excellent papers.

Before accepting a QUBO route, require:

1. A constrained binary or discretized optimization model written before the Q matrix.
2. A clear mapping from original objective terms to QUBO objective coefficients.
3. A clear mapping from hard constraints to penalty terms that are zero for feasible assignments.
4. A bit-count estimate tied to problem parameters.
5. A scaling plan such as full solve, decomposition, or subQUBO only when the bit count exceeds solver capacity.

Cross-domain QUBO application claims should include a real binary assignment, selection, matching, partitioning, or discretized training structure. A domain label alone is not a model.
