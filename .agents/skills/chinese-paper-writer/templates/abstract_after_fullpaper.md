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

Before drafting, complete one row for each top-level question:

| Top-level question | Concrete target | Modeling basis / previous output | Constructed mathematical object | Solving action | Principal result | Interpretation / condition | Downstream use |
|---|---|---|---|---|---|---|---|
| Problem 1 |  |  |  |  |  |  |  |
| Problem 2 |  |  |  |  |  |  |  |
| Problem N |  |  |  |  |  |  |  |

Do not start drafting when a substantive question has only a model name and result. Return to the main body and evidence package to recover the missing reasoning.

## Draft Structure

### Paragraph 1: Problem And Overall Objective

本文面向【研究对象/实际问题】，围绕【核心矛盾】和【主要约束】，研究【总体目标】。基于【主要数据或条件】，本文依次完成【问题范围概述】，为【最终决策或结论】提供依据。

### Paragraph 2: Question One

针对问题一，为解决【本问目标】，本文首先基于【输入数据、机理关系或推导依据】进行【分析/分解/预处理】；随后以【关键变量/状态/指标】为对象，构造【目标函数、约束、方程、评价体系或关系模型】；接着采用【算法/计算/仿真/检验方法】完成【搜索、估计、迭代、比较或验证动作】，得到【核心数值/规律/方案】；最后通过【比较对象、图表或验证证据】说明【结果含义与适用条件】，并为问题二的【参数/约束/数据/评价指标】提供依据。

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
- Each substantive question was first converted into a complete question-level content packet.
- Algorithm names are followed by concrete solving actions.
- Numerical results are followed by interpretation, comparison, condition, or decision meaning.
- Cross-question links are stated inside the relevant question paragraphs.
- The main numerical results are traceable to tables, figures, or code outputs.
- Every robustness or policy claim has evidence.
- External writing references have been adapted to competition style.
- Audit language such as `待核验`, `未复现`, or `claim-evidence map` is kept outside the formal abstract.
- The mechanical abstract audit has been run, and all structural findings have been resolved.
