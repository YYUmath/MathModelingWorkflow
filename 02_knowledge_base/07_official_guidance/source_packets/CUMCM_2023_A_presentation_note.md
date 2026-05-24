# CUMCM 2023 A Presentation And Writing Note

## 1. Reusable Presentation Pattern

For mechanism-driven design optimization papers, the strongest presentation logic is:

```text
physical mechanism
-> component-efficiency evaluator
-> evaluator validation
-> optimization variables and constraints
-> structured search route
-> feasibility and template audit
-> final design comparison
```

This is stronger than presenting an optimizer first.

## 2. Recommended Figures And Tables

| Artifact | Purpose | Supported conclusion | Risk |
|---|---|---|---|
| geometry schematic | explain field, tower, receiver, mirror, and coordinate systems | variables and coordinate transforms are grounded | can become decorative if not linked to formulas |
| efficiency-component table | separate cosine, shadow/blocking, truncation, atmospheric, and total efficiency | result is traceable by mechanism | aggregate-only tables hide failure sources |
| shadow/blocking toy validation figure | show ray/projection gate correctness | occlusion logic is credible | too much visual detail can crowd the paper |
| truncation convergence table | show approximation stability | ray/grid approximation is adequate | should not claim exactness |
| Q2/Q3 layout plot | show final mirror-field design | design respects geometry and exclusion zones | layout plot does not prove spacing constraints |
| rated-output and template audit table | prove hard acceptance conditions | final design answers the official requirement | must be included before strong claims |

## 3. Abstract-Writing Implication

The abstract should be written after the body is complete and should distill:

1. the heliostat-field evaluation and design essence,
2. the optical-efficiency component chain,
3. the structured layout-search method,
4. the reproduced rated-output and unit-area results,
5. the feasibility/template audit evidence,
6. limitations of approximation and search.

It should not overstate a "global optimum" unless the search proof and audit support it.

## 4. Do-Not-Generalize Notes

- High-dimensional optimization language should not replace mechanism explanation.
- A layout scatter plot must be paired with spacing/radius/exclusion checks.
- Good-looking optical diagrams do not verify truncation or shadow/blocking formulas.
- OCR-read excellent-paper numbers should not be reused as authoritative results.
