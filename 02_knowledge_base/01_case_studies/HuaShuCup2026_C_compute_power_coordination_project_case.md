# HuaShuCup 2026 C Project Case: 算—储—电协同调度

## 1. Source Packet And Evidence Boundary

| Item | Status | Evidence | Confidence | Boundary |
|---|---|---|---|---|
| 获奖提交论文 | verified file | 用户提供 `CCM2603412.pdf`; 143 页；SHA-256 `973EF3BEB1CE873973315CC20603B92AFAB5A57AA14A2484E30F506604CAA298` | high | 论文文件真实存在且可提取；不因获奖而自动认定模型结论全部正确。 |
| 奖项 | user-confirmed | 用户说明“获得了一等奖” | medium | 截图未显示奖项等级，未用证书或官方获奖名单独立核验。 |
| 评委意见 | verified user-provided screenshot | 2026-08-24 用户提供的成绩查询页截图；SHA-256 `53AB33CBDB25C1D9736285433D59F17254520CECA9C303D956DF947539CD6510` | high for text, medium for provenance | 截图可读且页面标注“综合评价”；不是官方赛后指导文件。 |
| 赛题和附件约束 | project-local derived note | `04_projects/HuaShuCup2026_C_CalcPowerCoordination/01_problem_understanding/official_attachment1_constraint_contract.md` | medium-high | 本轮未取得原始官方题面与附件，不能把派生笔记升级为原始官方来源。 |
| 论文逐页文本 | verified exact extraction | `04_projects/HuaShuCup2026_C_CalcPowerCoordination/09_audit/CCM2603412_full_text.txt` | high | 新 PDF 的 `pdftotext -layout` 输出与该文件 SHA-256 完全一致。 |
| 项目正式结果 | available | `07_tables/q1_formal/`, `q2_formal_epsilon_revised_20260808/`, `q3_formal/`, `q4_joint/` | high for stored artifacts | 本轮核对了关键表值，但因原始附件目录缺失未执行全量重跑。 |
| 后续重构稿 | verified project artifact | `08_paper/final_rebuild/CCM2603412_final_rebuild.pdf`; 9 页 | high | 它是项目后续改进稿，不是本次获奖评审所见的 143 页提交稿。 |

### Source Role

- 来源类型：用户提供的获奖项目论文与评委反馈。
- 用户确认角色：`team_primary_writing_baseline`、`team_delivery_baseline`、`structure_reference`、`evidence_chain_case`、`incremental_revision_case`。
- 使用顺序：先学习并达到团队在限时竞赛中的结构、技术展开、信息密度和交付完整度，再根据评委意见增量提升。
- 身份边界：它不是已独立核验的“官方优秀论文语言样本”，但这是来源分类边界，不影响其作为团队主基线的地位。
- 奖项说明：一等奖和用户确认共同支持“团队当前最高实战水平”这一定位；局部缺陷用于确定下一步提升点，而不是否定整篇论文的基准价值。

## 2. Problem Background And Real-World Essence

题目处理多区域数据中心的算力需求、任务服务、区域电力结构和储能跨时调节。真实决策对象不是四个孤立模型，而是两类柔性的协调：

1. 任务侧柔性：不同任务可否延迟、迁移以及占用多少 GPU、IT 和设施容量；
2. 能源侧柔性：新能源、市电、外送和储能充放电如何在时间上平衡设施负荷。

核心困难是保持账本、约束和结论的一致性：预测误差不能替代任务级 SLA 审计；任务迁移改变负荷后必须重新结算能源；储能方案必须满足逐时能量平衡和终端 SOC 回补；启发式结果不能写成全局最优。

## 3. Overall Objective

在任务服务、区域容量、网络时延、能量守恒、储能边界和终端状态约束下，形成一条从需求认识到联合调度的可复核路线，并用成本、购电碳排、净购电峰值或波动、新能源利用率及任务服务指标评价方案。

## 4. Subproblem Decomposition

| Question | Target | Main method in submitted paper | Output used downstream | Main risk |
|---|---|---|---|---|
| 问题一 | 需求预测与基础任务排程 | 时序特征 + XGBoost；两阶段确定性列表调度 | 预测评价、任务可行域、继承占用、容量与服务审计 | 测试集 MWAPE 31.69%，预测偏差较大；聚合预测不能代替任务级调度。 |
| 问题二 | 固定储能轨迹下的碳感知任务调度 | 边际能源结算；可行初始解、局部搜索和 LNS；小规模精确枚举 | 调整后任务、设施负荷和能源结算 | 评委认为策略结果不准确且缺少收敛曲线对比；具体所指策略编号无法仅凭截图确定。 |
| 问题三 | 固定设施负荷下的储能协同优化 | 全周期 LP；单目标锚点、归一化平衡、去退化 | 储能、购售电、新能源分配和 SOC 轨迹 | 多个锚点同解，容易把退化解误解释为目标一致；基准终端 SOC 不可行。 |
| 问题四 | 算—储—电联合协调与情景分析 | 任务候选搜索 + 能源 LP 精确复核；碳预算和扰动情景 | 联合方案、边界和机制解释 | 启发式不保证全局最优；任务侧边际贡献很小，需要集中比较才看得清。 |

## 5. Logical Relation And Whole-Problem Pipeline

```text
历史到达与任务字段
-> 时序诊断、预测模型比较与正式测试
-> SLA、完成期限、网络和容量可行域
-> 固定储能下的任务迁移与边际能源结算
-> 固定设施负荷下的储能/能源 LP
-> 任务候选搜索 + 能源 LP 逐候选复核
-> 场景、不可行边界和稳健性审计
-> 集中贡献表 + 机制图 + 有边界的结论
```

预测结果主要用于需求层理解和模型评价；后续任务调度仍以任务记录及硬约束为输入。问题二和问题三提供任务侧与能源侧模块，问题四在统一设施负荷与能源账本上重新求解，而不是简单拼接两问的最优结果。

## 6. Data Flow And Result Flow

| Producer | Consumer | Interface | Required audit |
|---|---|---|---|
| 历史任务聚合 | 预测模型 | 区域—任务类型—小时 GPU 需求 | 时间顺序划分、尺度不平衡、误差分解。 |
| 任务字段与继承占用 | 基础调度 | 到达、持续时长、GPU、时延、最晚完成、已有占用 | 实时任务到达即开工；全部任务在边界前结清。 |
| 任务调度 | 问题二结算 | 区域—小时 AI IT 负荷，经 PUE 转为设施负荷 | `GridPurchase` 与 `GridCharge` 分离；迁移不能错误扣除固定储能充电。 |
| 固定设施负荷 | 问题三 LP | 购电、新能源、充放电、SOC | 逐时平衡、功率上下界、终端 SOC、退化控制。 |
| 任务候选方案 | 问题四能源 LP | 区域—小时设施负荷 | 每个候选重新求能源侧，拒绝 SLA、容量或 LP 不可行候选。 |
| 四问输出 | 论文结论 | 指标表、审计表、图、代码路径 | 同口径对照；集中显示模块增量贡献和边界。 |

## 7. Artifact Verification And Reproducibility

### Verified In This Training Run

- PDF 为 A4、143 页、可提取文本；抽取文本与项目留存全文一致。
- 目视抽查第 1、5、11、24、35、42、53 页，覆盖摘要、编辑残留、预测结果、小规模验证、储能策略、联合贡献和 AI 使用说明。
- 29 个 `05_code/*.py` 文件通过 Python AST 解析。
- `05_code/run_all.py --help` 可执行，提供 `q1/q2/q3/q4/all` 路由。
- 存储结果表中的正式预测 `MacroTypeWAPE=0.2852685`，与后续重构稿采用的 28.53% 一致；获奖提交稿仍报告 31.69%。
- 问题二正式比较表、问题三五策略表和问题四联合比较表均存在并可读。

### Not Closed In This Training Run

- 默认原始附件目录 `E:\2026华数杯C题\附件` 当前不存在，无法从原始输入执行全量 `run_all.py`。
- 当前系统与 bundled Python 均缺少可用的完整 SciPy/Matplotlib 合同；临时依赖目录中的 SciPy 缺少 `scipy.optimize`，不能视为可运行环境。
- 因而本轮结论是“入口和已有证据可审计”，不是“当前机器已一键全量复现”。

## 8. Judge Feedback Mapping

| Judge observation | Paper/artifact evidence | Assessment | Workflow lesson |
|---|---|---|---|
| 问题一模型与求解详细 | 第 5–15 页给出特征、模型比较和两阶段调度 | supported | 详细过程是优点，但必须与正式结果版本绑定。 |
| 模型结果存在偏差；预测仍可提升 | 第 11 页 MWAPE 31.69%，细粒度 WAPE 65.02% | supported | 预测质量门不能只问“谁最好”，还要问“误差是否足以支持后续结论”。 |
| 排版不美观、图表清晰度不足 | 第 5 页残留“这个帮我稍微简化一下，太长了”；部分图字号密集 | directly supported | 提交前必须做页图级残留扫描和纸宽可读性检查。 |
| 问题二策略结果不准确 | 截图给出判断；仅凭截图无法定位到具体表/策略 | unresolved, high priority | 对所有策略重算硬约束、目标和统一基准；不要擅自解释评委未展开的错误。 |
| 缺失收敛曲线对比 | 正文只有“锚点收敛至同一方案”等结果性表述，没有迭代收敛轨迹对比 | supported as presentation gap | 启发式应输出目标—迭代、可行率和多随机种子分布；LP/MILP 则报告 gap、状态和时间，不能伪造迭代曲线。 |
| 两阶段排程可给出不同任务类型安排 | 第 15 页及相应调度结果 | supported | 服务可行性应独立于预测误差报告。 |
| 大规模算法通过小规模精确枚举 | 第 24 页：6 个任务、729 个组合、566 个可行组合 | supported, scope-limited | 玩具规模只验证局部正确性与映射，不证明全量全局最优。 |
| 储能运行和迁移结果分散 | 第 25–28、35–38、41–46 页分散展示 | supported | 应增加一张跨模块集中贡献表和一幅联合机制图。 |
| 各部分对联合方案贡献缺少集中对比 | 第 42 页只比较容量初排与联合方案，新能源利用率增量仅 0.0046 个百分点 | supported | 必须做预测/任务/储能/联合的分层或消融式增量比较。 |

## 9. Strengths

1. 全题形成“预测—任务—储能—联合”的完整系统，而非孤立堆模；
2. 问题一将需求预测与任务服务可行性分层；
3. 问题二用小规模精确枚举和负荷重构验证大规模启发式的局部正确性；
4. 问题三意识到同优解退化，并用二阶段规则减少任意储能轨迹；
5. 问题四对每个任务候选重新求能源 LP，并保留碳预算不可行边界；
6. 附录包含 AI 使用说明和代码，具备较强的可审计意图。

## 10. Risks And Weaknesses

- 获奖提交稿的预测指标偏高，且后续正式表值变为 28.53%，暴露出论文与最终结果版本未完全锁定；
- 第 5 页遗留编辑提示语，说明终稿残留扫描未闭合；
- 143 页主体、AI 说明和大量代码附录使结果证据分散，读者难以快速判断各模块贡献；
- 策略准确性被评委直接质疑，但当前截图不足以定位具体错误，必须保留“不确定”而非自行辩解；
- 缺少启发式的迭代轨迹、多种子分布或与精确解的系统差距曲线；
- 小规模枚举只覆盖极小子集，不能支撑全量最优性；
- 多目标锚点大量同解，结论高度依赖新能源、外送和储能边界；
- 当前缺原始附件和完整依赖环境，本轮不能声称一键复现。

## 11. Paper Narrative And Writing Anatomy

论文采用“摘要—问题重述—假设与符号—分问问题分析—逐问模型建立与求解—分析与检验—优缺点—AI 使用说明—代码附录”的完整竞赛结构。这一结构、技术展开深度和交付完整度应作为后续写作的团队主基线，而不是被默认压缩成更短、更概括的通用稿。

### Team-Baseline Writing Moves

1. 摘要按四个顶层问题逐段展开，每段使用“任务—建模对象—求解动作—验证—主要结果—图表落点”的完整链条；
2. 正文先集中完成问题分析，再进入逐问建模，使读者先理解四问关系和每问任务；
3. 每问开头给出思维框架图，然后依次展开数据或机制分析、变量与约束、目标函数、求解算法和结果分析；
4. 优化问题不省略变量、约束、目标和求解过程，结果段给出明确数值并紧跟机制解释；
5. 使用“首先—其次—再次—最后”“由表/图可知”“说明/表明/因此”等明确推进标记，保持中文竞赛论文的直接、技术化语气；
6. 通过表格、流程图、典型时窗、敏感情景和小规模精确检验形成较完整证据包；
7. 交付层保留 AI 使用说明、关键交互、人工修改情况和代码附录，体现完整性和可追溯意识。

训练边界如下：

- 团队写作基线证据计数：1，用户已明确批准；
- 官方优秀论文正向语言证据计数：0，仅表示未完成该类来源核验；
- 后续初稿应先匹配上述结构、展开深度、信息密度、正式语气和证据组织，再进入增强稿；
- 不复制原句、项目参数或数值，但允许学习其段落功能、推进节奏和交付颗粒度；
- 第 5 页编辑提示残留、结果分散、图表清晰度和数值版本问题属于增量修正项，不应被扩大成对团队整体写作水平的否定。

## 12. Transferable Experience

1. 预测—调度分层：误差评价与任务硬可行性分别闭环；
2. 状态账本分离：固定储能时区分供负荷购电和储能充电购电；
3. 大规模启发式必须有小规模精确基准，但结论限于正确性和质量下界；
4. 多目标锚点统一去退化，并单独报告基准可行状态；
5. 联合方案必须用集中贡献表说明各模块的边际作用；
6. 终稿必须对 PDF 页图做残留、清晰度、单位、引用和数值版本扫描；
7. 对团队后续写作，先达到本稿的结构完整度和技术展开水平，再进行证据、图表与终稿质量提升；
8. 评委意见应作为增量修改清单，而不是另起一套写作体系重写全文。

## 13. Non-Transferable Parts

- 具体 XGBoost 参数、WAPE/MWAPE、迁移率、成本、碳排、峰值和新能源利用率；
- 本题的 2406 小时终点、电价、碳强度、PUE、SOC、外送能力和任务 SLA；
- “碳排为零”“50% 碳预算不可行”或多个目标同解等项目特定现象；
- 将 LNS、LP、epsilon 约束或两阶段调度机械套到其他数据中心问题；
- 逐字复制句式、项目参数和数值；团队基线应复用结构功能和表达习惯，而不是复制文本。

## 14. Recommended Knowledge Assets

| Asset | Type | Training action |
|---|---|---|
| `HuaShuCup2026_C_predict_then_service_feasible_dispatch` | model module | 增加预测误差可接受性与版本锁定门。 |
| `HuaShuCup2026_C_fixed_storage_gridcharge_marginal_accounting` | model interface | 保留固定状态账本修正。 |
| `HuaShuCup2026_C_multiobjective_storage_anchor_degeneracy_guard` | validation pattern | 增加策略重算和求解证据类型区分。 |
| `HuaShuCup2026_C_task_energy_decomposition_lp_recheck` | model interface | 保留候选方案逐一 LP 复核边界。 |
| `HuaShuCup2026_C_long_paper_claim_evidence_format_audit` | writing pattern | 在团队基线之后执行页图残留、版本和交付审计。 |
| `HuaShuCup2026_C_team_competition_writing_baseline` | writing pattern | 新增用户批准的团队写作主基线；后续先对齐、再增强。 |
| `HuaShuCup2026_C_cross_question_flow_and_result_figure_evidence` | visualization pattern | 加入集中贡献表和收敛/求解证据规则。 |
| `HuaShuCup2026_C_award_without_evidence_closure_pitfall` | pitfall | 新增“奖项不替代质量闭环”的反例卡。 |
| `compute_storage_energy_coordination_candidate_pipeline` | candidate pipeline | 保持 evidence_count=1，不因同一案例的评委意见升级成熟度。 |
