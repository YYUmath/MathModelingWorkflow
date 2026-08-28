# Excellent Abstract Style Patterns

Use this reference when drafting or revising CUMCM-style abstracts with official excellent papers as style references.

## Source Basis

Observed from local official excellent-paper OCR samples including CUMCM 2022 A/B/C, 2023 A/B/C, and 2024 A/B/C. This file stores structure and rhythm only. Do not copy wording, numerical values, model choices, or conclusions.

## Dominant Paragraph Pattern

For this workflow, use the following default reading surface when the contest is question-based:

```text
short overall opening
-> one paragraph for each question
-> optional final validation/evaluation paragraph
-> keywords
```

The top-level question paragraphs are the main body of the abstract. The opening should not become a long route diagram. Do not infer that official excellent-paper status makes every sentence or every paragraph length a positive template.

## Excellent-Paper Sentence Rhythm

Each question paragraph usually covers this progression, but the order and sentence count should follow the question's evidence:

```text
针对/对于问题 i，[本问目标或场景]。
首先，[建模依据、公式推导、数据处理或分解对象]；
其次/随后，[建立模型、引入指标、构造约束或扩展上一问模型]；
接着/然后，[求解算法、计算流程、仿真或检验]；
最后/结果表明，[核心数值、方案、表格去向或结论]。
```

Not every connector must appear. Connector count is not evidence of quality; the paragraph should instead have visible task-to-result progression and avoid a flat list of methods.

For a substantial modeling question, do not compress the paragraph to only `model name + result`. Preserve enough of the reasoning route to answer four questions:

1. What data, mechanism, or previous-question output is used?
2. What variables, objective, constraints, indicators, or model extensions are constructed?
3. How is the model solved, simulated, searched, or verified?
4. What result is obtained and what does it mean?

Use necessary connectors such as `首先`, `其次`, `随后`, `接着`, `在此基础上`, `最后`, and `结果表明` to expose this sequence. Connectors must carry real logical progression rather than decorate a method list.

The strongest question paragraphs usually contain two linked chains:

```text
modeling chain: basis -> mathematical construction -> solving action
conclusion chain: traceable result -> comparison/meaning -> downstream use or boundary
```

Length alone does not create clarity. Prefer concrete mathematical nouns and actions over a long inventory of method names. For example, state what is optimized, constrained, simulated, estimated, compared, or tested.

## Small-Question Handling

When a top-level problem contains subquestions, keep them in the same top-level question paragraph and follow the subquestion order:

```text
针对问题一（1），...；针对问题一（2），...；针对问题一（3），...
```

If the subquestions share one model, state the shared model first, then describe how it is reused or modified for each subquestion.

If a top-level question contains parallel branches, shared preprocessing, or multiple scenarios, keep them inside that question paragraph. State the common basis first, then distinguish each branch, scenario, or subquestion without creating additional abstract paragraphs.

## Result Placement

Excellent abstracts usually report one or more of:

- a concrete decision scheme or table/appendix destination
- a key numerical value or ranking
- a detected relationship or law
- a feasibility, collision, coverage, profit, error, or robustness conclusion

If a result is unavailable or not reproducible, write the strongest traceable result and leave audit caveats outside the formal abstract.

## Cross-Question Links

Make links short and natural:

- `在问题一模型基础上`
- `结合上一问得到的参数`
- `进一步将模型扩展至`
- `以问题二的预测结果为输入`
- `为后续决策提供依据`

Do not use internal workflow terms such as `接口审计`, `claim-evidence map`, `待核验`, or `未复现` in the formal abstract.

## Common Failures

- Opening paragraph too long and consumes the question-level result space.
- One integrated model-chain paragraph replaces per-question paragraphs.
- The paragraph only says what model was used, not what was obtained.
- Strong claims such as `最优`, `鲁棒`, `显著提升`, or `效果良好` lack direct table, figure, formula, or code evidence.
- Abstract includes audit language that belongs in review notes, not the paper.
- Keywords are missing the problem object, main model, algorithm, and decision target.
- Algorithm names are listed without the action they perform.
- Numerical results are listed without interpretation, comparison, condition, or decision meaning.
