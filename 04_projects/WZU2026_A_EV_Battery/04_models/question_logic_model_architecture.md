# 四问递进模型架构重构稿

项目：`WZU2026_A_EV_Battery`

生成日期：2026-05-07

## 1. 重构原因

原论文中多目标规划主要落在第 2 问，容易造成第 1 问“建立多目标优化模型”的题面要求没有被正面承接。重构后，多目标规划不再是第 2 问的附属模块，而是第 1 问建立的统一政策合规--容量配置决策模型；第 2 问只是将该统一模型实例化到城市通勤、长途出行和中型 SUV 样车。

## 2. 四问内在逻辑

```text
第 1 问：建立政策合规性判定 + 多目标容量规划总模型
  -> 输出 E_lim、E_cert、m_E、三目标指标、可行候选集
第 2 问：把第 1 问总模型用于城市/长途和中型 SUV
  -> 输出容量区间、最低成本配置、Pareto 候选
第 3 问：基于第 2 问求解器扰动技术和成本参数
  -> 输出轻量化容量增益、敏感性、鲁棒性
第 4 问：把第 1--3 问模型结果映射为产业影响和政策建议
  -> 输出车企策略、政策建议和证据链
```

## 3. 统一多目标规划模型

决策变量为电池容量 `x` 与轻量化包 `L`。在第 1 问中先建立统一三目标：

```text
min f_1(x,L) = C_total(x,L)
max f_2(x,L) = Range_margin(x,L)
max f_3(x,L) = m_E(x,L)
```

其中：

```text
C_total = c_b x + c_L L
Range_margin = R_s - D_s       # 单场景
Range_margin = min(R_city-350, R_long-600)  # 两场景统一配置
m_E = E_lim(CM) - E_cert
```

约束为：

```text
E_cert(x,L) <= E_lim(CM(x,L))
R_city(x,L) >= 350     # 用于城市或统一配置
R_long(x,L) >= 600     # 用于长途或统一配置
x in [40,130]
L in {0,100,150,200}
普通车型参考情景：k_1=1, k_2=1
```

实现方式为硬约束筛选 + 非支配筛选：先满足政策合规和续航，再用最低成本给代表方案，用 Pareto 前沿展示续航裕度和合规裕度的替代方案。这避免主观设置三目标权重。

## 4. 代码接口

| 问题 | 代码函数 | 主要输出 |
|---|---|---|
| 第 1 问 | `solve_q1` | `question_logic_q1_designs.csv`、`question_logic_q1_representative.csv`、`question_logic_q1_q2_objectives.csv` |
| 第 2 问 | `solve_q2` | `question_logic_q2_capacity_intervals.csv`、`question_logic_q2_best_by_xb.csv`、`question_logic_q2_pareto_xb60.csv` |
| 第 3 问 | `solve_q3` | `question_logic_q3_lightweight_gain.csv`、`question_logic_q3_sensitivity.csv`、`question_logic_q3_robustness_summary.csv` |
| 第 4 问 | `solve_q4` | `question_logic_q4_policy_evidence.csv`、`question_logic_q4_enterprise_strategy.csv` |

## 5. 图像接口

| 图像 | 支撑问题 | 作用 |
|---|---|---|
| `question_logic_q1_compliance_ecl.png` | 第 1 问 | 展示 ECL 限值和代表方案认证电耗 |
| `question_logic_q1_q2_pareto.png` | 第 1--2 问 | 展示三目标 Pareto 候选 |
| `question_logic_q2_capacity_bounds.png` | 第 2 问 | 展示城市/长途容量下界 |
| `question_logic_q3_lightweight_gain.png` | 第 3 问 | 展示轻量化容量增益 |
| `question_logic_q3_sensitivity_tornado.png` | 第 3 问 | 展示参数成本影响强度 |
| `question_logic_q3_robustness_capacity.png` | 第 3 问 | 展示鲁棒性抽样容量分布 |
| `question_logic_q4_evidence_chain.png` | 第 4 问 | 展示建议均有模型证据链 |

## 6. 使用边界

1. `x_b`、`eta`、`rho_city`、`rho_long` 是情景参数，不是题面事实。
2. 轻量化为包级情景，不拆分单项技术真实减重。
3. 普通车型分支是主情景；若获得座椅排数、驱动型式、PMR、TMR、加速时间等字段，应重新判定修正系数。
4. `x=130 kWh` 是搜索上界，不是工程物理上界。
