# CUMCM 2024 B Presentation And Writing Note

## 1. Reusable Presentation Pattern

This problem rewards a paper that makes decisions auditable. The best presentation unit is not a long formula block; it is a decision table with a clearly defined indicator.

## 2. Recommended Paper Flow

```text
problem mechanism
-> decision variables
-> indicator definition
-> strategy enumeration or state model
-> result table
-> uncertainty or sensitivity check
```

## 3. Abstract Pattern

A strong abstract for this style should distill the chain:

1. The problem is a production quality-control decision task.
2. Sampling determines whether defect-rate assumptions are accepted.
3. Expected-profit decision models choose inspection and disassembly strategies.
4. Multi-stage production requires state handoff across parts, semi-products, and final products.
5. Sampling uncertainty changes the downstream decision boundary.

Avoid mechanically writing "For Problem 1..., For Problem 2..." unless each sentence also shows how the model output feeds the next decision.

## 4. Figure And Table Pattern

| Artifact | Use | Risk |
|---|---|---|
| sampling boundary / OC curve | show accept-reject risk behavior | decorative if not linked to `(n,L)` rule |
| strategy enumeration table | compare all Q2 decision candidates | meaningless if indicator definition is mixed |
| production graph | show Q3 part -> semi-product -> final-product structure | too simple if it omits quality-state flow |
| uncertainty decision-change table | show Q4 effect | weak if it only repeats Q2/Q3 with no uncertainty explanation |

## 5. Competition Style Notes

- Put "decision basis" before "decision result".
- State whether profit is per batch average or per qualified product.
- Use strategy codes only after defining each code.
- When official guidance and excellent-paper author choices differ, paper writing should defend the chosen route rather than imply there is one official formula.

## 6. What Not To Generalize

- Do not generalize B159's exact Bayesian presentation to every production decision problem.
- Do not generalize the exact Q2 strategy codes unless the same inspection/disassembly structure exists.
- Do not use profit plots without preserving exact action rows and indicator values.
