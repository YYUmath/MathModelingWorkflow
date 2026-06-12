# Visual Hierarchy And Paper-Width Rules

Use this reference after selecting the figure role and layout prototype, before formal delivery.

## Principle

Visual hierarchy must match mathematical hierarchy. The reader should find the main model evolution, decisive comparison, or final conclusion before reading supporting details.

## Four Visual Levels

| Level | Mathematical role | Typical content | Visual treatment |
|---|---|---|---|
| L1 | dominant paper argument | base model, model extension, decisive comparison, final supported conclusion | strongest weight, largest usable box, highest contrast |
| L2 | relation that changes the model | objective, constraint group, risk relation, state transition, model interface | medium weight, grouped close to its L1 owner |
| L3 | implementation or support | preprocessing, estimation, solver, parameter setting, validation method | lighter weight and smaller footprint |
| L4 | annotation or evidence detail | edge label, figure/table reference, indicator, short note | smallest readable text, no competing box weight |

Do not assign L1 weight to every problem title, method, and output.

## First-Glance Path

Before drawing, write one sentence:

`The reader should first see: <core progression or comparison>.`

The layout passes only when that path is visible without reading every label.

## Composition Rules

- Use one dominant reading direction.
- Give each panel or subsystem one visual center.
- Keep supporting nodes near the L1/L2 node they modify.
- Reserve whitespace for separation and edge routing; do not fill every gap.
- Align comparable nodes and scenarios.
- Use containers only when they clarify ownership or comparison.
- Avoid large decorative arrows, background shapes, and colors without semantic meaning.

## Color And Shape Semantics

- Use a restrained palette with stable meanings.
- Prefer color by mathematical role, not by question number alone.
- Use stronger fill or border for L1; lighter treatments for L2/L3.
- Use decision diamonds only for actual decisions or loop conditions.
- Use dashed containers for grouping only when the boundary has a real subsystem meaning.
- Keep node shapes consistent within the same semantic role.

## Edge Semantics

Label an edge when it crosses questions, models, or subsystems. The label should state:

- transferred variable or artifact;
- model reuse;
- constraint or risk relation added;
- candidate-set transfer;
- recomputation trigger;
- comparison or validation relation.

Examples:

- `预测需求进入利润函数`
- `以前问最优方案为基准`
- `相关关系转化为约束`
- `后验参数回代并重新求解`
- `与确定性方案比较`

Do not use large unlabeled arrows as decoration.

## Paper-Width Gate

Review the figure at the width it will occupy in the paper.

- The first-glance path remains identifiable.
- L1 and L2 labels remain readable.
- Supporting details do not become a gray text mass.
- Edge labels remain associated with the correct edge.
- Parallel lanes and comparison groups remain distinguishable.
- If these fail, remove detail or create a local diagram; do not only enlarge the page.

## Visual Refinement Order

1. Confirm role and topology.
2. Confirm the first-glance path.
3. Assign L1-L4 levels.
4. Place the dominant spine and merge/comparison points.
5. Place supporting nodes.
6. Route and label edges.
7. Apply restrained visual styling.
8. Review at paper width.
9. Run mechanical layout audit.

## Rejection Gates

Reject formal delivery when:

- all nodes have nearly equal visual weight;
- the problem-number containers are more prominent than the mathematical argument;
- the dominant reading path cannot be identified in three seconds;
- colors decorate rather than encode meaning;
- long unlabeled edges cross modules;
- paper-width viewing makes L1/L2 labels unreadable;
- the layout is mechanically clean but visually flat or crowded.
