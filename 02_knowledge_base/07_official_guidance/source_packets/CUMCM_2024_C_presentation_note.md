# CUMCM 2024 C Presentation And Writing Note

## 1. Reusable Presentation Pattern

For crop-planning optimization papers, the strongest presentation logic is:

```text
problem constraints
-> decision-variable contract
-> deterministic model
-> uncertainty extension
-> correlation extension
-> feasibility and template audit
-> plan comparison
```

This prevents the paper from becoming a list of attractive plots without proving that the plan is valid.

## 2. Recommended Figures And Tables

| Artifact | Purpose | Supported conclusion | Risk |
|---|---|---|---|
| land-type and crop-type summary table | show decision space and constraint source | model variables are grounded in official data | may become redundant if not linked to constraints |
| Q1 surplus-treatment comparison table | compare waste and discount cases | surplus-sales treatment changes optimal profit and allocation | must define profit consistently |
| land-crop-year strategy heatmap | display planting allocation compactly | solution respects time and land structure | heatmap cannot replace feasibility audit |
| uncertainty scenario summary | show Q2 parameter ranges and sampled values | uncertainty assumptions follow official ranges | random scenarios need seed and summary |
| Q2/Q3 comparison table | show effect of risk and correlation | model extension changes or preserves plan features | avoid overstating correlation effects |
| feasibility audit table | prove result validity | final plan satisfies hard rules and templates | should not be omitted even when profit is high |

## 3. Abstract-Writing Implication

The abstract should be written after the full body is complete. It should summarize:

1. the crop-planning essence and official artifact requirements,
2. the deterministic optimization core,
3. how uncertainty and correlation extend the base model,
4. the core plan comparison or profit findings that are reproducible,
5. the feasibility and template-audit evidence,
6. the final recommended planting strategy.

It should not mechanically list "for Problem 1, for Problem 2, for Problem 3" without explaining how the model chain evolves.

## 4. Do-Not-Generalize Notes

- C038's heatmaps are useful as a display idea, but exact colors, layouts, and profit values should not be copied.
- Correlation figures are only useful when the correlation logic affects the model.
- A high total-profit number is not a complete conclusion without feasibility, constraint, and template evidence.
- For Chinese competition papers, concise traceability matters more than journal-style novelty language.
