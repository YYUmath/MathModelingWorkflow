# 问题二正文写作蓝图（v2）

## Section Job And Reader Question

- Section job: 证明问题二建立的代理模型既有清楚的建模来源，也有可复现的算法和足以支撑问题三的验证证据。
- Reader question: 为什么用三次岭响应面、算法具体怎样求、结果可信到什么范围？
- Controlling claim: 在 80 个有针肋完整析因样本上，三次岭响应面是当前验证合同下兼顾预测、统一输出和解释性的主代理；严格内部层留出误差为 3.68%--6.95%，因此仅在附件支持域内调用。
- Required input from previous section or question: Q1 的热—流竞争和歧管分流机理；附件 2 的 84 组样本。
- Output passed to the next section or question: 三输出预测函数、验证风险、奇数层标记和备选模型分歧。

## Paragraph Role Plan

| Paragraph group | Role | Controlling Claim | Evidence | Transition |
|---|---|---|---|---|
| A1-A3 | task diagnosis | Q2 不是做一张拟合图，而是构造 Q3 可调用评价器 | 离散样本与连续搜索矛盾 | 检查数据拓扑 |
| B1-B4 | data diagnosis | 无针肋与有针肋不能共用一个光滑响应面 | 84=4+80，完整析因设计 | 决定特征模型 |
| C1-C5 | model derivation | 曲率、交互和小样本要求决定二次/三次岭/RBF三类候选 | 20 维基、岭闭式解、RBF核 | 进入统一比较 |
| D1-D6 | algorithm | 训练折标准化、重复 CV、留整层和完整内部层构成逐级验证 | 固定种子、40 折、显式终止 | 给出采用规则 |
| E1-E4 | decision | 主选择分数支持统一三次岭，严格检验暴露 RBF 分歧 | 两张误差表、验证阶梯图 | 分析结构规律 |
| F1-F4 | interpretation | 交互项决定联合优化，不能拼接单变量最优 | H 指标、响应面、权衡图 | 形成 Q3 接口 |
| G1-G3 | boundary | 千分级域内误差不等于新层/实验误差 | 3.68%--6.95% 严格 NRMSE | 本问结论 |
| S1-S6 | supplement | 团队可据此重建代码和进一步扩写 | 数据合同、伪代码逻辑、复杂度、风险 | 人工补充 |

## Evidence And Figure Table Plan

| Claim | Evidence | Figure or table | Insertion point | Written interpretation | Boundary |
|---|---|---|---|---|---|
| 数据是规则网格但存在拓扑断点 | 样本结构统计 | 路线图、参数分组箱图 | 数据结构后 | 解释为何 4 个基线不入模 | 基线仍保留作外部比较 |
| 高阶与交互是必要的 | 层内分散、非单调、交互强度 | 相关热图、交互面 | 候选构造前后 | 从证据推导模型复杂度 | 相关不等于因果 |
| 三次岭为当前主代理 | 同口径分数 | 候选模型比较表 | 算法之后 | 说明采用而非宣称万能 | 只对当前候选有效 |
| 新参数层误差高于随机 CV | 完整内部层留出 | 验证阶梯图和严格误差表 | 采用决定后 | 区分拟合、插值和新层预测 | 不代表实验精度 |
| 联合优化必要 | a×n、a×b 交互 | 交互面、单参数权衡 | 结果分析 | 解释 Q3 不可拼接局部最优 | 参考切片不是全局主效应 |

## Transition And Boundary Plan

- Previous section link: Q1 解释结构变量通过换热面积、局部阻力和流量分配改变性能，Q2 用数据估计该映射的数值响应。
- Internal transition risks: 不能在验证前先宣告三次岭“最优”；不能把严格检验中 RBF 的局部优势隐藏掉。
- Next section link: Q3 使用主代理预测，同时使用整层误差与主/备选模型分歧修正风险。
- Claims that must be weakened if evidence is missing: “高精度”“泛化良好”“奇数排数可靠”“真实芯片预测准确”。
- Conclusion boundary: current_best 仅表示已测候选中、当前数据和验证合同下最受支持的模型。

## Reverse Outline And Review

- Draft reverse outline: 已按“任务—数据—模型—算法—比较—解释—边界—接口”重建。
- Review status: pending human acceptance。

