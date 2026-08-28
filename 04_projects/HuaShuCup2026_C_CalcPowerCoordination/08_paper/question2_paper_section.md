# 4 问题二：碳感知任务调度

## 4.1 问题重述

针对附件给出的 0--2399 小时任务到达记录、区域逐时电力参数和网络时延，需为每项任务确定执行区域和开工时刻。调度必须满足 GPU、IT 功率、设施功率、网络时延和完成时限约束；实时推理任务到达即开工，批量推理和 AI 训练任务可在其最迟完成时刻前移时。任务跨越 2400--2405 小时的执行部分仍计入结算，2406 小时仅是完成边界，不新增任务。

任务安排改变区域逐时 AI IT 负荷，并通过区域 PUE 转化为设施侧负荷，进而影响购电量、购电成本、碳排放和可再生能源消纳。本文以碳排放最小为主目标，以运行成本不高于官方源区域即时运行参考、可再生能源利用率不低于该参考为守护条件；网络时延以单任务 SLA 约束，并按任务敏感度分别报告服务指标。

## 4.2 问题分析与建模原则

本问的关键在于将“任务决策”与“区域--小时能源账本”连接起来。若仅按某区域平均碳强度迁移任务，将忽略任务到达、时延、容量和可再生能源出力的时变耦合；若直接把成本、碳排和时延按任意权重相加，又会使权重缺乏客观解释。为此，本文采用“碳优先、成本与新能源守护”的 ε-约束思路：先在所有硬约束下最小化碳排，再用不同守护预算考察可能的成本--碳和新能源--碳权衡。

附件一对问题二指定 `GPU_information.xlsx`、`workload_trace.xlsx`、`network_latency.xlsx`、`region_time_data.xlsx` 和 `power_mapping.xlsx` 五类数据，并未要求优化储能。因此，区域时序表中已有的储能充放电、`GridCharge`、新能源充电和外送量均保持不变；本问只度量任务迁移和移时引起的边际能源变化。该处理将储能决策留给后续问题，避免混入问题二。

## 4.3 模型假设与符号

作如下假设：任务连续、不可抢占执行，跨小时占用按实际重叠时间折算；实时推理任务不得延后开工；批量推理和训练任务的开工时刻取整数小时；负荷减少只能减少供负荷购电，不得抵减固定的储能电网充电量 `GridCharge`。

| 符号 | 含义 |
|---|---|
| (i\in I)、(r\in R)、(t\in T) | 任务、区域与结算时段，(T=\{0,\ldots,2405\}\) |
| (a_i,d_i,g_i,p_i,o_i,f_i) | 到达时刻、持续时间、GPU 需求、单位 GPU 功率、来源区域、最迟完成时刻 |
| (x_{ik}) | 任务 (i) 是否选择候选安排 (k=(r,s)) |
| (G_r,P_r^{IT},P_r^F,\mathrm{PUE}_r) | 区域 GPU、IT 功率、设施功率上限及 PUE |
| (C,E,\eta) | 调度后的运行成本、碳排放和新能源利用率 |
| (C^0,\eta^0) | 官方源区域即时运行参考的成本和新能源利用率 |

## 4.4 碳感知调度模型

### 4.4.1 决策变量与负荷映射

候选安排 (k=(r,s)) 表示任务 (i) 在区域 (r)、时刻 (s) 开工。仅当网络时延 (n_{o_i r}\le q_i)、实时任务满足 (s=a_i)，以及弹性任务满足 (s+d_i\le\min(f_i,2406)) 时，候选才被保留。每项任务恰选一个候选：

$$
\sum_{k\in K_i}x_{ik}=1,\qquad x_{ik}\in\{0,1\},\quad i\in I.
$$

设任务在时段 (t) 的实际重叠时长为

$$
\omega_{ikt}=\max\{0,\min(t+1,s+d_i)-\max(t,s)\}.
$$

则区域 GPU 占用、AI IT 负荷和设施侧负荷分别为

$$
U_{rt}^{GPU}=\sum_i\sum_{k=(r,s)}g_i\omega_{ikt}x_{ik},\qquad
P_{rt}^{AI}=\sum_i\sum_{k=(r,s)}g_ip_i\omega_{ikt}x_{ik},
$$

$$
P_{rt}^{F}=\mathrm{PUE}_r\bigl(B_{rt}+P_{rt}^{AI}\bigr),
$$

其中 (B_{rt}) 是附件给定的非 AI IT 负荷。容量约束为

$$
U_{rt}^{GPU}\le G_r,\quad B_{rt}+P_{rt}^{AI}\le P_r^{IT},\quad P_{rt}^{F}\le P_r^F,\qquad \forall r,t.
$$

### 4.4.2 固定储能下的边际结算

设 \(\bar P_{rt}^{F}\) 为附件给定的基准设施负荷，调度引起的变化为

$$
\Delta_{rt}=P_{rt}^{F}-\bar P_{rt}^{F}.
$$

将附件的总购电拆为供负荷购电与固定储能充电购电：

$$
\bar G_{rt}^{L}=\texttt{GridPurchase}_{rt}-\texttt{GridCharge}_{rt}.
$$

当负荷增加时，优先消纳基准弃电；当负荷下降时，仅减少 \(\bar G_{rt}^{L}\)，保持 `GridCharge` 不变。令 \(\bar U_{rt}\)、\(\bar K_{rt}\)、\(\bar G_{rt}\) 分别为基准直接新能源消纳、弃电和总购电，则

$$
\alpha_{rt}=\min\{[\Delta_{rt}]_+,\bar K_{rt}\},\quad
\beta_{rt}=\min\{[-\Delta_{rt}]_+,\bar G_{rt}^{L}\},\quad
\gamma_{rt}=[-\Delta_{rt}]_+-\beta_{rt},
$$

$$
u_{rt}=\bar U_{rt}+\alpha_{rt}-\gamma_{rt},\quad
h_{rt}=\bar K_{rt}-\alpha_{rt}+\gamma_{rt},
$$

$$
e_{rt}=\bar G_{rt}+[\Delta_{rt}]_+-\alpha_{rt}-\beta_{rt}.
$$

当 \(\Delta_{rt}=0\) 时，上式逐项恢复附件基准，且满足区域--小时能量守恒；因此可在不改变附件储能轨迹的前提下评价调度的边际效果。

### 4.4.3 目标函数与完整模型

运行成本、碳排放和新能源利用率定义为

$$
C=\sum_{r,t}(c_{rt}e_{rt}-s_{rt}\bar V_{rt}),\qquad
E=\sum_{r,t}e_{rt}\mathrm{CI}_{rt},
$$

$$
\eta=\frac{\sum_{r,t}(u_{rt}+\bar R_{rt}^{ch}+\bar V_{rt})}{\sum_{r,t}A_{rt}}.
$$

由此得到问题二主模型：

$$
\begin{aligned}
\min_x\quad & E\\
\text{s.t.}\quad
&\sum_{k\in K_i}x_{ik}=1,\ x_{ik}\in\{0,1\}, &&\forall i,\\
&n_{o_i r}\le q_i,\quad s=a_i, &&i\in I_H,\\
&s+d_i\le\min(f_i,2406), &&i\in I_M\cup I_L,\\
&U_{rt}^{GPU}\le G_r,\quad B_{rt}+P_{rt}^{AI}\le P_r^{IT},\quad P_{rt}^{F}\le P_r^F, &&\forall r,t,\\
&u_{rt},h_{rt},e_{rt}\ge0,\quad C\le C^0,\quad \eta\ge\eta^0.
\end{aligned}
$$

实时任务的延迟敏感性由“到达即开工”和 SLA 硬约束体现；批量和训练任务的等待时间由完成时限约束，并在结果中报告。因而本模型保证实时服务和弹性任务截止期，但不把弹性任务平均等待时间误称为已被最小化的目标。

## 4.5 求解方法与验证

全量问题包含 50 000 项任务和逐时容量、分段能源结算耦合，直接枚举全部候选不可行。本文先按时间顺序构造容量可行初始安排，再对批量推理和 AI 训练任务保留至多 8 个低碳候选，进行至多 10 轮正反向局部改进；每次接受移动均重新检查容量、能源非负、成本守护和新能源守护。实时推理任务保持初始即时开工安排。

为核对近似算法的逻辑，选取 0--23 小时窗口内 6 项具有迁移和移时空间的真实任务，每项保留 3 个候选，共枚举 \(3^6=729\) 种组合。其中 566 种满足容量与能源守护条件，窗口最优组合相对窗口基准减少 \(47.75\ \mathrm{tCO_2}\) 碳排，并降低约 \(4.53\) 万元成本。另由全部任务的源区域即时运行轨迹重构 `Baseline_AI_IT_Load_MW`，最大绝对误差为 \(3.33\times10^{-7}\) MW，验证了任务--负荷映射与附件基准的一致性。

对 ε 情景，不再沿用单任务贪心。以严格主方案 \((C^*,\eta^*)\) 为比较锚点，采用随机化大邻域搜索（LNS）：每轮随机移除一组弹性任务，并从兼顾低碳、低成本、高新能源和早开工的候选池中重建；仅将满足该情景全部约束的完整方案写入可行解云和非支配档案。成本--碳组采用 \(C\le(1+\epsilon_C)C^*\)、\(\eta\ge\eta^0\)，取 \(\epsilon_C=0,3\%,8\%,12\%\)；新能源--碳组采用 \(C\le C^0\)、\(\eta\ge\eta^*-\epsilon_\eta\)，取 \(\epsilon_\eta=0,1.0,2.5,3.8\) 个百分点。

## 4.6 结果与分析

### 4.6.1 综合效益

表 4-1 表明，最终碳感知方案的运行成本为 16.0403 亿元，较官方参考降低 1.9776 亿元（10.98%）；碳排放为 186.3002 万 \(\mathrm{tCO_2}\)，降低 18.2365 万 \(\mathrm{tCO_2}\)（8.92%）；新能源利用率由 32.8464% 提升至 36.6743%，提高 3.828 个百分点。故主方案在给定的成本与新能源守护条件下，同时实现了减碳、降成本和提高新能源消纳。

**表 4-1 三种方案的综合指标比较**

| 方案 | 运行成本（亿元） | 碳排放（万 tCO2） | 新能源利用率 | 相对参考成本变化 | 相对参考碳排变化 |
|---|---:|---:|---:|---:|---:|
| 官方源区域即时运行参考 | 18.0179 | 204.5367 | 32.8464% | 0 | 0 |
| 容量可行起点 | 17.4347 | 199.5286 | 33.9299% | -0.5831 亿元 | -5.0081 万 tCO2 |
| 碳感知调度方案 | 16.0403 | 186.3002 | 36.6743% | -1.9776 亿元 | -18.2365 万 tCO2 |

> 【插入图 4-1】`06_figures/q2_epsilon_revised_20260808/q2_scheme_comparison.png`

图 4-1 从三个指标验证表 4-1 的结论：蓝色方案在成本和碳排上均低于参考方案，且新能源利用率更高。因此，减碳并非由转移成本或压低新能源利用率换取。

### 4.6.2 调度方案与服务表现

最终方案共迁移 23 838 项任务，占全部任务的 47.676%。实时推理任务均在到达时刻开工，平均和最大网络时延均为 5 ms；批量推理和 AI 训练任务分别有 64.71% 和 78.63% 发生迁移。三类任务均满足网络 SLA 和最迟完成时限。

**表 4-2 按任务类型汇总的调度方案**

| 任务类型 | 任务数 | 迁移任务数 | 迁移率 | 平均等待（h） | 最大等待（h） | 平均时延（ms） | 平均时延/SLA |
|---|---:|---:|---:|---:|---:|---:|---:|
| 实时推理 | 16 724 | 0 | 0.00% | 0 | 0 | 5.000 | 0.2500 |
| 批量推理 | 16 717 | 10 817 | 64.71% | 22.566 | 300 | 32.792 | 0.4099 |
| AI 训练 | 16 559 | 13 021 | 78.63% | 23.621 | 300 | 37.536 | 0.2502 |

表 4-2 也给出该方案的适用边界：批量推理和训练任务虽然均在截止期前完成，但平均等待分别达到 22.566 h 和 23.621 h。该等待是碳优先策略在题设允许完成窗口内移时的结果，不能解释为弹性任务服务质量提升；若实际业务对等待更敏感，应在后续策略中增加分类型等待上限或等待惩罚。

### 4.6.3 区域贡献与可行性

六个区域均实现减排，其中 RegionD 减排最大，为 76 556.06 \(\mathrm{tCO_2}\)；其后依次为 RegionC（25 049.95）、RegionA（24 734.25）、RegionB（23 738.93）、RegionF（22 975.84）和 RegionE（9 310.36）\(\mathrm{tCO_2}\)。这表明减排来自跨区域重分配与逐时清洁能源条件的共同作用，而非单一区域承担。

> 【插入图 4-2】`06_figures/q2_epsilon_revised_20260808/q2_region_carbon_reduction.png`

对最终方案进行任务唯一安排、即时开工、最早开工、完成时限、网络 SLA、GPU/IT/设施容量、固定 `GridCharge`、能源非负、能量守恒、成本守护和新能源守护共 13 项检验，结果全部通过。GPU、IT 与设施功率残差的绝对值不超过 \(4.3\times10^{-7}\) MW；最大能量平衡残差为 \(2\times10^{-4}\) MW，均属附件小数精度和浮点计算误差范围。因此，所给调度在附件数据口径下可执行。

### 4.6.4 任务调度与低碳能源的时空匹配机制

为解释减排的形成过程，定义区域--时段设施负荷变化为

$$
\Delta P_{r,t}^{fac}=P_{r,t}^{fac}-\bar P_{r,t}^{fac}.
$$

图 4-3 给出了全结算时域 \(t=0,\ldots,2405\) 内六个区域的 \(\Delta P_{r,t}^{fac}\) 热图。红色表示该区域在该时段承接更多任务，蓝色表示释放任务。可见，各区域并非静态地“迁入”或“迁出”，而是在逐时容量、时延和能源条件共同作用下发生交替的负荷再分布；其中 RegionD 的深蓝变化最为显著，与其最大区域减排贡献相吻合。

> 【插入图 4-3】`06_figures/q2_mechanism/q2_facility_load_delta_heatmap.png`

进一步选取 RegionD 设施负荷变化绝对值累计最大的连续 72 小时窗口 \(t=362\)--433 作为典型样本。图 4-4 上图比较基准与调度后设施负荷，下图同步给出可用新能源出力和碳强度。该窗口内，调度后负荷多数时段低于基准负荷，但在约 \(t=395\)--398 的低碳、高新能源时段出现局部承接；这说明调度不等价于单向外迁，而是利用移时和迁移在不同能源条件下调整负荷。部分低碳时段仍释放负荷，表明实际安排还同时受容量、网络 SLA 和其他区域状态约束，不能将减排简单归因于单一碳强度阈值。

> 【插入图 4-4】`06_figures/q2_mechanism/q2_regiond_typical_window.png`

图 4-5 给出任务源区域到执行区域的迁移矩阵。最显著的迁移方向为 RegionD \(\rightarrow\) RegionE（2 206 项），随后为 RegionD \(\rightarrow\) RegionF（1 628 项）及 RegionF \(\rightarrow\) RegionE（1 451 项）。该矩阵与热图共同说明，减排不是只靠某一区域负荷压缩，而是通过跨区域、跨时段的联合重排实现。

> 【插入图 4-5】`06_figures/q2_mechanism/q2_task_migration_matrix.png`

### 4.6.5 ε 情景与模型评价

在扩展 ε 范围内，6 个非零情景共得到 26 条完整可行重建方案，每个情景有 3--5 条。图 4-6 中灰点为这些可行方案，蓝/绿点为相应指标下的非支配解。可行方案相对严格方案均表现为成本上升且碳排上升，或新能源利用率下降且碳排上升，因而被严格方案支配；故成本--碳--新能源三指标下的近似非支配前沿为单点。这说明“前沿为单点”并非 LNS 只生成一个方案，而是当前候选池和搜索预算内，严格方案对已发现的可行替代方案同时占优。

> 【插入图 4-6】`06_figures/q2/q2_alns_epsilon_frontiers.png`

上述结论是有限候选、有限迭代 LNS 的可复现近似结果，不构成完整候选空间的全局 Pareto 最优证明。更重要的是，成本、碳排和新能源利用率在本数据上呈较强同向改善，故三者未形成明显冲突。为形成具有业务意义的权衡，后续应构建“服务--碳”前沿：对批量推理和训练任务分别设置等待上限或等待惩罚，再考察减少等待所引起的碳排与成本变化。

## 4.7 图表、代码与结果来源

| 论文内容 | 直接数据/结果来源 | 生成代码 |
|---|---|---|
| 任务、区域、网络、电力和功率映射输入 | 官方附件五份 Excel：`GPU_information.xlsx`、`workload_trace.xlsx`、`network_latency.xlsx`、`region_time_data.xlsx`、`power_mapping.xlsx` | `05_code/run_q2_data_audit.py`、`05_code/q2_carbon_scheduler.py` |
| 小样本枚举验证与任务--负荷映射误差 | `07_tables/q2_small_exact/` 及其审计输出 | `05_code/run_q2_small_exact_validation.py` |
| 全量 50 000 任务调度清单 | `05_data_processed/q2_full_heuristic/q2_full_heuristic_schedule.csv` | `05_code/run_q2_full_carbon_heuristic.py` |
| 表 4-1、图 4-1 | `07_tables/q2_formal_epsilon_revised_20260808/q2_formal_scheme_comparison.csv`；`06_figures/q2_epsilon_revised_20260808/q2_scheme_comparison.png` | `05_code/run_q2_output_report.py --output-tag epsilon_revised_20260808` |
| 表 4-2 | `07_tables/q2_formal_epsilon_revised_20260808/q2_task_type_schedule_summary.csv` | `05_code/run_q2_output_report.py --output-tag epsilon_revised_20260808` |
| 图 4-2与区域减排结论 | `07_tables/q2_formal_epsilon_revised_20260808/q2_region_result_comparison.csv`；`06_figures/q2_epsilon_revised_20260808/q2_region_carbon_reduction.png` | `05_code/run_q2_output_report.py --output-tag epsilon_revised_20260808` |
| 图 4-3 | `07_tables/q2_mechanism/q2_facility_load_delta_region_hour.csv`；`06_figures/q2_mechanism/q2_facility_load_delta_heatmap.png` | `05_code/run_q2_mechanism_visuals.py` |
| 图 4-4 | `07_tables/q2_mechanism/q2_regiond_typical_window.csv`；`06_figures/q2_mechanism/q2_regiond_typical_window.png` | `05_code/run_q2_mechanism_visuals.py` |
| 图 4-5 | `07_tables/q2_mechanism/q2_task_migration_matrix.csv`；`06_figures/q2_mechanism/q2_task_migration_matrix.png` | `05_code/run_q2_mechanism_visuals.py` |
| 13 项可行性检验 | `07_tables/q2_formal_epsilon_revised_20260808/q2_formal_constraint_audit.csv` | `05_code/run_q2_output_report.py --output-tag epsilon_revised_20260808` |
| 图 4-6、可行解云与非支配档案 | `07_tables/q2_formal/q2_lns_feasible_solution_cloud.csv`、`q2_alns_epsilon_frontiers.csv`、`q2_alns_nondominated_archive.csv`；`06_figures/q2/q2_alns_epsilon_frontiers.png` | `05_code/run_q2_epsilon_alns_frontier.py` |
| 区域--小时能量台账 | `05_data_processed/q2_formal_epsilon_revised_20260808/q2_region_hour_energy_ledger.csv` | `05_code/run_q2_output_report.py --output-tag epsilon_revised_20260808` |
| 一键复现顺序与产物清单 | `09_audit/q2_formal_execution_report.md`、`09_audit/q2_formal_artifact_manifest_epsilon_revised_20260808.json` | `05_code/run_all.py --question q2` |

## 4.8 结论的证据对应

| 可写入论文的结论 | 公式或分析依据 | 图表证据 | 代码/数据证据 |
|---|---|---|---|
| 主方案在守护条件下同时降低成本与碳排，并提高新能源利用率 | 式（负荷映射、边际结算与主模型） | 表 4-1、图 4-1 | 全量调度表、方案比较表 |
| 方案满足任务、时延、容量和能源约束 | 候选可行性与容量、结算约束 | 13 项审计表 | `run_q2_output_report.py` |
| 减排由多区域协同形成 | 区域--小时负荷与结算汇总 | 图 4-2、区域比较表 | 区域小时能量台账 |
| 减排来自任务迁移、移时与低碳能源条件的协同 | 设施负荷变化定义与边际结算 | 图 4-3、图 4-4、图 4-5 | `run_q2_mechanism_visuals.py` |
| ε 前沿为单点并不等于只生成一条方案 | LNS 成组破坏--重建和非支配判定 | 图 4-6、可行解云 | `run_q2_epsilon_alns_frontier.py` |
| 弹性任务等待是当前碳优先方案的限制 | 等待时间为结果评价指标而非主目标 | 表 4-2 | 全量调度表、任务类型汇总表 |
