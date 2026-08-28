# Competition Abstract Writing

Use this reference when drafting or revising the abstract of a Chinese mathematical modeling paper.

## Core Principle

The abstract is a whole-paper distillation written after the main body is complete. For CUMCM-style multi-question papers, use this default surface structure:

```text
short overall opening
-> one paragraph for each top-level question
-> optional final validation/evaluation paragraph
-> keywords
```

The paragraph count normally follows the number of top-level questions. Subquestions, parallel branches, shared models, and scenario variants remain inside the corresponding top-level question paragraph. This is a competition-reading aid, not a demand for equal paragraph lengths or identical connector sequences.

The abstract should compress:

1. The real problem and modeling contradiction.
2. The overall model chain.
3. The key results and their conditions.
4. The validation or robustness evidence.
5. The final decision, interpretation, or policy implication.

## Build Question-Level Content Packets Before Drafting

Do not draft the abstract directly from paper headings, a model list, or an early route plan. First extract one content packet for every top-level question:

| Field | Required content |
|---|---|
| Question target | The concrete quantity, scheme, relationship, prediction, or decision required |
| Modeling basis | Data, mechanism, formula derivation, previous-question output, or scenario condition used |
| Constructed object | Variables, objective, constraints, indicators, state equations, feature system, or model extension |
| Solving action | What the algorithm, simulation, calculation, search, estimation, or test actually does |
| Principal result | Traceable number, scheme, ranking, relationship, prediction, or supported conclusion |
| Result interpretation | What the result means, what it changes, or under what condition it holds |
| Downstream use | How the result supports a later question or the final recommendation, when applicable |

The content packet is a compression gate. If one field is unavailable in the paper body, do not invent it in the abstract. If the question genuinely does not require an algorithm or downstream transfer, state the relevant analysis or decision process instead. For data-type questions, extend the packet with the material data condition, validation unit/split, primary metric or uncertainty evidence, and decision use described in `data_problem_abstract_scoring_alignment.md`.

## Recommended Logic

When matching official excellent-paper style, also read `references/excellent_abstract_style_patterns.md`.

### Paragraph 1: Problem and Overall Objective

Briefly state the practical problem, the main modeling contradiction, and the overall objective. Do not expand the complete model chain here.

Good abstract logic:

- problem object
- hard constraints or key trade-offs
- overall decision target
- data or hard constraints shared by all questions

Avoid:

- background-only openings
- empty phrases such as "具有重要意义"
- explaining every model before entering the question paragraphs

### Paragraphs 2-N: One Paragraph Per Question

For each top-level question, use one independent paragraph beginning with a clear question-facing phrase such as `针对问题一` or an equivalent expression. Each paragraph should normally cover the following roles, with space and order determined by the active question:

1. What the question asks or what decision it must produce.
2. What model, formula, indicator system, or algorithm is established.
3. How the model is solved or verified.
4. The principal quantitative result, decision result, or supported conclusion.
5. When relevant, how this result supports the next question.

Model specificity depends on the question type:

- Optimization: identify the main decision variables, objective, important constraint groups, solver action, and resulting scheme or objective value.
- Prediction: identify the predictors or time structure, forecast model, fitting or validation action, error evidence, and forecast result.
- Evaluation: identify the indicator construction, weighting or scoring logic, ranking procedure, and decision conclusion.
- Mechanism or simulation: identify the state relationship or mechanism, parameter/calculation process, scenario or sensitivity comparison, and resulting law.
- Classification or recognition: identify the feature basis, classifier or clustering logic, training/selection action, evaluation evidence, and category result.

Do not force optimization vocabulary onto other question types. The common requirement is to expose the mathematical object and the action that produces the result.

Do not treat `首先/其次/随后/最后` as a scoring checklist. Use only the transitions needed to make the evidence chain readable. A concise paragraph with a clear task, construction, validation, result, and boundary is stronger than a long paragraph padded with connectors.

```text
针对/对于问题 i，[本问目标]。
首先，[建模依据、推导对象、数据处理或分解方式]；
其次/随后，[建立模型、引入指标、构造约束或扩展上一问模型]；
然后，[求解算法、计算流程、仿真或检验]；
结果表明，[核心数值、方案、表格去向或结论]。
```

Question paragraphs must remain separate even when the questions form a strong chain. Show the chain through phrases such as “在问题一所得参数基础上”“将上一问预测结果作为约束” or “进一步扩展至”, rather than merging several questions into one integrated paragraph.

When one top-level question contains subquestions, keep all subquestions in that question paragraph and follow their order. When a top-level question contains parallel branches or multiple scenarios, state the shared model once, then report branch-specific or scenario-specific methods and outputs inside the same paragraph.

Avoid:

- combining all questions into one model-chain paragraph
- writing only model names without results
- giving one sentence per question when the paper contains substantial modeling work
- putting data cleaning details before the question results unless preprocessing is itself a major contribution
- inserting audit language such as `待核验`, `未复现`, or `claim-evidence map` into the formal abstract
- naming an algorithm without explaining what it searches, estimates, iterates, compares, or verifies
- reporting a number without explaining its comparison, decision meaning, condition, or downstream use

### Final Paragraph: Validation, Evaluation, And Overall Conclusion

After all question paragraphs, summarize sensitivity, robustness, error analysis, comparison, or model evaluation when the paper contains such evidence. End with the conclusion that the whole paper can support.

Good conclusion logic:

- evidence type
- stability or limitation
- practical implication
- non-overstated final claim

Avoid:

- claiming universal validity from one scenario
- repeating the problem statement
- broad policy claims without model or source support

## Use of External Writing References

`research-paper-writing` can help with paragraph message, reverse outlining, and claim-evidence mapping.

`nature-polishing` can help improve academic expression, but the final style must remain direct, concise, and suitable for Chinese mathematical modeling competitions.

`nature-figure` can inspire figure polish, but the abstract should discuss figures only when the figures support conclusions.

## Official Source Training

When extracting abstract-writing patterns from official materials:

1. Record whether the source is an official excellent paper, official post-contest guidance, official solution note, or judging commentary.
2. Do not copy wording from excellent papers.
3. Extract structure and evidence habits, not phrases.
4. If official guidance emphasizes a writing or modeling mistake, store it as a checklist item or warning before changing `SKILL.md`.

## Claim-Evidence Gate

Before finalizing, map each major abstract claim:

| Claim | Evidence in paper | Status |
|---|---|---|
| Model claim | Formula, model section, algorithm, or route table | supported / weaken |
| Result claim | Table, figure, code output, or computed value | supported / weaken |
| Robustness claim | Sensitivity, robustness, residual, or comparison analysis | supported / weaken |
| Practical claim | Model result plus official source or domain evidence | supported / weaken |

## Question-Paragraph Abstract Pattern

```text
针对问题一，为解决[本问目标]，本文基于[数据或上一问结果]，采用[模型或方法]建立[模型对象]，并通过[求解或检验方法]得到[核心结果]。结果表明，[本问结论及条件]，并为问题二的[参数、约束、评价指标或数据输入]提供依据。
```

Each question paragraph should include:

1. Question target.
2. Model or mathematical method.
3. Solution method or algorithm.
4. Principal result.
5. Cross-question use when applicable.

Before human review, run:

```powershell
python .agents/skills/chinese-paper-writer/scripts/audit_competition_abstract.py <abstract-file> --questions <top-level-question-count>
```

For data-type papers, add `--profile data`.

When the file contains several test abstracts or other sections, use `--start-heading` and `--end-heading` to select the intended section. The mechanical audit checks structure and writing signals only; traceability and correctness still require the claim-evidence gate and human review.

## Formal Abstract vs. Audit Notes

Formal abstracts should use paper-facing language. Evidence limits, missing reproduction files, and source-confidence warnings belong in the evidence map or audit report. If a claim is not safe enough for the formal abstract, weaken the claim or omit it; do not leave internal audit wording in the abstract.
