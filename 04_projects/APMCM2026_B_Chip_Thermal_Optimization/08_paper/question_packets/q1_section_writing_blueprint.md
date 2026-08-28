# Q1 章节写作蓝图

## Metadata

- Contest: APMCM 2026 中文赛项
- Problem: B 题 高性能芯片热管理系统的优化问题
- Question: Q1
- Section: 机理数学模型与参数影响规律
- Active contest profile: APMCM
- Source model/result files: `stage3_domain_analysis.md`、`stage6_detailed_model_design.md`
- Draft status: drafted

## Section Job And Reader Question

- Section job: 将芯片歧管式微通道中的传热与流动过程转化为结构参数到三项性能指标的机理数学模型。
- Reader question: 三个结构参数如何通过几何、流动和传热作用改变热阻、压降与温度非均匀性？
- Controlling claim: 通过结构—等效几何—流动换热状态—性能指标三层函数链，可以得到闭合关系 `(R*,Δp*,U*)=F(a,b,n;θ)`。
- Required input: 附件 1 的结构、材料和边界条件。
- Output passed to next question: Q2 代理模型的物理一致性判据，不传递任何 Q2 拟合结果回 Q1。

## Strategy Retrieval

| Strategy | Source cases | Maturity | Why applicable | Unsuitable-condition check | Localization decision |
|---|---|---|---|---|---|
| 物理对象与边界→守恒关系→等效几何→状态量→性能指标 | `competition_paper_structure_and_paragraph_moves.md` | stable reference | Q1 属于机理模型 | 不用于代理结果解释 | 采用 |
| 结果→比较→解释 | 通用结果段策略 | stable reference | Q1 无数值求解结果 | 不适用 | 拒绝 |

## Paragraph Role Plan

| Paragraph | Role | Controlling Claim | Evidence | Transition |
|---|---|---|---|---|
| P1 | 问题分析 | 结构参数经等效几何量和状态量改变指标 | 机理路径图 | 引出控制方程 |
| P2 | 模型假设 | 稳态不可压缩共轭传热是当前可建立的母模型 | 题面工况与物性 | 引出流体方程 |
| P3 | 物理母模型 | 速度、压力与温度场由守恒方程共同确定 | 连续、动量、能量和导热方程 | 引出降阶闭合 |
| P4 | 闭合降阶模型 | 三层函数链给出可计算的 `F(a,b,n;θ)` | 等效几何、压降、换热和分配模型 | 引出参数规律 |
| P5 | 参数 `a` | 换热面积增加与阻塞增强相互竞争 | 几何与压降分解 | 引出 `b` |
| P6 | 参数 `b` | 歧管段阻力有下降倾向，但总性能方向依赖流量分配 | 截面积、速度、水力直径关系 | 引出 `n` |
| P7 | 参数 `n` | 换热面积与累计阻力同时增加 | 面积和局部损失累加 | 引出指标体系 |
| P8 | 指标合理性与边界 | 三指标共同覆盖散热、能耗与热点风险 | 指标角色表 | 传递给 Q2 |

## Evidence And Figure Table Plan

| Claim | Evidence | Figure or table | Insertion point | Written interpretation | Boundary |
|---|---|---|---|---|---|
| 结构参数与指标形成闭合函数 | 控制方程与三层降阶函数 | Q1 闭合模型图 | 问题分析后 | 解释每层函数与参数来源 | 系数需标定 |
| 三参数存在竞争作用 | 几何关系、压降分解、换热面积 | 参数作用方向表 | 参数规律后 | 区分确定方向和不确定方向 | 不引用 Q2 |
| 三指标共同必要 | 工程含义分析 | 指标合理性表 | 结尾 | 说明多目标必要性 | 不设置权重 |

## Transition And Boundary Plan

- Previous section link: 从题意和附件结构说明进入。
- Internal transition risks: 避免把控制方程写成公式罗列；避免将“倾向”写成“严格单调”。
- Next section link: Q1 只向 Q2 输出物理一致性判据。
- Claims that must be weakened: 完整几何缺失时，不能给出显式数值解与严格单调性。
- Conclusion boundary: 不使用附件 2 回归结果证明 Q1。

## Reverse Outline And Review

| Paragraph | Actual message after drafting | Matches planned role? | Evidence complete? | Transition works? | Revision |
|---|---|---|---|---|---|
| P1 | 建立结构—场—指标链 | yes | yes | yes | 无 |
| P2–P4 | 定义假设、控制方程和三层闭合函数 | yes | yes | yes | 无 |
| P5–P7 | 解释三个参数的竞争作用 | yes | yes | yes | 保留倾向性表述 |
| P8 | 说明指标体系与边界 | yes | yes | yes | 无 |
