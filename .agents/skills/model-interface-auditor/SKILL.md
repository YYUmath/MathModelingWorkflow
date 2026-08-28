---
name: model-interface-auditor
description: Audit whether multiple models in a mathematical modeling solution are connected through valid data interfaces, result interfaces, and conclusion interfaces, preventing disconnected model stacking.
---

# Model Interface Auditor

Use this skill when a modeling route contains more than one model or stage, after candidate modeling routes already exist.

## Goal

Check whether the model chain forms a coherent whole. This is an internal quality-control skill; it should not replace modeling-idea generation, route comparison, or paper-facing model-choice explanations.

## Audit dimensions

### 1. Data interface

Check whether the next model truly uses the previous model's data or output.

### 2. Result interface

Check whether each model result has a role in the next stage.

### 3. Conclusion interface

Check whether subproblem conclusions jointly support the final answer.

### 4. Narrative interface

Check whether the paper can naturally explain why one model follows another.

### 5. Baseline-version interface

Check whether a downstream question uses the exact accepted version of the
upstream question's output. If downstream evidence exposes a real upstream
defect, identify which baseline must be reopened, what new version is needed,
which artifacts become superseded, and which downstream results must be rerun.

## Required output

1. Overall interface judgment.
2. Internal handoff table.

| Previous stage | Output | Next stage | Input | Interface quality | Problem | Revision |
|---|---|---|---|---|---|---|

3. Data interface issues.
4. Result interface issues.
5. Conclusion interface issues.
6. High-priority revisions.
7. Baseline version and reopen impact assessment.

## Rules

- If a model is decorative, say so.
- If a result is never used later, say so.
- If a conclusion jumps beyond the evidence, say so.
- Translate audit failures into modeling language such as weak parameter transfer, unused result, unsupported conclusion, or poor question-chain fit.
- Do not soften serious logical problems.
- Do not permit silent changes to a frozen upstream baseline.
- Do not allow a downstream model to consume a provisional artifact when the workflow requires a human-accepted baseline.
