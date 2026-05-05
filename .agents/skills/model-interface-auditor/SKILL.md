---
name: model-interface-auditor
description: Audit whether multiple models in a mathematical modeling solution are connected through valid data interfaces, result interfaces, and conclusion interfaces, preventing disconnected model stacking.
---

# Model Interface Auditor

Use this skill when a modeling route contains more than one model or stage.

## Goal

Check whether the model chain forms a coherent whole.

## Audit dimensions

### 1. Data interface

Check whether the next model truly uses the previous model's data or output.

### 2. Result interface

Check whether each model result has a role in the next stage.

### 3. Conclusion interface

Check whether subproblem conclusions jointly support the final answer.

### 4. Narrative interface

Check whether the paper can naturally explain why one model follows another.

## Required output

1. Overall interface judgment.
2. Interface table.

| Previous stage | Output | Next stage | Input | Interface quality | Problem | Revision |
|---|---|---|---|---|---|---|

3. Data interface issues.
4. Result interface issues.
5. Conclusion interface issues.
6. High-priority revisions.

## Rules

- If a model is decorative, say so.
- If a result is never used later, say so.
- If a conclusion jumps beyond the evidence, say so.
- Do not soften serious logical problems.
