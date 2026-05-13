# 最终优化技术路线确认

项目：`WZU2026_A_EV_Battery`

生成日期：2026-05-07

定位：本文件用于正式确认本题最终技术路线，承接 `optimized_candidate_routes.md`、`baseline_model_critique.md`、`optimized_model_formula_version.md` 和 `optimized_solver.py`。本文件不写论文正文，不直接下数值结论。

---

## 1. 最终路线选择

最终采用：

```text
路线 B 工程解释增强路线为主线
+ 路线 A 保守容量区间作为稳健求解骨架
+ 路线 C Pareto/epsilon 约束作为结果展示和权衡分析
```

不采用：

```text
单一 E(x,L) 口径 + 自由加权多目标 + 唯一最优容量
```

原因：

1. 单一电耗口径会混淆法规认证电耗与用户场景电耗。
2. 自由加权多目标权重主观性强，不利于解释。
3. 题面缺少 `x_b`、`eta`、`rho_s`，直接给唯一最优容量会产生伪精确结论。

---

## 2. 总体建模逻辑

最终模型链：

```text
题面参数与法规证据
-> GB 36980.1--2025 ECL(CM) 限值模型
-> 容量-整备质量模型
-> 法规认证电耗模型 E_cert
-> 用户场景电耗模型 E_use,s
-> 城市/长途续航模型 R_s
-> 合规裕度与成本模型
-> 容量区间与轻量化组合比较
-> Pareto 前沿、灵敏度、鲁棒性
-> 政策适配与产业建议证据链
```

核心修正：

1. `CM` 与 `M_max` 分开；
2. `E_cert` 与 `E_use,s` 分开；
3. `x_b`、`eta`、`rho_s` 明确为情景或待校准参数；
4. 轻量化技术采用包级组合情景，不编造单项技术减重；
5. 第四问建议必须由模型输出和政策资料共同支撑。

---

## 3. 四问对应技术路线

### 3.1 第 1 问：政策合规性判定模型

回答目标：

构建纯电动乘用车电池容量政策合规性判定模型，考虑容量、重量、电耗限值和轻量化影响。

采用模型：

1. GB 36980.1--2025 ECL 分段函数；
2. 车型修正条件模型；
3. 容量--整备质量模型；
4. 法规认证电耗模型；
5. 合规裕度模型。

核心公式：

```text
CM = CM_b + alpha(x-x_b) - L
E_cert = E_cert,b + gamma(CM-CM_b)/100
m_E = E_lim(CM) - E_cert
```

判定：

```text
m_E >= 0 表示当前情景下满足电耗限值
```

输出证据：

- `06_figures/ecl_curve.png`
- `07_tables/optimized_all_designs.csv`
- `07_tables/combined_designs.csv`

注意：

- 当前主情景默认普通车型，不触发 1.03 或 1.20 修正。
- 若后续获得座椅排数、驱动型式、PMR、TMR、加速时间等数据，应补充车型分类分支。

### 3.2 第 2 问：城市通勤、长途出行与中型 SUV 容量区间

回答目标：

分别面向城市通勤和长途出行确定容量区间，并以中型 SUV 样车分析合规容量范围和成本最低候选配置。

采用模型：

1. 用户场景电耗模型；
2. 可用电量--续航模型；
3. 单场景容量可行集；
4. 兼顾城市和长途的成本最小化模型；
5. 轻量化组合枚举模型。

核心公式：

```text
E_use,s = rho_s E_cert
R_s = 100 eta x / E_use,s
X_s = {x | R_s >= D_s, m_E >= 0}
```

场景：

```text
D_city = 350 km
D_long = 600 km
x_b in {55,60,65}
```

输出证据：

- `07_tables/capacity_intervals.csv`
- `07_tables/best_combined_by_xb.csv`
- `07_tables/combined_designs.csv`
- `06_figures/capacity_interval_summary.png`

注意：

- 城市和长途先分别求解，再给兼顾两场景的统一配置。
- `x_b` 不是题面事实，必须以情景表述。

### 3.3 第 3 问：参数变化影响分析

回答目标：

分析电池能量密度、轻量化减重幅度、电池单价、轻量化成本系数、电耗限值标准等参数变化对容量、成本和合规性的影响。

采用模型：

1. 单因素灵敏度分析；
2. 法规限值变化情景；
3. 鲁棒性抽样模型。

扰动参数：

```text
alpha, gamma, eta, rho_long, c_b, c_L, tau
```

输出证据：

- `07_tables/sensitivity_analysis.csv`
- `06_figures/sensitivity_cost_tornado.png`
- `07_tables/robustness_summary.csv`
- `07_tables/robustness_samples.csv`
- `06_figures/robustness_best_capacity_hist.png`

注意：

- `tau` 是政策收紧/放松情景，不是真实法规变动。
- 参数影响方向必须以输出表格为准，不能凭直觉写。

### 3.4 第 4 问：政策影响与建议

回答目标：

结合模型计算结果，分析标准对车企、消费者和政策实施的影响，并提出建议。

采用模型：

1. 政策资格指示变量；
2. 合规裕度风险指标；
3. 成本--合规裕度 Pareto 权衡；
4. 敏感性与鲁棒性证据链。

政策资格变量：

```text
I_policy = 1, if m_E >= 0
I_policy = 0, if m_E < 0
```

输出证据：

- `07_tables/best_combined_by_xb.csv`
- `07_tables/pareto_front_xb60.csv`
- `06_figures/pareto_cost_compliance.png`
- `07_tables/sensitivity_analysis.csv`
- `07_tables/robustness_summary.csv`
- `11_references/source_notes.md` S2、S4、S5

注意：

- 政策建议必须同时引用模型结果和政策资料。
- 不写“必然淘汰”“一定最优”等过度结论。

---

## 4. 数据与参数路线

### 4.1 题面直接参数

| 参数 | 取值 |
|---|---:|
| 基础整备质量 `CM_b` | 1800 kg |
| 基础电耗 `E_cert,b` | 12.0 kWh/100 km |
| 容量增重系数 `alpha` | 5--7 kg/kWh |
| 增重电耗系数 `gamma` | 0.5--0.7 kWh/100 km per 100 kg |
| 城市通勤续航需求 | 350 km |
| 长途出行续航需求 | 600 km |
| 电池成本 `c_b` | 800 元/kWh |
| 轻量化成本 `c_L` | 50 元/kg |
| 综合轻量化减重范围 | 100--200 kg |

### 4.2 情景参数

| 参数 | 当前设置 | 说明 |
|---|---:|---|
| `x_b` | 55/60/65 kWh | 基准容量情景 |
| `eta` | 0.90 | 可用电量比例情景 |
| `rho_city` | 1.00，敏感性 0.95/1.00/1.05 | 城市场景电耗修正 |
| `rho_long` | 1.15，敏感性 1.05/1.15/1.25 | 长途场景电耗修正 |
| 无轻量化 | 0 kg | 对照情景 |
| 中等轻量化组合 | 100 kg | CTP+CTB 包级情景 |
| 较强轻量化组合 | 150 kg | CTP+CTB+CTC 包级情景 |
| 强轻量化组合 | 200 kg | CTP+CTB+CTC+全铝车身包级情景 |

这些参数必须在论文中标明为情景设定，不能写成题面给定或真实车型数据。

---

## 5. 代码实现路线

正式求解脚本：

```text
05_code/optimized_solver.py
```

运行命令：

```bash
python 04_projects/WZU2026_A_EV_Battery/05_code/optimized_solver.py
```

主要输出：

| 输出类型 | 路径 |
|---|---|
| 图表 | `06_figures/` |
| 表格 | `07_tables/` |
| 运行报告 | `09_audit/optimized_code_run_report.md` |

核心函数：

| 模型环节 | 函数 |
|---|---|
| 法规限值 | `ecl_limit` |
| 整备质量 | `curb_mass` |
| 认证电耗 | `certified_consumption` |
| 用户场景电耗 | `user_consumption` |
| 续航 | `driving_range` |
| 合规裕度 | `compliance_margin` |
| 成本 | `total_cost`、`incremental_cost` |
| 容量区间 | `find_capacity_interval` |
| Pareto | `non_dominated` |
| 灵敏度 | `sensitivity_analysis` |
| 鲁棒性 | `robustness_sampling` |

---

## 6. 结果输出与论文接口

| 论文用途 | 输出文件 |
|---|---|
| 第 1 问 ECL 与合规性 | `ecl_curve.png`、`optimized_all_designs.csv` |
| 第 2 问容量区间 | `capacity_intervals.csv`、`capacity_interval_summary.png` |
| 第 2 问最优组合 | `best_combined_by_xb.csv`、`combined_designs.csv` |
| Pareto 权衡 | `pareto_front_xb60.csv`、`pareto_cost_compliance.png` |
| 第 3 问灵敏度 | `sensitivity_analysis.csv`、`sensitivity_cost_tornado.png` |
| 第 3 问鲁棒性 | `robustness_summary.csv`、`robustness_samples.csv`、`robustness_best_capacity_hist.png` |
| 第 4 问政策建议 | 以上模型结果 + `source_notes.md` S2/S4/S5 |

---

## 7. 最终路线的优点

1. 贴合题意：四问均有明确模型接口和输出证据。
2. 逻辑自洽：法规认证电耗与用户场景电耗分离。
3. 可复现：所有表格和图表由 `optimized_solver.py` 生成。
4. 可解释：容量、质量、电耗、续航、成本、轻量化之间形成闭合链条。
5. 审慎处理未知参数：`x_b`、`eta`、`rho_s` 和轻量化拆分均作为情景参数。

---

## 8. 最终路线的限制

1. 未使用真实车型认证数据。
2. 未校准 `eta` 和 `rho_s`。
3. 轻量化技术包减重为情景设定，单项技术减重未被拆分。
4. 主情景未触发 1.03 和 1.20 修正，若后续有车型分类数据需补充。
5. 当前成本模型只包含电池容量成本和轻量化直接成本，不包含研发、制造、供应链等固定成本。

---

## 9. 正文写作建议

1. 论文主线按路线 B 展开。
2. 第 2 问结果采用路线 A 的容量区间表述，避免唯一容量伪精确。
3. Pareto 前沿作为补充图，不作为唯一最优证明。
4. 第 3 问必须先读 `sensitivity_analysis.csv`，再写参数影响结论。
5. 第 4 问建议必须引用 `source_notes.md` 中政策资料，并由模型输出支撑。

---

## 10. 后续若修改需同步的文件

若调整参数或路线，应同步更新：

1. `04_models/optimized_model_formula_version.md`
2. `05_code/optimized_solver.py`
3. `09_audit/optimized_code_run_report.md`
4. `08_paper/optimized_paper_outline.md`
