# Excellent-Paper Flowchart Adaptation Rules

Use this reference when creating, revising, or auditing a CUMCM-style whole-paper technical route flowchart with support from official excellent-paper patterns.

## Source Boundary

The current seed library comes from official-source case studies and pipeline patterns already stored in this repository. Use it to learn how excellent papers phrase question-level modeling routes, not as fixed model-type templates:

- CUMCM 2022 A: mechanism ODE solver -> average power objective -> parameter optimization.
- CUMCM 2022 B: bearing-only geometry -> localization ambiguity handling -> formation adjustment.
- CUMCM 2022 C: workbook audit -> compositional preprocessing -> classification/clustering -> unknown identification.
- CUMCM 2023 A: optical geometry -> ray-tracing efficiency components -> structured search -> result template audit.
- CUMCM 2023 B: bathymetry geometry -> swath-width formulas -> line generation -> overlap/leakage audit.
- CUMCM 2023 C: transaction data cleaning -> demand/price relation -> replenishment/pricing decision.
- CUMCM 2024 A: path/state iteration -> collision feasibility gate -> scalar search -> speed limit.
- CUMCM 2024 B: sampling confidence -> expected profit -> multi-stage state decision -> uncertainty propagation.
- CUMCM 2024 C: workbook parsing -> MILP variables/objective/constraints -> scenario/CVaR/correlation extension -> artifact audit.

Do not cite this as organizer intent. Treat it as reusable layout experience extracted from official-source training material.

Official post-contest guidance and official excellent-paper figures have different uses:

- use official guidance to check whether variables, constraints, model relations, and solution methods are expressed rigorously;
- use official excellent-paper figures to study accepted figure roles, topology, composition, compression, and paper-width presentation;
- do not claim that either source establishes one official flowchart template.

## Adaptation Order

1. Extract the final paper's body sequence, section hierarchy, terminology, result evidence, and conclusion chain first.
2. Build the paper's evidence-backed logic graph before choosing any layout.
3. Compare figures with the same role: whole-paper synopsis, question structure, model-interface system, algorithm loop, or geometry/formula figure.
4. Identify whether the excellent-paper figure uses linear progression, branch-and-merge, baseline extension, comparison, feedback/recomputation, hierarchy, algorithm loops, or mixed topology.
5. Compare the generated figure against excellent-paper flowcharts: topology fidelity, evidence visibility, first-glance path, visual hierarchy, scan speed, and validation placement.
6. Borrow only topology or expression ideas that match the current paper; never copy results, parameters, or wording.
7. Mark unsupported or weakly supported claims in the outline/report instead of drawing them as established links.

## What To Borrow

- Topology discipline: the graph structure reflects actual mathematical relations.
- Node density: enough to show the paper's distinctive model structure and decisive evidence without reproducing the body.
- Interface wording: use "基准模型复用", "参数扩展", "约束加入", "风险控制", "结果比较", and similar modeling relations.
- Validation placement: put robustness, sensitivity, feasibility, and result comparison after the question blocks they support.
- Local-detail split: move formula-heavy algorithms or repeated stage transitions into a separate local flowchart.

## What Not To Borrow

- Model names, indicators, parameters, or conclusions from the excellent paper.
- A validation relation that the current paper did not perform.
- A feedback loop that is only visually attractive but not used in the solution.
- Model-type skeletons that ignore the paper's problem numbering.
- A fixed question-block or narrative-role layout that hides the paper's actual topology.
- Internal audit wording in the final paper figure.

## Common Rewrites

| Weak label | Better label pattern |
|---|---|
| 建立模型 | 建立 `<model/formula>` for `<question/output>` |
| 求解模型 | 用 `<solver/algorithm>` 求解 `<objective/variable>` |
| 分析结果 | 输出 `<indicator/table/figure>` 并检验 `<criterion>` |
| 灵敏度分析 | 扰动 `<parameter>` 检查 `<result/decision>` 稳定性 |
| 得出结论 | 汇总 `<subproblem outputs>` 支撑 `<final recommendation>` |

## Excellent-Paper Fit Questions

Before drawing, answer:

1. Does each question block answer what the question asks?
2. Does each block include model language, not only data or result language?
3. Which output of one question is reused, extended, compared, or validated by the next question?
4. Which sections are actually parallel, and where do branches merge?
5. Which validation or sensitivity node supports a named result?
6. Which nodes need uncertainty marking in the outline because the paper text is incomplete?
7. Which attractive excellent-paper module should be rejected because the current paper does not contain it?
