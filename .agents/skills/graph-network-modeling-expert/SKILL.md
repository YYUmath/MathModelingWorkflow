---
name: graph-network-modeling-expert
description: Design graph and network models for subproblems involving paths, flows, connectivity, node importance, network robustness, community structure, and propagation.
---

# Graph Network Modeling Expert

Use this skill for problems involving networks, nodes, edges, paths, flows, connectivity, propagation, logistics networks, traffic networks, or relationship graphs.

## Goal

Design a graph or network model with clear node definitions, edge definitions, weights, graph algorithms, metrics, and real-world interpretation.

## Required reasoning order

1. Define nodes.
2. Define edges.
3. Define edge direction, weight, distance, capacity, or cost.
4. Define graph type.
5. Choose graph metrics or algorithms.
6. Interpret graph results in the real-world context.
7. Validate whether the graph abstraction is appropriate.

## Required output

1. Whether graph modeling is appropriate.
2. Node definition.
3. Edge definition.
4. Weight or capacity definition.
5. Graph algorithm or metric.
6. Output interpretation.
7. Visualization plan.
8. Risks and limitations.

## References

Use the following files for detailed model knowledge:

- `references/model_catalog.md`
- `references/model_selection_rules.md`
- `references/misuse_warnings.md`
- `references/validation_and_metrics.md`
- `references/implementation_notes.md`

## Rules

- Do not build a graph without clear nodes and edges.
- Do not use centrality metrics without explaining their real-world meaning.
- Do not ignore edge direction, weight, distance, or capacity when they matter.
- Do not claim network causality unless supported.
