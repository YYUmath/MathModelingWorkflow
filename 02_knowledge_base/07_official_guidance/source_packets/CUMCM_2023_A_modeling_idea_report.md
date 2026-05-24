# CUMCM 2023 A Modeling Idea Report

## 1. Modeling Essence

The whole problem is a physics-evaluator-driven layout optimization:

```text
solar and field geometry
-> mirror orientation and local coordinates
-> optical-loss components
-> field output and unit-area output
-> rated-power-constrained structured search
-> result-template audit
```

The solver should be chosen only after the optical evaluator and feasibility checks are explicit.

## 2. Candidate Route Comparison

| Route | Core idea | Data demand | Difficulty | Interpretability | Paper value | Main risk |
|---|---|---|---|---|---|---|
| conservative route | official-guidance style geometric evaluator plus coarse-to-fine structured search | medium | medium-high | high | high | implementation is long and needs careful validation |
| moderate innovation route | validated ray-tracing evaluator plus orthogonal-design or parameter-reduced search | medium-high | high | medium-high | high | parameter reduction must be justified |
| high-risk route | PSO/GA/SA/GWO over all mirror positions and dimensions | high | high | medium-low | medium | official guidance warns against blind use and feasibility is fragile |

## 3. Recommended Main Route

Use the conservative-to-moderate route:

1. Build a one-mirror one-time optical evaluator.
2. Expand to all official time samples and Problem 1 attachment positions.
3. Validate component efficiencies separately.
4. Define Q2/Q3 decision variables and hard constraints.
5. Estimate required mirror area under the 60 MW rated-output threshold.
6. Use coarse-to-fine or orthogonal-design search over tower position, mirror dimensions, spacing, and layout parameters.
7. Fill and audit `result2.xlsx` and `result3.xlsx`.

## 4. Backup Route

If full geometric optimization is too slow, use a parameterized ring or radial layout:

- keep mirror coordinates generated from a small set of interpretable spacing/ring parameters,
- test several mirror sizes and tower offsets,
- enforce spacing and exclusion constraints by construction,
- report it as a feasible structured search, not as a global optimum.

## 5. Models Or Routes To Avoid

- Any intelligent algorithm whose variable encoding, fitness, repair logic, and feasibility audit are unclear.
- Optimizing unit mirror-area power without checking the 60 MW rated-output constraint.
- Treating parallel-light assumptions as valid for truncation efficiency without justification.
- Reporting only total power without cosine, shadow/blocking, truncation, and atmospheric components.
- Copying A0165's ternary search unless the selected variable relation is shown to be unimodal.

## 6. Minimum Feasibility Tests

| Test | Purpose | Expected evidence |
|---|---|---|
| one-mirror reflection test | verify mirror normal and reflected center ray | reflected ray hits receiver center |
| shadow/blocking toy test | verify occlusion gate | two-mirror visual or numeric example |
| truncation sampling test | verify receiver hit logic | convergence table under increasing rays/grid points |
| Problem 1 reproduction test | verify official attachment parsing | monthly and yearly efficiency table |
| Q2/Q3 constraint audit | verify design feasibility | zero violations for radius, exclusion zone, spacing, size, height |
| rated-output audit | verify hard threshold | reproduced yearly average output is at least 60 MW |
| template audit | verify formal artifacts | filled `result2.xlsx` and `result3.xlsx` coverage report |

## 7. Training Takeaway

For future mechanism-plus-optimization problems, this case should teach `modeling-idea-analyzer` to ask:

1. What physical evaluator must be built before optimization?
2. Which efficiency or loss components are individually auditable?
3. How does the optimizer consume the evaluator?
4. Which constraints are hard acceptance gates?
5. Does the algorithm use structure or hide it?
