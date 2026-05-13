# 新能源汽车电池容量优化与政策适配研究：四问递进重构稿

## 摘要

本文围绕 2026--2027 年新能源汽车车辆购置税减免技术要求和 GB 36980.1--2025 纯电动乘用车能耗限值，研究中型 SUV 电池容量配置、轻量化技术和政策适配问题。本文明确采用“第 1 问先构建政策合规性判定与多目标容量规划统一模型，第 2 问再实例化求城市/长途和 SUV 容量区间”的架构。针对原稿中多目标规划只在第二问出现、第一问承接不足的问题，本文重新按题目四问的内在逻辑建立模型：第一问先构建政策合规性判定与多目标容量规划统一模型；第二问将该模型实例化到城市通勤、长途出行和中型 SUV 样车；第三问在同一求解器基础上分析技术减重、成本和法规参数变化；第四问把模型结果映射为产业影响、车企容量设计建议和政府政策建议。

模型以电池容量 `x` 和轻量化包 `L` 为决策变量，建立 `CM(x,L)`、`E_cert(x,L)`、`E_lim(CM)`、续航 `R_s(x,L)`、合规裕度 `m_E` 和总直接成本 `C_total` 的闭合链条。多目标规划同时考虑成本最小化、续航裕度最大化和合规裕度最大化，采用硬约束筛选和 Pareto 非支配筛选实现，避免主观权重。计算结果表明，在主情景下城市通勤容量下界约为 40--46 kWh，长途 600 km 需求使容量下界提高到约 90--107 kWh；当 `x_b=55/60/65 kWh` 时，兼顾两场景的最低成本代表方案分别为 100、98、96 kWh，均采用 100 kg 综合轻量化包。轻量化 100/150/200 kg 情景相对无轻量化可使长途最低容量降低 7/10/13 kWh。敏感性分析显示，可用电量比例、长途电耗修正和电池单价对容量与成本影响较大；300 次鲁棒性抽样均找到可行方案，但最优容量分布为 78--121 kWh，说明不能给出无条件唯一容量。

关键词：新能源汽车；电池容量；多目标规划；能耗限值；轻量化；政策适配

## 1 问题重述

题目要求在 GB 36980.1--2025 纯电动乘用车能耗限值和 2026--2027 年新能源汽车购置税减免技术要求背景下，研究纯电动乘用车电池容量配置。四个小问不是并列材料堆叠，而是存在递进关系：先建立合规判定和多目标规划模型，再用于城市/长途与 SUV 样车容量区间，随后分析技术和成本参数变化，最后形成产业影响和政策建议。

已知题面参数包括：城市通勤续航需求不低于 350 km，长途出行续航需求不低于 600 km；样车基础整备质量 1800 kg，基础电耗 12.0 kWh/100 km；电池容量增加导致 5--7 kg/kWh 的质量增加；整车每增重 100 kg，百公里电耗上升 0.5--0.7 kWh；CTP/CTC/CTB 电池集成和全铝车身轻量化可实现 100--200 kg 综合减重；电池单价约 800 元/kWh，轻量化单位成本约 50 元/kg。

题面没有给基准电池容量、可用电量比例、城市/长途电耗修正系数、最大设计总质量和真实车型分类字段。因此，本文把 `x_b`、`eta`、`rho_city`、`rho_long` 和轻量化包作为情景参数，不把模型结果写成真实车型认证结论。

## 2 问题分析与任务图

四问任务图如下：

| 小问 | 目标 | 输入 | 输出 | 后续用途 |
|---|---|---|---|---|
| 第 1 问 | 建立合规判定与多目标容量规划统一模型 | 法规限值、容量、质量、电耗、轻量化、成本 | 可行候选集、三目标指标、合规判定 | 第 2 问容量求解的总模型 |
| 第 2 问 | 求城市/长途容量和 SUV 合规容量区间 | 第 1 问模型、两类续航需求、SUV 参数 | 容量区间、最低成本配置、Pareto 候选 | 第 3 问扰动分析基础 |
| 第 3 问 | 分析技术减重、成本和法规参数影响 | 第 2 问求解器、参数扰动网格 | 容量增益、灵敏度、鲁棒性 | 第 4 问研发和政策建议证据 |
| 第 4 问 | 分析产业影响并提出建议 | 前三问结果、政策资料 | 产业影响表、车企策略表、政策建议表 | 论文结论 |

这一路径决定了代码也必须按四问顺序组织，而不是先求一个容量结果再补解释。本文新脚本 `05_code/question_logic_solver.py` 因此设置 `solve_q1`、`solve_q2`、`solve_q3`、`solve_q4` 四个主函数。

## 3 模型假设

第一，样车基础整备质量 1800 kg 已包含未知基准电池包，故容量--整备质量采用相对容量模型。第二，基础电耗 12.0 kWh/100 km 在主情景中作为法规认证口径基准，真实测试口径需后续核验。第三，主情景按普通车型处理，不触发 1.03 或 1.20 修正。第四，轻量化技术只按 0、100、150、200 kg 包级情景处理，不拆分 CTP、CTB、CTC 和全铝车身单项实测贡献。第五，容量搜索范围 40--130 kWh、步长 1 kWh 是数值求解设置，不是题目给定工程边界。

## 4 符号说明

| 符号 | 含义 | 单位或说明 |
|---|---|---|
| `x` | 电池容量 | kWh，决策变量 |
| `x_b` | 基准电池容量情景 | 55/60/65 kWh |
| `L` | 轻量化减重 | kg，0/100/150/200 |
| `CM` | 整车整备质量 | kg |
| `E_cert` | 法规认证口径电耗 | kWh/100 km |
| `E_lim` | GB 36980.1--2025 能耗限值 | kWh/100 km |
| `m_E` | 合规裕度 | `E_lim-E_cert` |
| `R_s` | 场景 `s` 下续航 | km |
| `C_total` | 总直接成本 | 元 |
| `eta` | 可用电量比例 | 情景参数 |
| `rho_s` | 场景电耗修正系数 | 情景参数 |
| `tau` | 法规限值情景系数 | 敏感性参数 |

## 5 模型建立

### 5.1 第 1 问：合规判定与多目标容量规划总模型

第 1 问不只建立合规判定模型，还要求建立多目标优化模型。因此本文在第 1 问先定义统一决策模型，供第 2 问调用。

GB 36980.1--2025 普通车型限值函数为

```text
ECL(CM)=10.1, CM<=1090
ECL(CM)=0.00556(CM-1780)+13.92, 1090<CM<=2710
ECL(CM)=19.1, CM>2710
```

考虑修正系数后写为

```text
E_lim(CM)=round_1(tau*k_2*round_1(k_1*ECL(CM)))
```

主情景 `k_1=k_2=tau=1`。容量--整备质量模型为

```text
CM(x,L)=CM_b+alpha(x-x_b)-L
```

法规认证电耗为

```text
E_cert(x,L)=E_cert,b+gamma[CM(x,L)-CM_b]/100
```

合规裕度和政策资格指标为

```text
m_E(x,L)=E_lim(CM(x,L))-E_cert(x,L)
I_policy=1, if m_E>=0; else 0
```

多目标规划模型为

```text
min f_1(x,L) = C_total(x,L) = c_b x+c_L L
max f_2(x,L) = Range_margin(x,L)
max f_3(x,L) = m_E(x,L)
```

也就是说，成本、续航裕度和合规裕度三个目标在第 1 问已经被定义为统一多目标规划目标；第 2 问只是在城市通勤、长途出行和中型 SUV 样车上调用该模型。

约束包括

```text
E_cert(x,L)<=E_lim(CM(x,L))
R_s(x,L)>=D_s
x in [40,130]
L in {0,100,150,200}
```

其中 `Range_margin` 在单场景中为 `R_s-D_s`，在城市和长途统一配置中为 `min(R_city-350,R_long-600)`。求解时先筛除不满足合规和续航的方案，再用最低成本方案作为代表解，并用 Pareto 非支配方案展示续航裕度和合规裕度更高的候选。这一多目标模型同时服务第 1 问和第 2 问。

![图1 第1问合规限值与代表方案认证电耗](../06_figures/question_logic_q1_compliance_ecl.png)

图 1 对应 `question_logic_q1_compliance_ecl.png`，展示普通车型 ECL 曲线和长途代表方案的认证电耗位置。

### 5.2 第 2 问：城市/长途与 SUV 容量区间模型

第 2 问不是另建孤立模型，而是调用第 1 问多目标模型。用户场景电耗和续航为

```text
E_use,s(x,L)=rho_s E_cert(x,L)
R_s(x,L)=100 eta x/E_use,s(x,L)
```

城市和长途约束为

```text
R_city>=350, R_long>=600
```

对给定 `x_b` 和 `L`，容量可行集为

```text
X_s(x_b,L)={x | R_s>=D_s, m_E>=0}
x_min,s=min X_s, x_max,s=max X_s
```

两场景统一配置取

```text
min C_total(x,L)
s.t. R_city>=350, R_long>=600, m_E>=0
```

输出文件包括 `question_logic_q2_capacity_intervals.csv`、`question_logic_q2_best_by_xb.csv` 和 `question_logic_q2_pareto_xb60.csv`。

![图2 第2问城市与长途容量下界](../06_figures/question_logic_q2_capacity_bounds.png)

### 5.3 第 3 问：技术减重、敏感性和鲁棒性模型

轻量化技术包为

| 技术包 | 减重 | 说明 |
|---|---:|---|
| 无轻量化 | 0 kg | 对照情景 |
| CTP+CTB | 100 kg | 题面综合减重范围下限 |
| CTP+CTB+CTC | 150 kg | 中间强度情景 |
| CTP+CTB+CTC+全铝车身 | 200 kg | 题面综合减重范围上限 |

容量增益定义为

```text
G_x,long(x_b,L)=x_min,long(x_b,0)-x_min,long(x_b,L)
```

单因素敏感性扰动 `alpha`、`gamma`、`eta`、`rho_city`、`rho_long`、`battery_cost`、`lightweight_cost`、`tau`，每次重新调用第 2 问求解器。鲁棒性抽样固定随机种子 20260507，共 300 次。

![图3 第3问轻量化容量增益](../06_figures/question_logic_q3_lightweight_gain.png)

![图4 第3问单因素敏感性 Tornado 图](../06_figures/question_logic_q3_sensitivity_tornado.png)

![图5 第3问鲁棒性容量分布](../06_figures/question_logic_q3_robustness_capacity.png)

### 5.4 第 4 问：产业影响与政策建议证据链模型

第 4 问不新增数值求解，而是建立证据链：

```text
模型结果 -> 产业影响 -> 车企策略或政策建议
```

使用的指标包括合规裕度、容量、成本、续航裕度、Pareto 权衡、轻量化容量增益、灵敏度结果和鲁棒性结果。输出文件为 `question_logic_q4_policy_evidence.csv` 和 `question_logic_q4_enterprise_strategy.csv`。

![图6 第4问政策与产业建议证据链](../06_figures/question_logic_q4_evidence_chain.png)

## 6 模型求解与代码实现

本文使用新脚本：

```bash
python 04_projects/WZU2026_A_EV_Battery/05_code/question_logic_solver.py
```

脚本运行成功，生成 13 个表格和 7 张图像，运行记录见 `09_audit/question_logic_code_run_report.md`。

| 函数 | 对应小问 | 作用 |
|---|---|---|
| `solve_q1` | 第 1 问 | 建立合规判定和多目标规划统一候选集 |
| `solve_q2` | 第 2 问 | 实例化到城市、长途和 SUV 容量区间 |
| `solve_q3` | 第 3 问 | 求技术减重容量增益、敏感性和鲁棒性 |
| `solve_q4` | 第 4 问 | 建立产业影响和政策建议证据链 |

## 7 结果分析

### 7.1 第 1 问结果：合规判定和多目标候选

第 1 问的直接输出包括 `question_logic_q1_designs.csv`、`question_logic_q1_representative.csv` 和 `question_logic_q1_q2_objectives.csv`。其中三目标指标表明确写出：成本最小化对应 `total_cost`，续航最大化对应 `range_margin_km` 或 `min_range_margin_km`，合规裕度最大化对应 `compliance_margin`。

代表方案显示，在普通车型主情景下，城市通勤最低成本代表方案无需轻量化即可满足 350 km 需求；长途出行代表方案均采用 100 kg 轻量化包。`x_b=55/60/65 kWh` 时，长途代表容量分别为 100、98、96 kWh，合规裕度分别为 1.98、1.93、1.98 kWh/100 km。

![图7 第1--2问多目标 Pareto 候选](../06_figures/question_logic_q1_q2_pareto.png)

### 7.2 第 2 问结果：容量区间和最低成本配置

容量区间表 `question_logic_q2_capacity_intervals.csv` 表明：城市通勤最低容量约为 40--46 kWh，长途出行最低容量约为 90--107 kWh。以 `x_b=60 kWh` 为例，无轻量化、100 kg、150 kg、200 kg 轻量化包下，城市最低容量分别为 45、42、41、40 kWh，长途最低容量分别为 105、98、95、92 kWh。

最低成本统一配置见 `question_logic_q2_best_by_xb.csv`：

| `x_b` | 最低成本组合 | 容量 | 总直接成本 | 最小续航裕度 | 合规裕度 |
|---:|---|---:|---:|---:|---:|
| 55 kWh | CTP+CTB 100 kg | 100 kWh | 85000 元 | 1.08 km | 1.98 |
| 60 kWh | CTP+CTB 100 kg | 98 kWh | 83400 元 | 0.69 km | 1.93 |
| 65 kWh | CTP+CTB 100 kg | 96 kWh | 81800 元 | 0.28 km | 1.98 |

这说明第 2 问的“最优容量”应写成情景下的最低成本可行候选，而不是唯一无条件容量。

### 7.3 第 3 问结果：技术减重、敏感性和鲁棒性

`question_logic_q3_lightweight_gain.csv` 显示，100、150、200 kg 轻量化包相对无轻量化分别降低长途最低容量 7、10、13 kWh，在三个 `x_b` 情景中一致。最低成本变化分别约为 -600、-500、-400 元，说明轻量化能降低容量需求，但强轻量化并不必然带来最低成本。

`question_logic_q3_sensitivity.csv` 显示：`eta` 从 0.85 增至 0.95 时，最优容量由 106 kWh 降至 97 kWh，成本从 89800 元降至 77600 元；`rho_long` 从 1.05 增至 1.25 时，最优容量由 93 kWh 增至 103 kWh，成本由 74400 元增至 92400 元；电池单价从 700 增至 900 元/kWh 时，方案由 105 kWh 无轻量化转向 92 kWh 强轻量化包。`tau` 在 0.90--1.05 范围内未改变最低成本方案。

鲁棒性摘要 `question_logic_q3_robustness_summary.csv` 显示，300 次抽样均找到可行方案，可行率为 1.00；最优容量均值为 97.18 kWh，范围为 78--121 kWh，平均最优成本为 83285.41 元。该结果说明模型在当前扰动范围内可行，但容量分布较宽，不能宣称唯一最优容量。

### 7.4 第 4 问结果：产业影响和建议

`question_logic_q4_policy_evidence.csv` 将模型结果映射到建议。研发方向上，长途 600 km 约束把容量需求推高到 90--107 kWh，车企不能只堆容量，而应同时优化电池质量效率、认证电耗和长途能耗。容量选型上，`x_b=55/60/65` 情景最低成本容量分别为 100、98、96 kWh，应给出情景容量带。轻量化策略上，100/150/200 kg 包带来 7/10/13 kWh 容量下降，但需要评估成本折中。政策建议上，应明确法规认证电耗与用户续航口径，完善申报字段和轻量化效果披露。

`question_logic_q4_enterprise_strategy.csv` 给出分层策略：城市通勤车型以城市容量下界为主，不宜追求过高容量；长途车型按 90--107 kWh 长途容量带设计，并结合适度轻量化；成本敏感 SUV 优先最低成本可行方案；合规裕度优先车型可从 Pareto 前沿选择裕度更高的 150/200 kg 轻量化候选。

## 8 模型评价与改进

本文重构后的主要优点是：第一，多目标规划从第 1 问开始建立，避免第 1 问和第 2 问割裂；第二，代码顺序与题目顺序一致，结果表格和图像可追溯；第三，第 3 问直接复用第 2 问求解器，避免敏感性分析和主模型脱节；第四，第 4 问建议均有前 3 问结果支撑。

局限包括：缺少真实车型认证数据；缺少 `M_max` 和车型分类字段；轻量化为包级情景；用户电耗修正和可用电量比例未校准；成本模型未包含研发、制造和规模效应。后续若获得真实车型申报数据，应重新校准 `x_b`、`eta`、`rho_s`，并判断是否触发 1.03 或 1.20 修正。

## 9 参考文献候选

[1] GB 36980.1--2025，电动汽车能量消耗量限值 第 1 部分：乘用车。

[2] 工业和信息化部、财政部、税务总局。关于 2026--2027 年减免车辆购置税新能源汽车产品技术要求的公告，2025 年第 24 号。

[3] 财政部、税务总局、工业和信息化部。关于延续和优化新能源汽车车辆购置税减免政策的公告，2023 年第 10 号。

[4] GB/T 18386.1--2021，电动汽车能量消耗量和续驶里程试验方法 第 1 部分：轻型汽车。

## 附录 A 代码与结果文件

新代码：`04_projects/WZU2026_A_EV_Battery/05_code/question_logic_solver.py`

运行报告：`04_projects/WZU2026_A_EV_Battery/09_audit/question_logic_code_run_report.md`

模型架构：`04_projects/WZU2026_A_EV_Battery/04_models/question_logic_model_architecture.md`

架构审查：`04_projects/WZU2026_A_EV_Battery/09_audit/question_logic_model_architecture_audit.md`

主要表格：`question_logic_q1_representative.csv`、`question_logic_q2_capacity_intervals.csv`、`question_logic_q2_best_by_xb.csv`、`question_logic_q3_sensitivity.csv`、`question_logic_q3_robustness_summary.csv`、`question_logic_q4_policy_evidence.csv`。

主要图像：`question_logic_q1_compliance_ecl.png`、`question_logic_q1_q2_pareto.png`、`question_logic_q2_capacity_bounds.png`、`question_logic_q3_lightweight_gain.png`、`question_logic_q3_sensitivity_tornado.png`、`question_logic_q3_robustness_capacity.png`、`question_logic_q4_evidence_chain.png`。

## 附录 B 边界声明

本文所有数值结果均为题面参数和情景参数下的模型计算结果，不代表真实车型认证结论。若后续获得真实车型参数、官方申报数据或训练论文模板文件，应进一步校准模型并按指定模板调整论文格式。
