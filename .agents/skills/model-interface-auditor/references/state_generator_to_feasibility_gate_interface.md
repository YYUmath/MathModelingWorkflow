# State Generator To Feasibility Gate Interface

Use this reference when a multi-stage mathematical modeling paper first builds a reusable state generator and then answers later subproblems through feasibility checks, parameter searches, or boundary-event searches.

## Interface Pattern

```text
state generator
-> feasibility gate
-> outer search or decision rule
-> result template / paper conclusion
```

The later stage must call the earlier state generator through concrete variables or outputs. It is not enough to say that a later problem "uses the previous model" if no data, state, or feasibility status is passed forward.

## Required Interface Checks

| Check | Pass condition | Warning sign |
|---|---|---|
| State output exists | Previous stage produces reusable positions, speeds, states, scores, or constraints | Previous stage only produces a narrative conclusion |
| Feasibility gate is explicit | Collision, boundary, capacity, speed, or rule-compliance condition is computable | Feasibility is judged from a figure or vague description |
| Search calls the gate | Time, pitch, capacity, speed, or parameter search evaluates the gate repeatedly | The searched variable is optimized without checking feasibility |
| Boundary precision is justified | Bisection, root finding, grid refinement, or tolerance is stated | Only integer-step scanning is used for a continuous boundary |
| Result artifacts match interface | Required tables/files are generated from the same state variables | Paper tables are disconnected from code outputs or templates |

## Audit Questions

1. What exact state variables does the first model output?
2. Which later subproblem consumes those variables?
3. Is there a function-like feasibility condition that can be tested?
4. Does the outer search change a parameter and rerun the feasibility gate?
5. Are the paper's reported tables and conclusions produced from the same interface?

## Common Failure Modes

- A base model is described but later subproblems recompute incompatible variables.
- A collision, speed, capacity, or compliance constraint appears only after the search result is chosen.
- A figure is used as proof of feasibility without a numerical gate.
- The paper reports selected values but cannot generate the required full result artifact.
- A case-specific simplification is reused without proof that it preserves the feasibility boundary.

## Source Evidence

- `02_knowledge_base/01_case_studies/CUMCM_2024_A_case_study.md`
- `02_knowledge_base/02_knowledge_cards/problem_decomposition/CUMCM_2024_A_sequential_path_constraint_chain.md`
- `02_knowledge_base/02_knowledge_cards/validation/CUMCM_2024_A_collision_detection_as_feasibility_gate.md`
- `02_knowledge_base/03_pipeline_patterns/linked_rigid_body_path_iteration_pipeline.md`
