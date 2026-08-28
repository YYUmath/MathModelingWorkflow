# 问题二问题特定写作画像（v2）

## Metadata

- Contest and active-year profile: APMCM 2026 中文赛项；官方终稿模板状态仍为 unclear，本文件按国赛优秀论文正文逻辑制作问题级审查稿。
- Problem and question: B 题高性能芯片热管理系统优化，问题二。
- Current-best baseline version: Q2 v2 candidate，三次岭响应面统一主代理。
- Official problem and attachment sources: 项目题面、附件 1、附件 2；附件 2 含 84 组结构—性能样本。
- Official guidance/commentary actually reviewed: CUMCM 2022C、2023C、2024C 官方赛后讲评，以及 2025 总体评价和 2026 数据类赛题多年点评的本地核验笔记。
- Eligible excellent papers/sections actually reviewed: CUMCM 2022C C155、2023C C228、2024C C038 的官方展示论文案例研究；仅迁移结构与证据安排，不使用原文措辞、算法参数或数值。
- Source-access gaps: APMCM 2026 正式模板与本题官方赛后点评尚未取得；当前不能宣称满足最终提交格式。

## 1. Task and evidence diagnosis

- Dominant mathematical task: 小样本、多输出、规则析因网格上的结构—性能代理回归。
- Secondary task types: 数据结构审查、非线性与交互诊断、候选模型比较、分组/整层验证、下游优化接口。
- Official deliverable: 建立三个结构参数到三项性能指标的预测模型，并评价拟合与预测效果。
- Reader decision or conclusion: 评委需要判断该代理模型是否有资格成为问题三的快速评价器，以及结论能否用于奇数排数和新参数组合。
- Input from previous question: 问题一给出的换热强化—流阻增加竞争、歧管分流和温度均匀性机理。
- Output passed to next question: 设计域内三项性能预测值、严格验证误差、奇数排数风险和备选模型分歧。
- Available formulas/derivations: 输入标准化、二/三次响应面、岭估计闭式解、RBF 核代理、NRMSE、分层选择分数、交互强度。
- Available code/results: 80 个有针肋样本；8 次重复五折；留 n=4,6,8 整层；完整内部参数层留出；三类候选比较；固定种子 20260613。
- Required figures/tables/audits: 建模路线、数据结构/趋势、关键交互面、单参数权衡、候选模型比较、验证阶梯、严格预测边界。

## 2. Official guidance localization

| Guidance source | Applicable requirement or warning | Evidence needed here | Writing decision | Boundary |
|---|---|---|---|---|
| 2022C 官方讲评 | 数据变换、样本规则和方法适配必须先于算法堆叠 | 说明无针肋拓扑突变和 80 组完整析因网格 | 先讲数据对象，再讲候选模型 | 不迁移玻璃成分数据的具体方法 |
| 2023C 官方讲评 | 先定义预测—决策接口，再选择预测或优化算法 | 明确 Q2 输出怎样被 Q3 调用 | 在问题分析与结论中两次闭合接口 | 不迁移 LSTM/PSO/NSGA-II |
| 2024C 官方讲评 | 算法结果必须带可行性与输出模板审查 | 同口径验证、边界和奇数层风险 | 把严格分层验证放在模型采用决定之前 | 不把启发式算法写法迁入本题 |
| 2025/2026 数据类官方评价 | 从数据生成与分组结构出发，避免随机划分和泛泛“高精度” | 重复 CV、整层留出、内部参数层留出及其差异 | 把验证单位和误差解释写入正文与摘要 | 官方信号不是数值评分表 |

## 3. Excellent-paper strategy candidates

| Paper and section | Rhetorical job | Evidence-placement strategy | Applicable? | Rebuild decision | Rejection reason or anti-copy boundary |
|---|---|---|---|---|---|
| 2022C C155 数据处理与分类 | 先说明数据约束再进入模型 | 数据规则—处理理由—模型后果 | yes | 用于说明拓扑分离与标准化 | 不复制其 CLR、决策树或阈值 |
| 2023C C228 预测到决策链 | 让预测输出服务后续决策 | 模型—验证—下游用途 | yes | 用于 Q2 到 Q3 的接口表达 | 不采用其黑箱模型堆叠节奏 |
| 2024C C038 优化与可行性 | 模型结果必须经约束/模板核验 | 主模型—风险—可行性闭环 | yes | 用于严格留出与边界说明 | 不采用 DEGA 或单篇算法呈现样式 |
| 本项目旧 Q2 v1 | 公式与图表齐全 | 先映射、后规律、再验证 | no | 仅保留证据与数值 | 建模和算法思想解释不足，已被用户否决 |

## 4. Reader-question sequence

| Order | Reader question | Planned subsection | Required derivation/evidence | Transition |
|---:|---|---|---|---|
| 1 | 本问究竟要构造什么，为什么不能直接查表？ | 问题分析与总体思路 | Q2 到 Q3 的输入输出合同、路线图 | 引出数据是否支持连续映射 |
| 2 | 84 组数据能否作为同一连续对象？ | 数据结构与建模依据 | 4 个无针肋基线与 80 个有针肋网格、趋势与交互证据 | 引出候选模型需表达曲率与交互 |
| 3 | 候选模型如何从数据结构推导出来？ | 代理模型构造 | 二次基线、三次岭、RBF 的表达与差异 | 引出统一比较而非先验指定 |
| 4 | 算法具体怎样运行，何时结束？ | 模型选择与求解算法 | 折内标准化、40 次验证、留整层、闭式求解、复杂度 | 引出采用决定 |
| 5 | 为什么最终保留三次岭，而不是误差更低的局部模型？ | 候选比较与采用决定 | 主选择分数、严格留出、解释性与模型分歧 | 引出规律解释和下游风险 |
| 6 | 参数怎样共同改变三项性能？ | 结构响应与交互规律 | 交互强度、响应面、单参数权衡 | 引出联合优化必要性 |
| 7 | 模型到底能预测到什么程度？ | 预测效果与使用边界 | 训练/CV/整层/完整层阶梯 | 给 Q3 明确合同 |

## 5. Detailed explanation contract

- Real-object-to-variable mapping: a 表示针肋宽度比，b 表示歧管深高比，n 表示整数排数；三个输出均越小越优。
- Formula derivation path: 原始结构变量 -> 训练折标准化 -> 20 维三次多项式基 -> 岭估计 -> 三输出系数矩阵 -> Q3 性能评价。
- Complete formulation required: 候选模型、岭目标函数与闭式解、验证指标、选择分数、最终向量映射。
- Parameter meaning and source: lambda=1e-4 为稳定三次基矩阵的微弱岭惩罚；RBF gamma 与 ridge 采用显式小网格；随机种子 20260613。
- Algorithm choice rationale: 样本仅 80 个且为规则网格，优先可解释、可审计的低维代理；RBF仅作局部非线性对照。
- Initialization: 每个训练折独立计算均值与标准差；禁止用验证折信息标准化。
- Iteration/search/update logic: 闭式解不迭代；算法依次遍历指标、候选、重复折和完整留出层。
- Stopping rule: 所有预设折、层和候选均完成即终止，不使用主观早停。
- Feasibility or constraint handling: 无针肋样本不进入连续代理；预测点限制在附件支持域；n 在 Q3 保持整数。
- Complexity and runtime discussion: 三次响应面单次训练约 O(Np^2+p^3)，p=20；RBF 单次训练约 O(N^3)；当前 N=80，均可快速完成。
- Numerical or statistical risks: 高阶项共线性、规则网格导致随机 CV 乐观、奇数层无真实标签、边界外推失真。
- Baseline/alternative comparison: 二次响应面为解释性基线；RBF 为局部非线性备选；严格留出下的模型分歧传给 Q3。
- Validation and sanity checks: 重复 CV、留排数层、完整内部参数层、物理方向与设计域检查。

## 6. Question-specific subsection architecture

```text
问题分析与总体思路
-> 数据结构、拓扑边界与特征诊断
-> 候选代理模型的推导和角色
-> 模型选择准则与可复现求解算法
-> 同口径比较和当前最优模型决定
-> 参数响应、交互与工程含义
-> 预测效果、适用边界和 Q3 接口
-> 团队补充：算法实现、复杂度与复现细节
```

- Why this sequence fits the question: 先证明“需要什么模型”，再证明“数据允许什么模型”，最后用同一验证合同决定采用方案，符合数据类题目的评分阅读顺序。
- Why a generic or source-paper sequence was rejected: 旧版“图—公式—表”顺序不能说明选型和算法；单篇优秀论文也不能提供通用结构。
- Expected paper-width figures and tables: 6 幅图、2 张核心表；正文图与交付图为同一最终版本。
- Expected conclusion and validity boundary: 三次岭响应面是当前数据和验证合同下的统一主代理，不是全局最优算法证明，也不支持设计域外推。

## 7. Human architecture decision

- Status: revise
- Reviewer: user/team
- Required changes: 审阅 Q2 v2 正文与补充说明后决定是否 human_accepted；未接受前不得冻结为下一问基线。

