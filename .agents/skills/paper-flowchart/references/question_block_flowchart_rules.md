# Question-Block Flowchart Rules

Use question blocks only when the final paper is organized by problem number and the containers improve orientation.

## Boundary

Question blocks are optional outer containers, not a required dependency chain or fixed internal template.

- Preserve the paper's problem numbering.
- Build the cross-question logic graph before positioning blocks.
- Keep independent questions parallel.
- Show branch, merge, feedback, comparison, or reuse across blocks when present.
- Do not draw `问题一 -> 问题二` solely because of numbering.
- Do not duplicate the complete base model in every question block when later questions only add risk, constraints, parameters, or scenarios.

Prefer question blocks when each question forms a recognizable subsystem. Prefer `baseline-with-extensions` when the paper's main story is model reuse and progressive modification.

## Internal Structure

Choose internal nodes from the question's actual logic:

- multiple inputs or analyses may branch into one model;
- a baseline model and new constraint may merge;
- several candidate routes may be compared;
- a posterior or scenario may trigger recomputation;
- a state or algorithm may require a local loop diagram.

Avoid forcing every block to contain the same target/input/model/solver/output chain.

If a block has no independent visual center or mostly repeats another block, remove the block and show the extension relation directly.

## Draft And Audit Templates

- `question-block-total-flow.drawio` is only for quick route drafts.
- `question-block-panel-flow.drawio` is only for modeling-density audits.
- Neither is a default formal-paper layout.

## Labels

Prefer paper-specific labels:

- `16种检测拆解策略期望利润比较`
- `Beta共轭先验更新次品率分布`
- `问题二收益函数推广至多阶段状态决策`
- `Spearman相关关系转化为约束`
- `后验分布回代并重新求解`

Avoid:

- `本节任务`
- `建模论证`
- `结果证据`
- `本节结论`
- `建立模型`
- `分析结果`

## Local-Detail Triggers

Create a local diagram, or record a justified rejection, when geometry, formula derivation, model interface, algorithm iteration, state transition, uncertainty propagation, or spatial feasibility is central.
