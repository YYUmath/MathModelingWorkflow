# 优化后项目最终有效性审查

项目：`WZU2026_A_EV_Battery`

审查日期：2026-05-07

审查对象：

1. `03_notes/problem_constraints.md`
2. `03_notes/evidence_map.md`
3. `03_notes/final_optimized_route.md`
4. `04_models/optimized_model_formula_version.md`
5. `05_code/optimized_solver.py`
6. `06_figures/`
7. `07_tables/`
8. `08_paper/optimized_paper_outline.md`
9. `11_references/source_notes.md`

审查定位：本文件是进入正式论文写作前的最终有效性审查。当前模型、代码和结果可以作为论文写作基础，但所有数值结论仍必须限定在情景参数下，不得写成真实车型或产业普遍事实。

---

## 1. 总体判断

| 项目 | 判断 |
|---|---|
| 是否可进入论文写作 | 可以，有条件进入 |
| 主风险等级 | 中低 |
| 最高优先级风险 | 车型分类与情景参数仍需人工确认 |
| 代码状态 | 已重新运行，主流程成功 |
| 图表状态 | 由 `optimized_solver.py` 生成 |
| 表格状态 | 由 `optimized_solver.py` 生成 |
| 是否发现明显编造真实车型数据 | 未发现 |
| 是否可直接写最终数值结论 | 不可直接写无条件结论，只能写情景结论 |

最高优先级问题：

1. 题面未给 `M_max`、座椅排数、驱动型式、PMR、TMR、加速时间等车型分类字段，当前默认普通车型，不触发 1.03 或 1.20 修正；论文中必须写明这是主情景假设。
2. `x_b=55,60,65`、`eta=0.90`、`rho_city=1.00`、`rho_long=1.15`、轻量化技术包 0/100/150/200 kg 均为情景参数，不能写成题面给定或真实车型数据。
3. 第四问目前只有证据链和提纲接口，正式论文建议必须由 `best_combined_by_xb.csv`、`pareto_front_xb60.csv`、`sensitivity_analysis.csv`、`robustness_summary.csv` 和 `source_notes.md` 共同推出。

---

## 2. 逐项审查结论

| 编号 | 审查要求 | 结论 | 证据位置 | 需要人工判断 |
|---|---|---|---|---|
| 1 | 是否完整回答四问 | 基本完整 | `final_optimized_route.md` 第 3 节；`optimized_paper_outline.md` 第 13 节 | 需要人工把第四问建议写成审慎表述 |
| 2 | 是否遗漏题目背景约束 | 未发现核心遗漏 | `problem_constraints.md` 第 2--6 节；`optimized_model_formula_version.md` 第 1 节 | 需确认题面是否还有未录入附件或格式要求 |
| 3 | 是否正确使用 GB 36980.1--2025 | 公式使用正确 | `GB36980_key_clauses.md` 第 5--7 节；`optimized_solver.py` `ecl_base`、`ecl_limit` | 需确认车型是否适用普通车型分支 |
| 4 | 是否正确处理 M1、非全轮驱动、非高性能特例 | 边界说明正确，代码未自动判别 | `optimized_model_formula_version.md` 第 1、3 节；`optimized_solver.py` 默认因子为 1 | 必须人工确认车辆类别和修正因子 |
| 5 | 是否正确处理基础车重和基础电耗口径 | 处理方式合理但属于假设 | `optimized_model_formula_version.md` 第 4、5 节 | 需确认基础电耗是否可视为法规认证口径 |
| 6 | `x_b` 未知是否做情景分析 | 已做 | `XB_VALUES=[55,60,65]`；`best_combined_by_xb.csv` | 无，但论文必须标注情景 |
| 7 | 多目标优化是否可计算 | 可计算 | `non_dominated`、`best_combined_design`；`pareto_front_xb60.csv` | 需说明是网格枚举 + 非支配筛选，不是连续解析最优 |
| 8 | 轻量化技术包是否是离散组合 | 是 | `build_tech_combos`；`combined_designs.csv` | 已改为 0/100/150/200 kg 包级情景，仍需说明不是题面事实 |
| 9 | 参数敏感性是否支撑第三问 | 基本支撑 | `sensitivity_analysis.csv`、`robustness_summary.csv` | 需按表格结果写影响方向 |
| 10 | 第四问产业建议是否由模型结果推出 | 具备接口，尚需正式写作落实 | `optimized_paper_outline.md` 第 6.6、8.5、10 节 | 必须人工选择建议措辞 |
| 11 | 代码是否可运行 | 可运行 | 已运行 `python 04_projects/WZU2026_A_EV_Battery/05_code/optimized_solver.py` | 无 |
| 12 | 图表是否由代码生成 | 是 | `create_figures`；`06_figures/` 文件已生成 | 建议人工检查图中文字和论文排版适配 |
| 13 | 是否存在编造数据、编造文献、夸大结论 | 未发现明显编造；有情景参数 | `source_notes.md`、`evidence_map.md` 均标注证据边界 | 论文正文不得把情景结果写成事实 |
| 14 | 是否需要人工判断 | 需要 | 车型分类、情景参数、产业建议、图表取舍 | 是 |

---

## 3. 问题适配性审查

### 3.1 第 1 问：政策合规性判定

当前模型用 `ECL(CM)`、`CM(x,L)`、`E_cert(x,L)` 和 `m_E=E_lim-E_cert` 建立合规判定链，能够回答“容量、重量、电耗限值、轻量化影响”之间的关系。

有效部分：

- `ECL(CM)` 使用 GB 36980.1--2025 普通车型分段函数。
- `CM` 使用整备质量，未误写为最大设计总质量。
- 合规判断使用法规认证电耗 `E_cert`，没有用用户场景电耗替代认证口径。

风险：

- 代码默认普通车型修正因子为 1，即不触发 1.03 或 1.20；若样车实际为全轮驱动、三排及以上、高性能、运动型或越野车型，需要重新设置修正因子或补充分类函数。
- 题面未给 `M_max`，当前只能按题目“纯电动乘用车”主线建立模型，不能严格证明样车完全落入标准适用范围。

结论：第 1 问可回答，但论文必须说明车型分类边界。

### 3.2 第 2 问：城市通勤、长途出行和中型 SUV 容量区间

当前模型将城市通勤 `D_city=350 km` 与长途出行 `D_long=600 km` 分别建模，并在组合优化中要求二者同时满足。中型 SUV 的基础车重 `1800 kg` 使用相对容量模型：

```text
CM = CM_b + alpha(x - x_b) - L
```

该处理正确避免了把基准电池包重复计入整备质量。

有效部分：

- 基础车重被视为已含未知基准电池包。
- `x_b` 未编造唯一值，而是取 55、60、65 kWh 情景。
- 输出了 `capacity_intervals.csv`、`best_combined_by_xb.csv` 和 `combined_designs.csv`。

风险：

- 基础电耗 `12.0 kWh/100 km` 被作为认证口径基准，这是当前主情景假设；若题面没有明确测试口径，论文不能写成已核验的 GB/T 18386.1 测试值。
- 容量搜索范围 `40--130 kWh` 和步长 `1 kWh` 是求解器设置，不是题面边界。

结论：第 2 问可回答，适合用“容量可行区间 + 代表性成本最低配置 + 情景边界”的方式呈现。

### 3.3 第 3 问：参数影响分析

当前敏感性分析覆盖：

```text
alpha, gamma, eta, rho_city, rho_long, battery_cost, lightweight_cost, ecl_tau
```

鲁棒性抽样覆盖：

```text
alpha, gamma, eta, rho_city, rho_long, battery_cost, lightweight_cost, ecl_tau, x_b
```

这能支撑第三问要求的能量密度、轻量化减重幅度、电池单价、轻量化成本系数、电耗限值变化影响。

有效部分：

- `alpha` 对应电池容量引起的增重，可解释能量密度变化。
- `gamma` 对应质量变化引起的电耗变化。
- `battery_cost` 和 `lightweight_cost` 对应成本参数。
- `ecl_tau` 用于模拟标准收紧或放松情景。
- `robustness_summary.csv` 给出抽样可行率和最优容量分布摘要。

风险：

- 当前 `ecl_tau` 已扩展到 0.90、0.95、1.00、1.05；若最优结果仍没有变化，说明当前情景中法规约束可能不是最紧约束。论文应如实写“在当前参数范围内影响不明显”，不能强行写“标准变化影响最大”。
- 敏感性是单因素分析，不能解释参数交互；鲁棒性抽样可补充但不是因果分解。

结论：第 3 问可回答，但正式写作必须逐项读取 `sensitivity_analysis.csv` 后再写影响方向。

### 3.4 第 4 问：政策影响与产业建议

当前项目已经建立第 4 问证据链：

```text
政策要求 source_notes.md S2/S4/S5
+ 合规裕度 m_E
+ 成本 C_total
+ 容量和续航裕度
+ Pareto 前沿
+ 灵敏度和鲁棒性结果
-> 企业与政府建议
```

有效部分：

- 政策背景来源清楚，未把检索入口当作文献。
- 论文提纲明确要求第 4 问建议同时依赖政策资料和模型输出。
- Pareto、敏感性和鲁棒性结果可以支撑“成本压力、合规风险、技术组合权衡”等建议。

风险：

- 目前尚未写正式产业建议正文，因此还不能审查具体措辞是否过度。
- 不得写“某技术必然最优”“某类车型必然淘汰”等无条件判断。
- 不能把市场监管总局新闻解读中的背景性表述替代 GB 标准条款。

结论：第 4 问具备可写基础，但需要人工把模型结果转化为谨慎建议。

---

## 4. 数学模型有效性审查

### 4.1 法规 ECL 模型

代码实现：

```text
ecl_base(cm):
  CM <= 1090: 10.1
  1090 < CM <= 2710: 0.00556(CM-1780)+13.92
  CM > 2710: 19.1
```

该公式与 `GB36980_key_clauses.md` 第 5 节一致。代码采用 `ROUND_HALF_UP` 保留一位小数，符合条款摘录中的圆整要求。

修正因子：

```text
E_lim = round_1(tau * round_1(performance_factor * round_1(other_factor * ECL)))
```

默认 `other_factor=1`、`performance_factor=1`、`tau=1`，表示普通车型主情景。该处理没有误用 1.03 或 1.20，但也没有自动判别车型属性。

审查结论：公式正确，分类输入不足需人工确认。

### 4.2 容量--整备质量模型

公式：

```text
CM(x,L)=CM_b+alpha(x-x_b)-L
```

该公式正确处理“基础车重 1800 kg 已含未知基准电池包”的问题。若改用 `CM_b+alpha*x-L` 会重复计算基准电池质量；当前未出现该错误。

审查结论：自洽。

### 4.3 质量--电耗模型

公式：

```text
E_cert=E_cert,b+gamma(CM-CM_b)/100
```

该模型与题面“每增重 100 kg，百公里电耗上升 0.5--0.7 kWh”一致。它是线性近似模型，不包含风阻、滚阻、热管理、轮胎等因素。

审查结论：可作为题面驱动的简化模型，不能解释全部真实能耗。

### 4.4 可用电量--续航模型

公式：

```text
E_use,s=rho_s E_cert
R_s=100 eta x / E_use,s
```

该模型将法规认证电耗和用户场景电耗分离，避免了用同一电耗同时做合规和用户续航的口径混淆。

审查结论：逻辑自洽；`eta`、`rho_s` 需标注为情景参数。

### 4.5 成本与优化模型

成本：

```text
C_total=c_b x+c_L L
C_inc=c_b(x-x_b)+c_L L
```

优化：

- 对容量网格枚举；
- 对轻量化离散组合枚举；
- 筛选城市、长途、合规三类约束；
- 在可行集内按 `C_total` 选成本最低方案；
- 对可行方案做非支配筛选形成 Pareto 前沿。

审查结论：可计算、可复现，但属于网格枚举近似，不是连续解析优化。

---

## 5. 代码与复现性审查

### 5.1 运行验证

已执行：

```bash
python 04_projects/WZU2026_A_EV_Battery/05_code/optimized_solver.py
```

运行结果：

```text
Optimized solver completed. Report written to:
D:\MathModelingWorkflow\04_projects\WZU2026_A_EV_Battery\09_audit\optimized_code_run_report.md
```

结论：主流程可运行。

### 5.2 输出表格

已生成：

1. `07_tables/optimized_all_designs.csv`
2. `07_tables/capacity_intervals.csv`
3. `07_tables/combined_designs.csv`
4. `07_tables/best_combined_by_xb.csv`
5. `07_tables/pareto_front_xb60.csv`
6. `07_tables/sensitivity_analysis.csv`
7. `07_tables/robustness_samples.csv`
8. `07_tables/robustness_summary.csv`

结论：表格由代码生成，支持复现。

### 5.3 输出图表

已生成：

1. `06_figures/ecl_curve.png`
2. `06_figures/capacity_interval_summary.png`
3. `06_figures/pareto_cost_compliance.png`
4. `06_figures/sensitivity_cost_tornado.png`
5. `06_figures/robustness_best_capacity_hist.png`

结论：图表由代码生成。建议正式论文前人工检查中文题注、坐标说明和图表清晰度。

### 5.4 可复现性风险

| 风险 | 等级 | 说明 | 建议 |
|---|---|---|---|
| 情景参数未校准 | 中 | `eta`、`rho_s`、轻量化技术包减重不是题面事实 | 正文标注情景，模型评价中说明 |
| 图 2 只展示 `xb=60` 下部分组合的最低容量 | 低 | 表格完整，图只是示意 | 图题改为“代表性容量需求”或补充说明 |
| `C_total` 与 `C_inc` 两类成本可能混用 | 低 | 代码都输出，但主优化用 `C_total` | 正文说明优化目标采用总直接成本 |
| 车型分类未自动判别 | 中 | 缺少 M1、驱动型式、性能参数 | 正文列为人工边界或补充输入 |

---

## 6. 证据与文献审查

### 6.1 可用证据

可用于论文依据：

- `GB36980_key_clauses.md`：ECL 分段函数、1.03/1.20 修正、适用范围、申报字段。
- `source_notes.md` S2：2026--2027 减免车辆购置税技术要求公告。
- `source_notes.md` S4：购置税减免政策时间窗口和额度。
- `source_notes.md` S5：标准背景解读，只能作为背景，不替代标准正文。
- `problem_constraints.md`：题面给定工程参数和四问边界。

### 6.2 不应使用的资料

不得作为论文证据：

- Google Scholar、百度学术、中国知网入口；
- Codex 官方入口、Codex Skills、AGENTS.md；
- 工信部栏目页；
- 未核验真实竞品参数；
- CTP/CTB/CTC/全铝车身单项真实减重；当前只使用包级情景。

### 6.3 编造和夸大风险

未发现项目文件中直接编造真实车型数据或伪造文献。但存在以下容易在论文阶段被写错的点：

1. 把 `x_b=55/60/65` 写成真实基准容量。
2. 把 `eta=0.90`、`rho_long=1.15` 写成实测规律。
3. 把 CTP、CTB、CTC、全铝车身的情景减重写成行业事实。
4. 把当前 Pareto 候选方案写成唯一最优。
5. 把 `ecl_tau` 灵敏度写成真实法规变化。

---

## 7. 问题清单与修改建议

| ID | 问题 | 严重程度 | 位置 | 修改建议 |
|---|---|---|---|---|
| V1 | 车型分类没有自动判别，只是默认普通车型 | 中 | `optimized_solver.py` 参数配置与 `EvalParams` | 论文中明确主情景为普通车型；若获得数据，再补 M1、座椅排数、驱动型式、PMR/TMR 判别 |
| V2 | `M_max` 未知，无法严格验证标准适用范围 | 中 | `problem_constraints.md`、`optimized_model_formula_version.md` | 正文写“按题目纯电动乘用车主线建模，`M_max` 未给，适用性需申报资料确认” |
| V3 | 基础电耗 12.0 的法规测试口径未完全核验 | 中 | `optimized_model_formula_version.md` 第 5 节 | 写成“主情景视为认证口径基准”，不要写成已核验 CLTC 认证值 |
| V4 | 轻量化技术包减重是情景设定 | 低 | `LIGHTWEIGHT_PACKAGES`、`combined_designs.csv` | 已改为 0/100/150/200 kg 包级情景；正文仍需标注“情景假设” |
| V5 | 第四问建议尚未形成正文，无法审查措辞 | 中 | `optimized_paper_outline.md` 第 6.6、8.5、10 节 | 写论文时用“模型结果--政策证据--建议”三列表，不写过度判断 |
| V6 | 图 2 展示范围偏窄 | 低 | `capacity_interval_summary.png` | 图题改为代表性情景，或正式作图时补充 `x_b=55/60/65` 分组 |
| V7 | `ecl_tau` 灵敏度当前结果不改变最优方案 | 低 | `sensitivity_analysis.csv` | 第三问如实写“当前参数下法规限值变化未成为主导约束” |

---

## 8. 论文写作前人工判断清单

正式写作前建议人工确认：

1. 样车是否明确属于 M1 类纯电动乘用车。
2. 样车最大设计总质量 `M_max` 是否不超过 3500 kg；若超过，是否按 2025 年第 24 号公告参照 3500 kg 乘用车限值。
3. 样车是否为三排以下座椅。
4. 样车是否为全轮驱动；若是，需要触发 1.03 分支。
5. 样车是否满足高性能、运动型或越野 1.20 修正条件。
6. 基础电耗 12.0 是否可写为法规测试口径；若不能，只能写情景基准。
7. `eta`、`rho_city`、`rho_long` 是否采用当前情景值，是否需要改为区间。
8. 轻量化技术包 0/100/150/200 kg 是否保留为当前情景设定。
9. 第四问建议是否都能从表格和政策资料中找到支撑。
10. 是否需要生成 AI 使用记录，放入 `10_ai_usage/`。

---

## 9. 最终审查结论

优化后项目已经形成较完整的建模链：

```text
GB 36980.1--2025 ECL
-> 容量--整备质量
-> 法规认证电耗
-> 用户场景续航
-> 合规裕度
-> 成本与轻量化组合
-> Pareto、敏感性、鲁棒性
-> 产业建议证据链
```

该链条能够覆盖四问，并且代码可运行、图表和表格可复现。当前方案没有发现明显公式错用、数据编造或文献伪造问题。

但本方案仍不是“无条件最终结论”。进入论文写作时必须保留以下边界：

1. 主结果是情景结果，不是真实车型认证结论。
2. 普通车型分支需要人工确认。
3. 未知参数不能写成题面事实。
4. 第四问建议必须由模型输出和政策资料共同支撑。

综合判断：可以进入正式论文正文写作阶段，但需按本审查文件的人工判断清单逐项控制结论边界。
