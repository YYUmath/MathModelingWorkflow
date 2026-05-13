# WZU2026_A_EV_Battery 交接文件：逐问重新建模阶段

生成日期：2026-05-09  
项目目录：`04_projects/WZU2026_A_EV_Battery/`  
当前阶段：从论文排版/润色阶段回退到“四个小问逐问重新建模”阶段。

---

## 1. 当前项目总体状态

本项目已经完成过一轮完整建模、代码求解、图表输出、论文草稿、模板对齐和论文重写，但最新判断是：四问之间的整体连贯性基本可接受，每个小问内部的模型职责、目标函数、约束和结果接口仍有瑕疵，因此当前不应继续优先排版论文，而应先修正每个小问的数学模型。

当前最重要的最新文件是：

```text
04_models/question_level_remodeling_v2.md
```

该文件是新的逐问重建模型蓝图，尚未同步修改代码和论文。下一轮工作应优先围绕它进行。

---

## 2. 已完成工作概览

### 2.1 资料与题面整理

已完成：

1. 读取题目 PDF 和竞赛相关格式文件。
2. 整理题面显性约束：
   - 城市通勤续航需求不低于 350 km；
   - 长途出行续航需求不低于 600 km；
   - 样车基础整备质量 1800 kg；
   - 基础电耗 12.0 kWh/100 km；
   - 电池容量增加导致 5--7 kg/kWh 增重；
   - 每增重 100 kg，百公里电耗上升 0.5--0.7 kWh；
   - 综合轻量化可实现 100--200 kg 减重；
   - 电池单价约 800 元/kWh；
   - 轻量化单位成本约 50 元/kg。
3. 整理政策与标准资料：
   - GB 36980.1--2025；
   - GB/T 18386.1--2021；
   - 2026--2027 年新能源汽车车辆购置税减免技术要求；
   - 新能源汽车购置税减免政策资料。

关键文件：

```text
03_notes/problem_constraints.md
03_notes/evidence_map.md
11_references/source_notes.md
11_references/GB36980_key_clauses.md
```

### 2.2 第一轮模型与代码

已完成：

1. 建立容量--整备质量--认证电耗--法规限值--续航--成本的初版模型链。
2. 完成正式求解脚本：
   - `05_code/optimized_solver.py`
3. 完成四问顺序重构脚本：
   - `05_code/question_logic_solver.py`
4. 生成结果表格和图像，包括：
   - 合规判定；
   - 城市/长途容量区间；
   - 最低成本代表配置；
   - Pareto 前沿；
   - 轻量化容量增益；
   - 敏感性分析；
   - 鲁棒性抽样；
   - 政策建议证据链。

关键文件：

```text
05_code/optimized_solver.py
05_code/question_logic_solver.py
09_audit/optimized_code_run_report.md
09_audit/question_logic_code_run_report.md
07_tables/
06_figures/
```

### 2.3 论文草稿与模板工作

已完成多版论文草稿：

```text
08_paper/main_paper_draft.md
08_paper/main_paper_draft_question_2_2_completed.md
08_paper/main_paper_rebuilt_question_logic.md
08_paper/main_paper_template_aligned.md
08_paper/main_paper_template_aligned.docx
08_paper/main_paper_c050_style_rewrite.md
```

其中：

1. `main_paper_draft_question_2_2_completed.md` 是题目回应补强版。
2. `main_paper_template_aligned.md` 是按用户提供的空模板重排的版本。
3. `main_paper_template_aligned.docx` 是 Word 底稿。
4. `main_paper_c050_style_rewrite.md` 是参考 `C050.docx` 写法重写的版本，加入了总体流程图和 4 个算法伪代码。

注意：这些论文版本均基于旧模型或中间模型表达。现在既然要逐问重新建模，论文正文需要等模型和代码更新后再同步修改。

---

## 3. 当前最新判断：为什么要重新建模

用户最新判断：

> 四问之间连贯性没有大问题，但每个小问题的建模仍有小瑕疵，需要针对每个问题重新建模。

AI 审查后的判断：

| 小问 | 当前主要瑕疵 | 建议重建方向 |
|---|---|---|
| 第 1 问 | 把多目标优化候选集提前放入第 1 问，导致合规判定模型和容量优化模型边界不清 | 第 1 问只做政策合规性判定与合规可行域 |
| 第 2 问 | “最优容量”准则不够显式，城市单场景、长途单场景和两场景联合方案混杂 | 第 2 问分成单场景容量区间、双场景成本最小方案、Pareto 备选 |
| 第 3 问 | 参数影响主要是扰动表，缺少统一敏感性指标和方案切换解释 | 第 3 问加入归一化敏感性系数、方案切换和鲁棒性摘要 |
| 第 4 问 | 政策建议证据链有雏形，但评价指标偏松散 | 第 4 问构造企业策略评价指标和政策实施风险指标 |

---

## 4. 最新重建模型蓝图

最新蓝图文件：

```text
04_models/question_level_remodeling_v2.md
```

### 4.1 第 1 问：政策合规性判定与合规可行域模型

新定位：

第 1 问不再求城市/长途最优容量，只回答：

1. 给定容量 `x`、轻量化减重 `L` 和车型修正条件，如何判定是否合规；
2. 容量与轻量化如何影响整备质量、认证电耗和能耗限值；
3. 哪些容量--轻量化组合构成合规可行域。

核心输出：

```text
Omega_comp = {(x,L) | m_E(x,L)>=0, x in X, L in L_set}
```

后续代码建议输出：

```text
q1_compliance_domain.csv
```

### 4.2 第 2 问：场景容量区间与双场景容量优化模型

新定位：

第 2 问承接第 1 问的合规可行域，在合规方案中求：

1. 城市场景容量下界；
2. 长途场景容量下界；
3. 同时满足城市和长途需求的最低成本代表方案；
4. 成本、续航裕度、合规裕度的 Pareto 备选集。

建议“最优”准则：

```text
第一层：满足 R_city>=350, R_long>=600, m_E>=0
第二层：最小化 C_total = c_b*x + c_L*L
第三层：若成本相近，比较续航裕度 M_R 和合规裕度 M_E
```

后续代码建议输出：

```text
q2_scenario_capacity_intervals.csv
q2_joint_optimum.csv
```

### 4.3 第 3 问：参数敏感性、方案切换与鲁棒性模型

新定位：

第 3 问不只“改参数重跑”，而要回答：

1. 哪些参数最影响最优容量；
2. 哪些参数最影响总成本；
3. 哪些参数会导致轻量化方案切换；
4. 多参数不确定下结论是否稳定。

新增指标：

```text
S_x(p)：容量归一化敏感性
S_C(p)：成本归一化敏感性
L*(p)：参数 p 下的最优轻量化包
feasible_rate：鲁棒性抽样可行率
```

后续代码建议输出：

```text
q3_normalized_sensitivity.csv
q3_solution_switching.csv
```

### 4.4 第 4 问：政策适配评价与建议生成模型

新定位：

第 4 问用前三问模型结果生成建议，不新增无计算支撑的产业判断。

建议构造指标：

```text
P_C：成本压力
P_R：续航安全
P_E：合规安全
P_T：技术复杂度
R_class：车型分类不确定风险
R_cap：容量结论不稳定风险
R_cost：成本敏感风险
R_policy：法规限值敏感风险
```

后续代码建议输出：

```text
q4_policy_risk_indicators.csv
```

---

## 5. 当前文件版本优先级

如果新对话接手，建议按以下优先级读取：

1. 当前交接文件：

```text
09_audit/session_handoff_2026-05-09_remodeling.md
```

2. 最新逐问建模蓝图：

```text
04_models/question_level_remodeling_v2.md
```

3. 当前旧模型公式总稿：

```text
04_models/optimized_model_formula_version.md
```

4. 当前四问顺序求解代码：

```text
05_code/question_logic_solver.py
```

5. 当前四问写法重写论文：

```text
08_paper/main_paper_c050_style_rewrite.md
```

6. AI 使用记录：

```text
10_ai_usage/AI工具使用详情.md
```

---

## 6. 当前不建议继续做的事

暂时不建议：

1. 继续润色 `main_paper_c050_style_rewrite.md`。
2. 继续把旧稿转 Word 或精排。
3. 继续基于旧结果写最终结论。
4. 直接提交当前论文。

原因：

当前已经确认要逐问重新建模。若继续润色旧稿，后续模型和结果一改，论文还要再次大改，效率不高。

---

## 7. 下一步建议

建议下一步按以下顺序推进：

### Step 1：重构 `question_logic_solver.py`

目标：

让代码结构与 `question_level_remodeling_v2.md` 对齐。

建议函数职责：

```text
solve_q1:
  只生成合规可行域，不加入城市/长途续航约束。

solve_q2:
  从 q1 合规可行域中筛选城市、长途和双场景方案。

solve_q3:
  在 q2 求解器基础上生成归一化敏感性和方案切换表。

solve_q4:
  在 q2/q3 输出基础上生成企业策略评价和政策实施风险指标。
```

### Step 2：重跑代码，生成新表格和图像

建议新增或替换输出：

```text
07_tables/q1_compliance_domain.csv
07_tables/q2_scenario_capacity_intervals.csv
07_tables/q2_joint_optimum.csv
07_tables/q3_normalized_sensitivity.csv
07_tables/q3_solution_switching.csv
07_tables/q4_policy_risk_indicators.csv
```

图像可考虑新增：

```text
06_figures/q1_compliance_domain.png
06_figures/q3_normalized_sensitivity.png
06_figures/q3_solution_switching.png
06_figures/q4_policy_risk_matrix.png
```

### Step 3：更新运行报告和模型审查

建议新增：

```text
09_audit/remodeled_code_run_report.md
09_audit/remodeled_model_interface_audit.md
09_audit/remodeled_validity_audit.md
```

### Step 4：再改论文

等模型和代码结果稳定后，再改：

```text
08_paper/main_paper_c050_style_rewrite.md
```

或另存：

```text
08_paper/main_paper_remodeled_final_draft.md
```

---

## 8. 关键结论边界

无论后续如何重建模型，以下边界不能丢：

1. `x_b=55/60/65 kWh` 是情景参数，不是题面事实。
2. `eta`、`rho_city`、`rho_long` 是情景参数，不是真实认证数据。
3. 轻量化包 0/100/150/200 kg 是包级情景，不代表 CTP、CTB、CTC、全铝车身单项实测减重。
4. 主情景按普通车型处理，不触发 1.03 或 1.20 修正；题面缺少车型分类字段。
5. `CM` 是整备质量，`M_max` 是最大设计总质量；不能用 `CM<=3500 kg` 代替标准适用性判断。
6. 合规判断用法规认证口径电耗 `E_cert`，续航计算用场景电耗 `E_use,s`。
7. 所有容量结论都必须写成当前情景和搜索范围内的结论，不得写成真实车型唯一最优容量。

---

## 9. Git 状态

当前 `git status --short -- 04_projects/WZU2026_A_EV_Battery` 显示：

```text
?? 04_projects/WZU2026_A_EV_Battery/
```

说明整个项目目录在 Git 中仍是未跟踪状态。后续如果要提交，必须先检查全仓库工作树，不要直接 `git add .`，以免把无关文件一起加入。

---

## 10. AI 使用记录

AI 使用记录已持续补充到：

```text
10_ai_usage/AI工具使用详情.md
```

最新记录包括：

1. 论文正文初稿写作；
2. 题目回应补强；
3. 模型建立章节规范化；
4. 模板对齐与 Word 导出；
5. 参考 `C050.docx` 写法重写论文；
6. 四问逐问重新建模蓝图。

后续若继续修改代码、重跑结果、重写论文或进行最终审查，应继续补充该记录。
