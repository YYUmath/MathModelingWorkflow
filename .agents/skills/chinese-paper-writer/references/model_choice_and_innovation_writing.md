# Model Choice and Innovation Writing

## Purpose

Use this reference when writing or revising Chinese mathematical modeling papers so the paper explains why each model is used, what it improves, and how it supports the whole route. Avoid exposing backend audit vocabulary unless it is needed for technical clarity.

## Model Choice Paragraph Logic

A good model-choice paragraph should answer four questions:

1. What is the mathematical essence of this question?
2. Why does the chosen model match that essence?
3. What common alternative was considered, and what weakness does it have here?
4. How does this model's result support the next question or final conclusion?

## Innovation Claim Levels

| Level | How to Write | What Evidence Is Needed |
|---|---|---|
| Method adaptation | "在传统...基础上，结合本题...约束进行修正" | Formula, constraint, or variable mapping |
| Data-feature innovation | "构造...指标以刻画..." | Data source, definition, and sensitivity check |
| Scenario or uncertainty expansion | "进一步考虑...情形，分析结果稳定性" | Scenario table, perturbation, or comparison |
| Decision-chain innovation | "将...结果作为...模型的约束/参数/分组依据" | Cross-question result use and final effect |
| Presentation innovation | "通过...图表展示...关系" | Figure/table claim-evidence map |

Do not claim "创新性强" without showing what changed and why it improves problem fit or decision quality.

## Recommended Sentence Patterns

- "本问的核心在于...，因此选用...模型，将...转化为..."
- "与直接采用...相比，该方法能够保留/刻画/约束..."
- "上一问得到的...为本问提供了...，从而避免..."
- "为检验该改进是否必要，本文设置...作为对照/敏感性分析。"
- "该创新点主要体现在...，其作用不是提高模型复杂度，而是提升...的解释力/稳健性/决策价值。"

## Misuse Warnings

- Do not write a route as a list of algorithms.
- Do not use "接口" as the main paper expression unless discussing code or data formats.
- Do not overstate novelty when the work is only a standard method applied to new data.
- Do not hide an arbitrary parameter choice behind complex terminology.

## APMCM 2024 Chinese Optimization Writing Candidates

Source basis: APMCM 2024 Chinese track official problem statements A and C. Evidence level is official problem statements only; no official excellent-paper full text was available during extraction.

### Proxy objective writing

Use when the real objective is not fully computable from the problem statement.

```text
题目要求最小化[真实目标]，但题面未提供完整的[物理/业务]参数。为保证模型可计算，
本文构造[代理指标]刻画[目标变化趋势]，并在同一评价口径下比较不同方案。
该代理指标适用于[相对比较/结构筛选]，但不能替代[高精度实验/仿真/真实业务数据]。
```

### Small binary baseline writing

```text
由于[二元变量]规模较小，本文采用完全枚举获得离散结构的全局候选集合，
再对每个候选结构下的连续参数进行约束优化。该方法避免了启发式算法随机性，
并便于对最终方案进行复算和解释。
```

### Solver-driven framework writing

Use when a problem explicitly asks for QUBO, CIM, or another solver-specific framework.

```text
本文没有直接将业务问题写成黑箱 QUBO，而是先建立[物流/调度/分配]优化模型，
明确供需平衡、容量、时间和互斥约束；随后通过二元变量编码和惩罚项构造，
将其转化为 QUBO 形式，以适配[指定求解器]。
```

### Innovation positioning

Good innovation claims should be attached to a visible modeling need:

- "创新点体现在统一参数化，使四类方案在同一目标和约束口径下可比。"
- "创新点体现在将合作运营约束局部化，从而可直接比较独立与合作场景的成本差。"
- "创新点体现在对求解器输出进行原业务约束复算，避免仅凭 QUBO 目标值判断方案优劣。"

Avoid:

- "本文模型创新性强。"
- "采用先进算法，结果更优。"
- "量子计算方法具有广泛前景。"

### Cross-domain QUBO scenario writing

Source basis: APMCM 2024 Chinese track C official problem-package attachments. These are background/tutorial/reference materials, not official excellent papers.

Use this pattern when a problem asks for a self-proposed QUBO application scenario:

```text
本文选择[领域场景]，其核心困难在于[组合爆炸/二元选择/资源分配]。
令[二元变量]表示[选择/分配/匹配/分组]，以[成本/收益/误差/负载]为目标项，
并通过[约束惩罚]保证[容量/唯一性/覆盖/平衡]。若[规模参数]分别为...，
则模型所需比特数量级为...。该场景适合 QUBO 的原因在于...
```

Do not write only "AI, finance, biomedicine, logistics can use QUBO." The scenario must include variables, objective, constraints, and bit-scale estimate.
