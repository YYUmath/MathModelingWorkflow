# Training-Informed Competition Use

## Purpose

Use this reference when graph, network, routing, path, coverage, flow, connectivity, or spatial-relation models may represent the problem better than direct tabular modeling.

## Competition Checkpoints

| Checkpoint | Required Question |
|---|---|
| Graph abstraction | What are nodes, edges, weights, directions, capacities, or distances in the real problem? |
| Alternative | Would direct geometry, optimization, regression, or simulation be clearer? |
| Algorithm role | Does the algorithm find routes, coverage, connectivity, importance, flow, or propagation? |
| Feasibility audit | Are constraints, coordinates, overlap/gaps, capacity, or path feasibility checked? |
| Downstream use | Will graph outputs define decisions, scenarios, constraints, or figures? |
| Visualization | Can the network or route be visualized without misleading geometry or scale? |

## Training Lessons

- CUMCM 2023 B bathymetry/coverage training shows that route outputs need overlap, gap, coordinate, terrain, and template audits; algorithm output alone is not enough.
- Graph/network thinking can support routing and coverage, but it must preserve geometric and domain constraints.
- A moderate innovation can be route partitioning, coverage audit, uncertainty-aware path adjustment, or a better visualization of coverage quality.

## Do Not Generalize

- Do not use centrality, shortest path, or community detection unless the real-world meaning is clear.
- Do not hide spatial infeasibility behind graph abstraction.
- Do not use a graph model when a direct geometric model is simpler and more faithful.
