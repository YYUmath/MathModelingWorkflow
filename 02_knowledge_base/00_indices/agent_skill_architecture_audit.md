# Agent 与 Skill 架构审查报告

审查日期：2026-05-07

审查对象：

- `AGENTS.md`
- `.agents/skills/` 下所有有效 `SKILL.md`

审查边界：

- 本报告只审查 Agent 与 Skills 的职责边界、冲突、缺口和演进建议。
- 本次未修改 `AGENTS.md`、任何 `SKILL.md`、references、templates、checklists 或 scripts。
- `.agents/skills/code-reproduction-auditor/` 目录存在，但当前未包含 `SKILL.md`，因此不视为有效 Skill。

## 1. 当前 AGENTS.md 的职责是否过重

结论：`AGENTS.md` 当前承担了“全局宪法 + 工作流总路由 + 部分 Skill 细则 + 代码规范 + 写作规范 + 合规规范 + Git 边界”的多重职责，略偏重，但尚未失控。

它适合保留的内容：

1. 仓库目标和核心原则。
2. 顶层目录结构。
3. 优秀论文训练流程的阶段顺序。
4. 实际竞赛流程的阶段顺序。
5. 外部 Skill 的优先级边界。
6. 活比赛合规规则。
7. Skill 演进的保守原则。
8. Git 提交边界规则。

它目前偏重的内容：

1. Case Study 的详细字段要求与 `case-study-analyzer` 有较多重复。
2. Knowledge Card 的详细字段要求与 `knowledge-card-builder` 有较多重复。
3. 实际竞赛 12 阶段中，每个阶段的细节已经接近 Skill 级说明。
4. 代码要求停留在通用原则层面，但又不足以承担代码工程总指挥功能。
5. 写作要求与 `chinese-paper-writer` 有部分重复。

建议：`AGENTS.md` 不需要大改，应保持为“总规则 + 路由图 + 禁止事项 + 最小完成标准”。详细输出模板、检查表、脚本规范、代码目录设计、复现流程应下沉到对应 Skill 的 `references/`、`templates/`、`checklists/` 或 `scripts/`。

## 2. 当前 Skills 的职责分工表

| Skill | 当前职责 | 所属阶段 | 主要产出 | 边界判断 |
|---|---|---|---|---|
| `case-study-analyzer` | 分析优秀论文与官方题目、检查输入完整性和证据质量 | 优秀论文训练 | 全问题 Case Study | 边界清楚，是训练流程入口 |
| `knowledge-card-builder` | 从 Case Study 中提取子问题级可复用知识 | 优秀论文训练 | Knowledge Cards | 边界清楚，但可增加代码模式卡片类型或交给新代码 Skill |
| `pipeline-pattern-matcher` | 设计或沉淀全题建模路线 | 训练与比赛 | 三类建模路线、阶段映射、接口表 | 边界清楚，但不应负责代码工程结构 |
| `task-graph-classifier` | 新题拆解为子问题任务图并推荐 Skill 路由 | 比赛前期 | 子问题图、标签、依赖、Skill 路由 | 边界清楚，是比赛流程入口 |
| `domain-knowledge-analyst` | 分析领域背景、变量含义、现实约束和机制关系 | 比赛前期 | 变量表、机制表、建模启示 | 边界清楚 |
| `evaluation-modeling-expert` | 评价、指标、权重、排序、方案选择模型设计 | 子问题建模 | 指标体系、权重方法、评价公式、稳健性计划 | 边界清楚 |
| `prediction-modeling-expert` | 预测、回归、时间序列、风险预测模型设计 | 子问题建模 | 预测目标、特征、候选模型、验证指标 | 边界清楚 |
| `optimization-modeling-expert` | 约束优化、调度、资源分配、路径、选址模型设计 | 子问题建模 | 决策变量、目标函数、约束、算法 | 边界清楚 |
| `classification-modeling-expert` | 分类、聚类、识别、异常检测、特征分析 | 子问题建模 | 标签判断、特征设计、模型、指标 | 边界清楚 |
| `graph-network-modeling-expert` | 图网络、路径、流、连通性、节点重要性、传播 | 子问题建模 | 节点、边、权重、图算法、解释 | 边界清楚 |
| `mechanism-modeling-expert` | 机理模型、微分/差分方程、动态系统、参数估计 | 子问题建模 | 状态变量、参数、方程、求解与验证方案 | 边界清楚 |
| `simulation-modeling-expert` | 蒙特卡洛、元胞自动机、智能体、排队、情景模拟 | 子问题建模 | 仿真实体、规则、随机种子、重复计划 | 边界清楚 |
| `model-interface-auditor` | 审查多模型之间的数据、结果、结论、叙事接口 | 路线审查 | 接口表、问题清单、修订建议 | 边界清楚，但不实际重构代码 |
| `model-feasibility-tester` | 对候选模型做最小可运行实验和稳定性检查 | 建模验证 | 最小实验、运行风险、是否推进建议 | 边界清楚，但只验证局部可行性 |
| `model-validity-auditor` | 最终审查模型有效性、复现性、结论支撑和盲仿风险 | 最终审查 | 问题表、数学有效性和复现性判断 | 边界清楚，但不是代码架构负责人 |
| `visualization-designer` | 设计数学建模论文图表 | 结果表达 | 图表清单、目的、数据、结论、代码建议 | 边界清楚，是建模论文主图表 Skill |
| `chinese-paper-writer` | 写作或修改中文数学建模论文 | 论文写作 | 论文段落、结构、结果表达 | 边界清楚，是中文建模论文主写作 Skill |
| `nature-figure` | 高水平期刊图件制作工作流 | 外部补充 | Python/R 高质量图件方案与导出规范 | 应仅作为补充，不应覆盖 `visualization-designer` |
| `nature-polishing` | 英文学术表达与结构润色 | 外部补充 | 英文润色文本和修改说明 | 应仅作为语言补充，不应覆盖 `chinese-paper-writer` |
| `ai-disclosure-recorder` | 记录 AI 使用情况 | 合规记录 | AI 使用详情记录 | 边界清楚 |
| `skill-evolution-manager` | 判断 Skill 系统是否需要演进 | 训练后/项目复盘 | 更新候选、审批清单、日志草案 | 边界清楚，强调不自动修改 |

## 3. Skills 之间是否有冲突或重叠

### 3.1 明确冲突

当前没有发现严重逻辑冲突。大多数 Skill 的触发条件、目标和产出是互补的。

### 3.2 需要管理的重叠

| 重叠对象 | 重叠内容 | 风险 | 建议边界 |
|---|---|---|---|
| `AGENTS.md` 与 `case-study-analyzer` | 输入完整性、官方题目对照、证据验证 | 同一规则双处维护，未来可能不一致 | AGENTS 只保留“必须做”，详细表格和字段放 Skill |
| `AGENTS.md` 与 `knowledge-card-builder` | 知识卡字段 | 字段更新时容易漏改 | AGENTS 保留“必须沉淀为子问题级卡片”，字段由 Skill 管 |
| `pipeline-pattern-matcher` 与 `model-interface-auditor` | 都关注模型接口 | 路线设计和审查职责可能混淆 | 前者负责“设计候选接口”，后者负责“审计接口是否成立” |
| `model-feasibility-tester` 与未来代码 Skill | 都会运行代码 | 局部实验和全项目工程统筹可能混淆 | feasibility tester 只做最小验证；代码 Skill 负责工程结构、复现流水线、结果资产管理 |
| `visualization-designer` 与 `nature-figure` | 都涉及图件 | 高影响期刊风格可能覆盖中文建模图表逻辑 | 中文建模默认 visualization；Nature 仅在明确需要高质量科学图件时补充 |
| `chinese-paper-writer` 与 `nature-polishing` | 都涉及论文表达 | 英文学术逻辑可能覆盖中文建模结构 | 中文论文默认 chinese；Nature polishing 只处理英文表达或语言层面 |
| 各 modeling expert 与 `domain-knowledge-analyst` | 都会提到变量、假设、风险 | 模型专家可能跳过领域分析直接选模型 | domain 先解释现实约束；model expert 后建立数学结构 |
| `model-validity-auditor` 与 `model-interface-auditor` | 都做审查 | 最终审查可能重复接口审查 | interface auditor 专审链条连接；validity auditor 审全局有效性与证据支撑 |

### 3.3 外部 Skill 的覆盖风险

`AGENTS.md` 已明确说明：

- `nature-figure` 是 `visualization-designer` 的补充；
- `nature-polishing` 是 `chinese-paper-writer` 的补充。

这个方向正确。建议未来只增加最小路由句，不要把 Nature 系列 Skill 的详细规则搬进 AGENTS。

## 4. 缺少哪些关键 Skill

当前最明显缺口是代码工程统筹层。现有系统覆盖了“问题理解、模型设计、模型接口、局部可行性、可视化、写作、最终审查”，但缺少一个贯穿训练和比赛的代码负责人。

关键缺口如下：

1. 代码复现 Skill：用于复现优秀论文代码、记录运行环境、依赖、输入输出、复现差异。
2. 代码总指挥 Skill：用于比赛阶段设计项目代码结构、数据流、模型流、结果流和脚本执行顺序。
3. 代码资产沉淀 Skill：用于保存优秀代码模式、通用脚本模板、数据处理模板、绘图/表格生成模板。
4. 代码接口审查 Skill：用于检查不同子问题脚本之间是否共享一致的数据格式、文件路径、随机种子、输出命名和结果表结构。
5. 复现报告 Skill：用于生成“代码如何运行、结果如何生成、文件如何对应论文图表”的审查记录。

这些功能不应由 `model-feasibility-tester`、`model-interface-auditor` 或 `model-validity-auditor` 临时兼任。它们可以审查代码结果，但没有负责整体代码架构。

## 5. 是否建议新增 code-reproduction-orchestrator

结论：建议新增 `code-reproduction-orchestrator`，优先级高。

理由：

1. 仓库目标明确要求代码可运行、结果可复现、图表可追踪。
2. 优秀论文训练阶段不仅需要读论文，还需要判断代码或结果文件是否能被复现。
3. 比赛阶段多子问题会产生多个脚本，如果没有统一代码流，很容易出现“模型分别成立，代码接不上”的问题。
4. 当前已有 `.agents/skills/code-reproduction-auditor/` 空目录，说明代码复现审查曾被考虑过，但尚未形成有效 Skill。
5. 该 Skill 与现有 Skill 互补，不会替代建模专家、可视化或最终审查。

命名建议：

- 首选：`code-reproduction-orchestrator`
- 备选：`code-workflow-orchestrator`
- 不建议只叫：`code-reproduction-auditor`

原因：该 Skill 不应只“审计”，还应在比赛阶段主动统筹代码结构与执行流程。

## 6. 如果新增，应该负责什么，不应该负责什么

### 6.1 应该负责

训练阶段：

1. 检查优秀论文是否提供代码、数据、结果文件或补充材料。
2. 设计代码复现路线：环境、依赖、输入文件、运行顺序、输出文件。
3. 复现论文中的关键表格、图件或中间结果。
4. 记录无法复现的原因，例如缺数据、缺参数、代码不可运行、结果文件缺失。
5. 将可复用代码模式沉淀为 references、templates 或 scripts 的候选。
6. 为 Knowledge Cards 提供 `reproduction_suggestions` 和代码证据。

比赛阶段：

1. 设计项目代码目录结构和脚本分层。
2. 规定数据流、模型流、结果流和文件命名。
3. 统筹不同子问题脚本之间的输入输出接口。
4. 管理随机种子、参数配置、日志、运行入口和输出路径。
5. 保证图表、表格、论文结论能追溯到具体代码和输出文件。
6. 组织最终复现命令，例如从原始数据到全部结果的一键或分步运行。
7. 配合 `model-feasibility-tester` 接收最小实验，并把可行模型纳入正式代码结构。
8. 配合 `visualization-designer` 确保图表代码使用正式结果文件，而不是临时数据。
9. 配合 `model-validity-auditor` 提供代码复现证据。

建议输出：

1. Code architecture plan。
2. Data/model/result flow table。
3. Script responsibility table。
4. Input-output contract table。
5. Reproduction command list。
6. Output artifact manifest。
7. Code risk and repair list。
8. Reusable code pattern candidates。

### 6.2 不应该负责

1. 不负责替代各建模专家选择模型。
2. 不负责替代 `pipeline-pattern-matcher` 决定全题建模路线。
3. 不负责替代 `model-interface-auditor` 判断数学模型链条是否合理。
4. 不负责替代 `visualization-designer` 决定图表叙事功能和论文位置。
5. 不负责替代 `chinese-paper-writer` 撰写论文正文。
6. 不负责把一次性代码经验直接升级为 SKILL.md 规则。
7. 不负责伪造数据、参数、运行结果或复现成功结论。

## 7. AGENTS.md 需要增加哪些最小路由说明

建议只增加最小路由，不增加详细模板。

建议新增路由点：

1. 在优秀论文训练流程中，在 Case Study 或 Knowledge Card 阶段之后增加：
   - 当论文提供代码、数据、结果文件或可复现实验时，使用 `code-reproduction-orchestrator` 检查复现路径、运行环境、输入输出和可沉淀代码模式。

2. 在实际竞赛流程 Stage 7 和 Stage 9 之间增加：
   - 当候选模型通过最小可行性测试后，使用 `code-reproduction-orchestrator` 设计正式代码结构、脚本接口、数据流、模型流、结果流和复现命令。

3. 在 Stage 9 Produce formal results 中增加：
   - 代码实现应由 `code-reproduction-orchestrator` 统筹输入输出契约和结果资产清单。

4. 在 Stage 12 Final audit 中增加：
   - 最终审查时，`model-validity-auditor` 应引用 `code-reproduction-orchestrator` 产出的复现证据和 artifact manifest。

5. 在 Skill system evolution 中增加：
   - 代码模式、脚本模板和复现检查项应先进入新 Skill 的 `references/`、`templates/`、`checklists/` 或 `scripts/`，不得直接写入 AGENTS。

## 8. 哪些内容不应该写进 AGENTS.md

以下内容不建议写入 AGENTS.md：

| 内容 | 推荐位置 | 原因 |
|---|---|---|
| Case Study 完整输出模板 | `case-study-analyzer/templates/` | AGENTS 只需要规定必须做 Case Study |
| Case Study 证据检查细则 | `case-study-analyzer/checklists/` 或 `references/` | 细则会演进，不宜放总规则 |
| Knowledge Card 字段模板 | `knowledge-card-builder/templates/` | 字段可能随卡片类型扩展 |
| 各模型选择规则 | 各 modeling expert 的 `references/model_selection_rules.md` | 避免 AGENTS 变成模型手册 |
| 各模型误用警告 | 各 modeling expert 的 `references/misuse_warnings.md` | 便于按模型类别维护 |
| 代码目录模板 | 新 `code-reproduction-orchestrator/templates/` | 属于代码工程模板 |
| 代码复现检查表 | 新 `code-reproduction-orchestrator/checklists/` | 属于可重复审查标准 |
| 常用代码脚手架 | 新 `code-reproduction-orchestrator/scripts/` 或 `05_scripts/` | 属于可执行机械操作 |
| 图表审稿级导出规范 | `nature-figure/references/` | 不应污染数学建模主流程 |
| 英文学术表达细则 | `nature-polishing/references/` | 只在英文润色场景使用 |
| 中文论文段落模板 | `chinese-paper-writer/templates/` | 论文模板会随比赛类型调整 |
| AI 使用记录模板 | `ai-disclosure-recorder/templates/` | 合规记录格式可独立维护 |

AGENTS.md 应保留的只有：何时调用哪个 Skill、哪些原则不能违反、哪些产物必须存在。

## 9. 修改建议清单

本节只列建议，不执行修改。

### 9.1 高优先级

1. 新增 `code-reproduction-orchestrator` Skill。
   - 建议创建 `SKILL.md`、`references/`、`templates/`、`checklists/`、`scripts/`。
   - 先不要把大量代码规范写入 `SKILL.md`，主文件保持短而稳定。

2. 在 AGENTS.md 增加最小代码路由。
   - 优秀论文训练：当有代码/数据/结果文件时调用新 Skill。
   - 比赛阶段：最小可行性测试后调用新 Skill 统筹正式代码。
   - 最终审查：由 `model-validity-auditor` 引用新 Skill 的复现证据。

3. 处理空目录 `.agents/skills/code-reproduction-auditor/`。
   - 若保留，应补全为有效 Skill。
   - 若改名为 `code-reproduction-orchestrator`，应避免同时存在两个职责相近的代码 Skill。

### 9.2 中优先级

1. 将 AGENTS.md 中 Case Study 和 Knowledge Card 的详细字段逐步下沉到对应 Skill 模板。
2. 为 `visualization-designer` 增加一句边界说明：中文数学建模图表优先，`nature-figure` 仅作高级图件补充。
3. 为 `chinese-paper-writer` 增加一句边界说明：中文建模论文结构优先，`nature-polishing` 只作英文表达或语言层面辅助。
4. 为 `model-feasibility-tester` 增加与新代码 Skill 的接口说明：它产出最小实验，新代码 Skill 负责纳入正式工程结构。
5. 为 `model-validity-auditor` 增加对代码复现证据的引用要求。

### 9.3 低优先级

1. 建立一张 `skill_routing_index.md`，用一页表格描述比赛阶段和训练阶段的 Skill 调用顺序。
2. 为各 modeling expert 统一补充“输出代码需求应交给 code-reproduction-orchestrator 统筹”的边界说明。
3. 为 `knowledge-card-builder` 增加 `code_pattern` 或 `reproducibility_pattern` 类型的讨论，但不急于直接修改，需先确定新代码 Skill 的范围。

## 10. 建议的新 Skill 骨架

建议 `code-reproduction-orchestrator` 的 `SKILL.md` 只包含短规则：

1. 使用场景：
   - 复现优秀论文代码或结果。
   - 组织比赛项目代码结构。
   - 串联多子问题代码输入输出。
   - 生成复现命令和结果资产清单。

2. 目标：
   - 保证代码可运行、可复现、可审查。
   - 保证数据流、模型流、结果流和论文图表流一致。

3. 必需输出：
   - code architecture plan
   - data/model/result flow table
   - script responsibility table
   - input-output contract table
   - reproduction commands
   - artifact manifest
   - code risk list

4. 禁止事项：
   - 不伪造运行结果。
   - 不覆盖原始数据或原始论文。
   - 不让各子问题脚本自行定义冲突路径。
   - 不把临时实验结果当作正式结果。

详细内容放入：

- `references/code_architecture_rules.md`
- `references/reproduction_rules.md`
- `templates/project_code_structure_template.md`
- `templates/artifact_manifest_template.md`
- `checklists/reproducibility_checklist.md`
- `checklists/code_interface_checklist.md`
- `scripts/init_project_code_structure.py` 或同类脚手架

## 11. 总体判断

当前 Agent 与 Skills 的主线是健康的：AGENTS.md 提供全局方向，Skills 分别承担训练、建模、审查、表达和演进任务。主要问题不是现有 Skill 混乱，而是代码工程层缺席。

新增 `code-reproduction-orchestrator` 后，整个仓库的闭环会更完整：

`题目/论文理解 -> 任务图 -> 领域分析 -> 建模路线 -> 子模型设计 -> 接口审查 -> 可行性实验 -> 代码统筹 -> 正式结果 -> 图表设计 -> 论文写作 -> 最终审查 -> AI 记录/知识沉淀`

建议下一步先由人工确认是否新增该 Skill。确认后再创建 Skill 文件与 supporting folders，并将本报告的修改建议记录到 `skill_update_log.md`。
