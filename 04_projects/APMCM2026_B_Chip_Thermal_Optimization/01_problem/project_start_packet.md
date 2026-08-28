# APMCM 2026 B 题项目启动包

## 1. 基本信息

- 项目 ID：`APMCM2026_B_Chip_Thermal_Optimization`
- 竞赛配置：`APMCM`
- 赛道：中文赛项
- 题目：B 题 高性能芯片热管理系统的优化问题
- 工作模式：`live_competition_mode`
- 项目路径：`04_projects/APMCM2026_B_Chip_Thermal_Optimization/`
- 启动日期：2026-06-13
- 当前阶段：Stage 11–12 问题级论文证据包；Q1 已形成，等待团队接受

## 2. 合规边界

- 不搜索、浏览、复用或总结本届赛题讨论、解答、代码仓库、博客、论坛、社交媒体或群聊内容。
- 可使用题包内给出的三篇学术论文理解专业背景、物理机制、指标含义和验证思路，但不得把论文中的模型路线直接当作本题答案。
- 所有数据、公式、代码结果、图表和结论必须可追溯。
- 当前未取得活动年度正式提交规则、论文模板、截止时间、命名规则和 AI 使用披露要求，均标记为待核验。

## 3. 源材料清单

| 材料 | 必需性 | 状态 | 用途 |
|---|---|---|---|
| B 题题面 PDF | 必需 | 已核验可读 | 确定五问要求与交付物 |
| 附件 1 结构参数说明 PDF | 必需 | 已核验可读 | 确定结构、材料和边界条件 |
| 附件 2 样本数据 XLSX | 必需 | 已核验可读 | 确定变量、指标、样本设计与数据质量 |
| 三篇题包参考论文 | 参考 | 已核验可读 | 专业背景、机理和验证思路 |
| 活动年度正式提交规则 | 必需 | 缺失 | 截止时间、命名、格式、匿名和支持材料要求 |
| 正式论文模板 | 待核验 | 缺失 | Stage 12 前完成模板权威性判断 |

详细路径与哈希见 `source_inventory.md`。

## 4. 当前技能路线

| 阶段 | 技能 | 状态 |
|---|---|---|
| Stage 1 | `problem-understanding-researcher` | 已接受 |
| AI 使用记录 | `ai-disclosure-recorder` | 已启动 |
| Stage 2 | `task-graph-classifier` | 已接受 |
| Stage 3 | `domain-knowledge-analyst` | 已接受 |
| Stage 4 | `modeling-idea-analyzer` | 已接受 |
| Stage 5 | `pipeline-pattern-matcher` | 已接受 |
| Stage 6 | 各问题建模专家技能 | 已完成首轮详细模型设计 |
| Stage 7 | `model-interface-auditor` | 已完成首轮审查 |
| Stage 8 | `model-feasibility-tester`、`code-reproduction-orchestrator` | 已通过最小可行性实验 |
| Stage 9 | 路线综合比较与选择 | 已确定主路线、备选与放弃路线 |
| Stage 10 | `code-reproduction-orchestrator`、`visualization-designer`、`model-validity-auditor` | 正式结果、表图与审查已完成 |
| Stage 11–12 | `chinese-paper-writer`、`visualization-designer`、`model-validity-auditor` | Q1 审查包已形成，等待团队接受 |

## 5. 主要风险

- 数据风险：84 个样本无缺失，但没有重复试验、噪声说明、仿真误差或样本外验证集。
- 物理风险：附件只给出无量纲性能结果，三项指标的精确定义和无量纲化基准未在附件文字中明确。
- 优化风险：三个目标存在冲突，问题 3 的“一个综合最优”依赖可解释且可辩护的综合准则。
- 鲁棒性风险：问题 4 的偏好变化与问题 5 的参数/工况扰动属于两类不同不确定性，不能混为一谈。
- 合规风险：正式提交规则和 AI 披露要求尚未核验。
