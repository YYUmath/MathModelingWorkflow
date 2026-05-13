# 优化模型公式总稿

项目：`WZU2026_A_EV_Battery`

生成日期：2026-05-07

定位：本文件是正式求解代码 `05_code/optimized_solver.py` 对应的模型公式总稿，用于保证论文正文、代码实现和结果表格之间的公式一致性。本文件不替代运行结果，不编造题面未给参数。

依据：

- `03_notes/problem_constraints.md`
- `03_notes/evidence_map.md`
- `03_notes/optimized_candidate_routes.md`
- `05_code/optimized_solver.py`
- `09_audit/optimized_code_run_report.md`
- `11_references/GB36980_key_clauses.md`
- `11_references/source_notes.md`

---

## 1. 模型边界

1. 研究对象为纯电动乘用车电池容量配置与政策适配。
2. 主情景按普通车型计算 GB 36980.1--2025 的电耗限值，不擅自触发 1.03 或 1.20 修正。
3. `CM` 为整车整备质量，用于 ECL 分段函数；`M_max` 为最大设计总质量，用于标准适用边界。当前题面未给 `M_max`，因此不能用 `CM <= 3500 kg` 替代标准适用性判断。
4. `E_cert` 为法规认证口径电耗；`E_use,s` 为用户场景电耗。合规判断只用 `E_cert`，续航计算只用 `E_use,s`。
5. `x_b`、`eta`、`rho_s`、轻量化技术包减重均为情景或待校准参数，不是题面事实。

---

## 2. 符号表

| 符号 | 含义 | 单位 | 来源或状态 |
|---|---|---:|---|
| `x` | 电池容量 | kWh | 决策变量 |
| `x_b` | 基础状态基准电池容量 | kWh | 情景参数，取 55/60/65 |
| `CM` | 整车整备质量 | kg | 模型变量 |
| `CM_b` | 基础整备质量 | kg | 题面给出，1800 |
| `M_max` | 最大设计总质量 | kg | 标准适用边界，题面未给 |
| `L` | 轻量化减重 | kg | 技术组合情景 |
| `ECL(CM)` | 普通车型基础电耗限值 | kWh/100 km | GB 36980.1--2025 |
| `E_lim(CM)` | 修正后的法规电耗限值 | kWh/100 km | 模型变量 |
| `E_cert` | 法规认证口径电耗 | kWh/100 km | 模型变量 |
| `E_use,s` | 场景 `s` 用户电耗 | kWh/100 km | 模型变量 |
| `R_s` | 场景 `s` 续航 | km | 模型变量 |
| `D_s` | 场景 `s` 续航需求 | km | 城市 350，长途 600 |
| `eta` | 可用电量比例 | 无量纲 | 情景参数 |
| `rho_s` | 场景电耗修正系数 | 无量纲 | 情景参数 |
| `alpha` | 容量增重系数 | kg/kWh | 题面范围 5--7 |
| `gamma` | 每 100 kg 增重电耗增加量 | kWh/100 km | 题面范围 0.5--0.7 |
| `c_b` | 电池单位成本 | 元/kWh | 题面约 800 |
| `c_L` | 轻量化单位成本 | 元/kg | 题面约 50 |
| `m_E` | 合规裕度 | kWh/100 km | 模型输出 |
| `tau` | 法规限值变化情景系数 | 无量纲 | 敏感性参数 |

---

## 3. 法规 ECL 模型

普通车型基础限值：

```text
ECL(CM) =
  10.1,                              CM <= 1090
  0.00556 * (CM - 1780) + 13.92,     1090 < CM <= 2710
  19.1,                              CM > 2710
```

按 GB 36980.1--2025 要求，计算结果四舍五入至小数点后一位。

车型修正：

```text
E_lim(CM) = round_1(tau * k_2 * round_1(k_1 * ECL(CM)))
```

其中：

- `k_1=1` 表示普通车型；若不满足 6.1 普通车型条件，则取 1.03。
- `k_2=1` 表示未触发高性能/运动/越野修正；满足 6.3 条件时取 1.20。
- 当前求解代码默认 `k_1=1, k_2=1, tau=1`。
- `tau` 只用于灵敏度分析，不代表实际法规变化。

---

## 4. 容量--整备质量模型

题面给出基础整备质量：

```text
CM_b = 1800 kg
```

基础车重视为已含未知基准电池包，因此采用相对容量变化模型：

```text
CM(x,L) = CM_b + alpha * (x - x_b) - L
```

说明：

- `alpha` 主情景取 6 kg/kWh，灵敏度取 5、6、7。
- `x_b` 取 55、60、65 kWh 三个情景。
- `L` 由轻量化组合给出。

---

## 5. 法规认证电耗模型

主情景将题面基础电耗作为认证口径基准：

```text
E_cert,b = 12.0 kWh/100 km
```

认证电耗：

```text
E_cert(x,L) = E_cert,b + gamma * [CM(x,L) - CM_b] / 100
```

说明：

- `gamma` 主情景取 0.6，灵敏度取 0.5、0.6、0.7。
- 该模型只表示题面给出的质量--电耗线性关系，不包含风阻、轮胎、热管理等细分机理。

---

## 6. 用户场景续航模型

用户场景电耗：

```text
E_use,s(x,L) = rho_s * E_cert(x,L)
```

场景参数：

```text
rho_city = 1.00
rho_long = 1.15
```

可用电量：

```text
Q_use(x) = eta * x
```

主情景：

```text
eta = 0.90
```

续航：

```text
R_s(x,L) = 100 * eta * x / E_use,s(x,L)
```

续航需求：

```text
D_city = 350 km
D_long = 600 km
```

续航约束：

```text
R_s(x,L) >= D_s
```

---

## 7. 合规裕度模型

绝对合规裕度：

```text
m_E(x,L) = E_lim(CM(x,L)) - E_cert(x,L)
```

合规判定：

```text
m_E(x,L) >= 0
```

注意：

- 轻量化对合规裕度的影响不一定单调，因为轻量化既降低 `E_cert`，也可能降低 `E_lim(CM)`。
- 电池容量增加对合规裕度的影响也不预设单调，由计算结果判断。

---

## 8. 成本模型

总直接成本：

```text
C_total(x,L) = c_b * x + c_L * L
```

增量成本：

```text
C_inc(x,L) = c_b * (x - x_b) + c_L * L
```

主情景：

```text
c_b = 800 元/kWh
c_L = 50 元/kg
```

正式比较中优先使用 `C_total`；相对基础车变化时可使用 `C_inc`。

---

## 9. 轻量化组合模型

题面仅给出综合减重范围 100--200 kg，未给 CTP、CTB、CTC、全铝车身单项贡献。为避免编造单项技术减重，正式求解器采用包级情景：

| 技术包情景 | 包含技术 | 情景减重 |
|---|---|---:|
| 无轻量化 | 无 | 0 kg |
| 中等轻量化组合 | CTP、CTB | 100 kg |
| 较强轻量化组合 | CTP、CTB、CTC | 150 kg |
| 强轻量化组合 | CTP、CTB、CTC、全铝车身 | 200 kg |

组合变量：

```text
z_p in {0,1}
sum_p z_p = 1
L = sum_p z_p * L_p
```

组合约束：

```text
L in {0,100,150,200}
```

说明：

- 上述技术包减重仅用于情景比较，不得写成题面事实。
- 若后续获得真实技术数据，应替换该情景表。

---

## 10. 容量区间模型

对每个 `x_b`、轻量化组合 `L`、场景 `s`，定义可行集：

```text
X_s(x_b,L) = {x | R_s(x,L) >= D_s, m_E(x,L) >= 0}
```

容量搜索边界：

```text
40 <= x <= 130
```

搜索步长：

```text
Delta x = 1 kWh
```

输出：

```text
x_min,s = min X_s
x_max,s = max X_s
```

对应表格：

- `07_tables/capacity_intervals.csv`
- `07_tables/optimized_all_designs.csv`

---

## 11. 兼顾城市和长途的组合优化模型

单场景约束用于分别回答城市和长途需求；兼顾配置要求同时满足两场景：

```text
R_city(x,L) >= 350
R_long(x,L) >= 600
m_E(x,L) >= 0
```

成本最小化：

```text
min C_total(x,L)
```

求解方式：

- 枚举 `x_b in {55,60,65}`；
- 枚举容量网格；
- 枚举轻量化组合；
- 删除不可行方案；
- 在可行方案中选取 `C_total` 最小者。

对应表格：

- `07_tables/best_combined_by_xb.csv`
- `07_tables/combined_designs.csv`

---

## 12. Pareto 前沿模型

对兼顾城市和长途的可行方案，使用三类指标筛选非支配解：

```text
minimize C_total
maximize min(R_city - 350, R_long - 600)
maximize m_E
```

若某方案在成本不高、续航裕度不低、合规裕度不低的前提下至少一项严格更优，则支配另一方案。未被支配的方案构成 Pareto 前沿。

对应输出：

- `07_tables/pareto_front_xb60.csv`
- `06_figures/pareto_cost_compliance.png`

说明：

- Pareto 前沿不产生唯一最优解，只提供权衡候选。
- 论文中不得把 Pareto 前沿某点写成无条件最优。

---

## 13. 灵敏度分析模型

单因素扰动参数：

```text
alpha in {5,6,7}
gamma in {0.5,0.6,0.7}
eta in {0.85,0.90,0.95}
rho_city in {0.95,1.00,1.05}
rho_long in {1.05,1.15,1.25}
c_b in {700,800,900}
c_L in {40,50,60}
tau in {0.90,0.95,1.00,1.05}
```

对每组扰动重新求兼顾城市和长途的成本最低方案，记录：

```text
best_capacity
best_combo
best_cost
cost_delta_from_base
capacity_delta_from_base
feasible
```

对应输出：

- `07_tables/sensitivity_analysis.csv`
- `06_figures/sensitivity_cost_tornado.png`

---

## 14. 鲁棒性抽样模型

随机种子：

```text
20260507
```

抽样次数：

```text
300
```

抽样范围：

```text
alpha ~ U(5,7)
gamma ~ U(0.5,0.7)
eta ~ U(0.85,0.95)
rho_city ~ U(0.95,1.05)
rho_long ~ U(1.05,1.25)
c_b ~ U(700,900)
c_L ~ U(40,60)
tau ~ U(0.90,1.05)
x_b 从 {55,60,65} 中抽取
```

每次抽样求解兼顾城市和长途的成本最低可行方案。

对应输出：

- `07_tables/robustness_samples.csv`
- `07_tables/robustness_summary.csv`
- `06_figures/robustness_best_capacity_hist.png`

---

## 15. 第四问政策适配指标

政策资格指示变量：

```text
I_policy = 1, if m_E >= 0
I_policy = 0, if m_E < 0
```

产业建议应由以下指标支撑：

| 指标 | 含义 | 输出来源 |
|---|---|---|
| `m_E` | 合规裕度 | `combined_designs.csv`、`best_combined_by_xb.csv` |
| `C_total` | 总直接成本 | `best_combined_by_xb.csv` |
| `R_s-D_s` | 续航冗余 | `combined_designs.csv` |
| Pareto 前沿 | 成本与合规裕度权衡 | `pareto_front_xb60.csv` |
| 灵敏度结果 | 参数变化影响 | `sensitivity_analysis.csv` |
| 鲁棒性结果 | 情景扰动下可行性 | `robustness_summary.csv` |

---

## 16. 代码与表格接口

| 模型环节 | 代码函数/位置 | 输出字段 |
|---|---|---|
| ECL 限值 | `ecl_limit` | `ecl` |
| 整备质量 | `curb_mass` | `cm_kg` |
| 认证电耗 | `certified_consumption` | `e_cert` |
| 用户场景电耗 | `user_consumption` | `e_use` |
| 续航 | `driving_range` | `range_km` |
| 合规裕度 | `compliance_margin` | `compliance_margin` |
| 成本 | `total_cost`、`incremental_cost` | `total_cost`、`incremental_cost` |
| 容量区间 | `find_capacity_interval` | `x_min`、`x_max` |
| Pareto | `non_dominated` | `pareto_front_xb60.csv` |
| 灵敏度 | `sensitivity_analysis` | `sensitivity_analysis.csv` |
| 鲁棒性 | `robustness_sampling` | `robustness_samples.csv` |

---

## 17. 使用限制

1. 本公式总稿与代码一致，但所有情景参数仍需人工审核。
2. 若正式论文调整 `eta`、`rho_s`、轻量化技术包情景或容量边界，必须同步修改 `optimized_solver.py` 和本文件。
3. 本模型当前不包含真实车型认证数据，不应做真实市场车型排名。
4. 第四问产业建议必须结合 `source_notes.md` 中政策证据与本模型输出，不能只依据单张图或单个情景结果。
