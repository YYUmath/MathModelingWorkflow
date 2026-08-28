# Abstract After Full Paper Template

Use this template after the main body, results, figures, tables, and audit notes are available.

## Inputs

- Final problem understanding:
- Final model chain:
- Question-by-question task, model, solution, and result:
- Key assumptions and scenario parameters:
- Main quantitative results:
- Sensitivity/robustness/validation evidence:
- Practical or policy implications:
- Unsupported claims to avoid:
- Active style profile: general / team-progressive / project-specific
- Paragraph-opening rule: task/basis/object first; no bare conclusion-first opening when `team-progressive` is active
- Preferred connector progression and the actual reasoning job of each connector:

Before drafting, complete one row for each top-level question:

| Top-level question | Concrete target | Data/condition that changes the route | Modeling basis / previous output | Constructed mathematical object | Validation/comparison contract | Principal result and uncertainty | Interpretation / condition | Downstream use |
|---|---|---|---|---|---|---|---|---|
| Problem 1 |  |  |  |  |  |  |  |  |
| Problem 2 |  |  |  |  |  |  |  |  |
| Problem N |  |  |  |  |  |  |  |  |

Do not start drafting when a substantive question has only a model name and result. Return to the main body and evidence package to recover the missing reasoning.

## Draft Structure

### Paragraph 1: Problem And Overall Objective

本文面向【研究对象/实际问题】，围绕【核心矛盾】和【主要约束】，研究【总体目标】。基于【主要数据或条件】，本文依次完成【问题范围概述】，为【最终决策或结论】提供依据。

### Paragraph 2: Question One

针对问题一，为解决【本问目标】，基于【输入数据、机理关系或推导依据】构造【关键数学对象】；考虑【真正影响有效性的分组/时序/缺失/样本/约束条件】，采用【求解或验证动作】得到【核心数值/规律/方案及不确定性】。【比较或验证证据】表明【结果含义与适用条件】，并为问题二的【参数/约束/数据/评价指标】提供依据。

The sentence above is a field guide, not mandatory wording. Reorder or combine
its roles to fit the active question; do not mechanically reproduce every
connector.

### Paragraph 3: Question Two

针对问题二，在问题一所得【可复用结果】基础上，本文首先【补充建模依据或变量关系】；其次建立【目标函数/约束/评价模型】，明确【关键数学对象】；然后采用【求解算法】完成【具体求解动作】，得到【核心结果或方案】；结果表明，【与基准或情景比较后的含义及适用条件】，并进一步支持问题三的【后续用途】。

### Paragraph 4-N: Remaining Questions

针对问题三/四/五，分别按“目标 -> 模型 -> 求解 -> 结果 -> 与后续问题关系”组织独立段落。不得将多个问题合并成一个总模型链段落。

If a top-level question contains several subquestions, parallel branches, or scenarios, keep them in this question's single paragraph:

```text
针对问题 i，先交代共享目标或基础模型；
对于子问/分支/情景（1），写方法与输出；
对于子问/分支/情景（2），写方法与输出；
最后概括本顶层问题的结论及其后续作用。
```

When `team-progressive` is active, a question paragraph may use:

```text
针对问题 i，先交代本问目标及建模依据；
首先，说明改变模型选择的数据结构或继承关系；
其次，建立核心数学对象并说明估计或求解方法；
再次/在此基础上，给出比较、验证或误差分析；
最后，报告主要结果及其含义、边界或后续用途。
```

This is a team-style option, not a mandatory official sentence template. Omit
any stage that does not exist and never use the connectors to decorate a model
list.

### Final Paragraph: Validation And Conclusion

为检验结论的稳定性，本文进一步开展【敏感性/鲁棒性/误差/对比】分析。结果显示，【验证结果】，说明【可支持的稳定性结论】。结合上述结果，本文认为【最终结论或建议】，但该结论适用于【条件或边界】，不应外推为【不支持的过强结论】。

关键词：【关键词 1】；【关键词 2】；【关键词 3】；【关键词 4】；【关键词 5】

## Revision Checklist

- The abstract is written after the paper body, not before the model is fixed.
- The paragraph rhythm resembles excellent papers: question target, modeling basis, model construction, solution, result.
- The first paragraph states the problem and overall objective without replacing question paragraphs.
- Each competition question has its own paragraph.
- Paragraph count follows top-level questions; subquestions do not create additional paragraphs.
- Each question paragraph contains target, model, solution, and principal result.
- Under the team-progressive profile, each question paragraph starts from the task, basis, inherited result, or mathematical object rather than a bare conclusion or headline number.
- Under the team-progressive profile, preferred connectors appear in logical order only when their corresponding reasoning jobs exist.
- Each substantive question was first converted into a complete question-level content packet.
- Paragraph length and sentence order follow evidence importance; questions are not forced into equal-length or connector-count symmetry.
- For data-type questions, the data condition, validation unit/split, metric or uncertainty, and decision use are visible whenever applicable.
- Algorithm names are followed by concrete solving actions.
- Numerical results are followed by interpretation, comparison, condition, or decision meaning.
- Cross-question links are stated inside the relevant question paragraphs.
- The main numerical results are traceable to tables, figures, or code outputs.
- Every robustness or policy claim has evidence.
- External writing references have been adapted to competition style.
- Audit language such as `待核验`, `未复现`, or `claim-evidence map` is kept outside the formal abstract.
- The mechanical abstract audit has been run, and all structural findings have been resolved.
