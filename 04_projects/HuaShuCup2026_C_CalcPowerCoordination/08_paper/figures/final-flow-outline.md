# 终稿总流程图节点—边大纲

## Source

- Paper source: project-local reviewed manuscript（只作为证据与结果参考；公开版本不记录参赛编号或本机路径）
- Paper status: compressed final rebuild
- Project: `HuaShuCup2026_C_CalcPowerCoordination`
- Flowchart source path: `08_paper/figures/final-flow.drawio`
- Review date: 2026-08-11

## Manuscript Evidence Map

| Paper section | Mathematical argument | Key evidence | Downstream use |
|---|---|---|---|
| 问题一 | 18 条分层 GPU 序列预测；两阶段确定性列表调度 | 正式结果表测试集 MWAPE=28.53%；末端任务在 2406 h 前结清 | 为后续任务模型提供 SLA、容量与可行域定义 |
| 问题二 | 固定储能下的边际能源结算；ε-约束与 LNS | 成本下降 10.98%，碳排下降 8.92% | 输出弹性任务候选、设施负荷变化与碳感知策略 |
| 问题三 | 全周期储能 LP；锚点—收益矩阵—平衡解 | 平衡方案净购电波动 111.65 MWh | 输出严格 SOC 回补下的能源运行机制 |
| 问题四 | 任务侧候选搜索—能源侧 LP 精确复核 | 新能源高波动下 60% 碳预算仍可行，50% 不可行 | 形成算—储—电联合策略与适用边界 |
| 稳健性检验 | 预测滚动测试与参数扰动 | 约束残差、小规模精确验证、敏感性图 | 支撑结论边界 |

## Logic Atoms And Edges

| From | To | Relation |
|---|---|---|
| 官方任务、资源与电力数据 | 问题一 | 分层 GPU 需求序列与资源约束输入 |
| 问题一 | 问题二 | 时延分级、任务可行域与容量约束复用 |
| 官方电力与储能参数 | 问题二 | 固定储能基线与边际能源结算输入 |
| 官方电力与储能参数 | 问题三 | 设施负荷、储能边界与终端 SOC 输入 |
| 问题二 | 问题四 | 弹性任务候选与设施负荷重构 |
| 问题三 | 问题四 | SOC 递推、购售电与新能源分配模型 |
| 问题四 | 稳健性检验 | 基准方案在碳预算与新能源场景下重算 |
| 稳健性检验 | 联合策略 | 可行边界和机制结论 |

## Figure Role And Layout

- Figure role: whole-paper synopsis / model-interface system
- Dominant topology: baseline-with-extensions，问题二和问题三并行后在问题四合流
- First-glance path: `任务与电力数据 → 任务/储能两侧建模 → 联合协调 → 情景复核 → 协同策略`
- L1 nodes: 问题二、问题三、问题四、联合策略
- L2 nodes: 两阶段调度、边际结算、全周期储能 LP、碳预算/新能源场景
- L3 nodes: XGBoost、LNS、HiGHS、小规模验证
- Rejected relation: 不将问题一的预测值直接输入问题二或问题三；问题一仅复用任务可行域与容量规则。

## High-Signal Results

| Result | Formal figure placement |
|---|---|
| Q1：MWAPE=28.53%，2406 h 前结清 | 问题一节点脚注 |
| Q2：碳排下降 8.92% | 问题二节点脚注 |
| Q3：平衡方案波动 111.65 MWh | 问题三节点脚注 |
| Q4：60% 碳预算可行、50% 不可行 | 情景复核节点脚注 |

## Local Detail Decision

- 总图仅说明问题二、三向问题四传递的对象；不把 LNS 和 LP 的内部步骤塞入总图。
- 问题二 LNS 与问题四分解协调均以正文算法框说明，无需额外流程图。
