# WZU2026_A_EV_Battery 项目交接文件

生成日期：2026-05-07

定位：本文件用于把当前对话已完成的资料读取、建模、代码、论文写作、题目覆盖审查和模型章节重构状态交接给新的 Codex 对话。不要把本文件作为论文正文；它只是项目状态说明。

---

## 1. 当前项目目标

项目目录：

`04_projects/WZU2026_A_EV_Battery/`

题目：

新能源汽车电池容量优化与政策适配研究。

总体目标：

围绕 2026--2027 年新能源汽车车辆购置税减免技术要求与 GB 36980.1--2025 纯电动乘用车能耗限值，建立可复现的数学建模方案，回答题目四问：

1. 建立纯电动乘用车电池容量政策合规性判定模型；
2. 面向城市通勤和长途出行情景，确定最优电池容量和中型 SUV 样车合规容量区间；
3. 分析电池能量密度、轻量化减重、成本、电耗限值等参数变化对最优解的影响；
4. 结合模型结果，分析标准对产业影响，并提出车企容量设计建议和政府政策优化建议。

当前定位：

已完成模型设计、正式求解代码、结果表格和图像、论文正文草稿、题目要求一致性审查，以及模型建立章节规范化重构。当前不应继续改模型或重跑代码，下一步应进入论文格式化、图表排版、语言润色和最终审查。

---

## 2. 已完成的工作

1. 读取并遵守仓库 `AGENTS.md` 和 `.agents/skills` 工作流要求。
2. 完成官方题目 PDF 文本抽取与题目要求核对。
3. 完成资料完整性检查，确认题面、GB 36980.1--2025、本地政策资料、格式文件可读。
4. 整理题面参数、证据映射、资料索引和待确认问题。
5. 批判性审查 baseline 模型，修正关键口径问题：
   - 区分 `CM` 与 `M_max`；
   - 区分 `E_cert` 与 `E_use,s`；
   - 不把 `x_b`、`eta`、`rho_s` 写成题面事实；
   - 不拆分 CTP/CTB/CTC/全铝车身单项真实减重。
6. 设计三条候选路线，并最终采用：

```text
路线 B 工程解释增强路线为主线
+ 路线 A 容量区间为稳健骨架
+ 路线 C Pareto/epsilon 约束为权衡展示
```

7. 完成最小可行性验证脚本 `feasibility_check.py`。
8. 完成正式求解脚本 `optimized_solver.py`。
9. 生成容量区间、组合比较、Pareto、灵敏度、鲁棒性等结果表格。
10. 生成 ECL 曲线、容量区间、Pareto、灵敏度和鲁棒性图像。
11. 完成运行报告、最终有效性审查和题目要求一致性审查。
12. 撰写中文论文正文草稿 `main_paper_draft.md`。
13. 按题目覆盖审查结果，对论文草稿做题目回应补强：
   - 增加三目标多目标优化实现说明；
   - 增加第 1 问合规判定代表结果；
   - 增加完整合规容量区间表；
   - 增加轻量化减重--容量增益表；
   - 增加参数影响--车企决策含义表；
   - 增加产业影响分析、分层容量策略表和政策建议证据映射表；
   - 将已有五张图以正式图号和题注嵌入正文。
14. 根据用户反馈，将第 5 章“模型建立”重构为四个小问对应模型：
   - 模型一：政策合规性判定模型；
   - 模型二：城市/长途场景容量优化模型；
   - 模型三：轻量化容量增益与参数影响模型；
   - 模型四：政策适配与产业建议模型。
15. 建立 AI 使用记录，记录论文写作和模型章节重构过程。

---

## 3. 已修改或创建的文件

### 3.1 论文文件

1. `08_paper/optimized_paper_outline.md`
   - 已有完整论文提纲。
2. `08_paper/main_paper_draft.md`
   - 当前主要论文正文草稿；
   - 已完成题目回应补强；
   - 第 5 章已按四个模型规范化重构。

### 3.2 模型与路线文件

1. `03_notes/final_optimized_route.md`
2. `03_notes/optimized_candidate_routes.md`
3. `04_models/model_formula_version.md`
4. `04_models/optimized_model_formula_version.md`

### 3.3 代码文件

1. `05_code/feasibility_check.py`
2. `05_code/optimized_solver.py`

### 3.4 图像输出

目录：

`06_figures/`

当前主要图像：

1. `ecl_curve.png`
2. `capacity_interval_summary.png`
3. `pareto_cost_compliance.png`
4. `sensitivity_cost_tornado.png`
5. `robustness_best_capacity_hist.png`

### 3.5 表格输出

目录：

`07_tables/`

当前主要表格：

1. `optimized_all_designs.csv`
2. `capacity_intervals.csv`
3. `combined_designs.csv`
4. `best_combined_by_xb.csv`
5. `pareto_front_xb60.csv`
6. `sensitivity_analysis.csv`
7. `robustness_samples.csv`
8. `robustness_summary.csv`

### 3.6 审计文件

目录：

`09_audit/`

重要文件：

1. `source_integrity_check.md`
2. `source_access_report.md`
3. `baseline_model_critique.md`
4. `feasibility_check_report.md`
5. `optimized_code_run_report.md`
6. `final_optimized_validity_audit.md`
7. `question_requirement_audit.md`
8. `session_handoff.md`

### 3.7 AI 使用记录

1. `10_ai_usage/AI工具使用详情.md`

---

## 4. 当前最重要的结论

1. 当前模型链条已经闭合：

```text
GB 36980.1--2025 ECL
-> 容量--整备质量
-> 法规认证电耗
-> 用户场景续航
-> 合规裕度
-> 成本与轻量化组合
-> Pareto、灵敏度、鲁棒性
-> 产业建议证据链
```

2. 论文当前不是只有草稿框架，已经具备正式论文主体内容，但仍需排版、润色和终审。
3. 第 5 章已按四个模型规范化：
   - 模型一回答第 1 问；
   - 模型二回答第 2 问；
   - 模型三回答第 3 问；
   - 模型四回答第 4 问。
4. 当前主情景采用普通 M1 类纯电动乘用车参考情景，不触发 1.03 或 1.20 修正；该处理是题面信息不足下的情景假设。
5. `CM` 与 `M_max` 已区分：`CM` 用于 ECL 分段函数，`M_max` 是标准适用边界；题面未给 `M_max`，不能用 `CM<=3500 kg` 替代。
6. `E_cert` 与 `E_use,s` 已区分：合规判断用法规认证口径电耗，用户续航用场景电耗。
7. 基础车重 `1800 kg` 已按“含未知基准电池包”处理，采用相对容量模型：

```text
CM = CM_b + alpha(x - x_b) - L
```

8. `x_b` 未编造唯一值，采用 `55/60/65 kWh` 三情景。
9. 轻量化只采用包级情景 `0/100/150/200 kg`，不写成单项技术实测减重。
10. 主情景下，三个 `x_b` 情景的最低成本代表方案均为 `100 kg` 综合轻量化包：
    - `x_b=55 kWh`：容量 `100 kWh`，总直接成本 `85000 元`；
    - `x_b=60 kWh`：容量 `98 kWh`，总直接成本 `83400 元`；
    - `x_b=65 kWh`：容量 `96 kWh`，总直接成本 `81800 元`。
11. 当前结果表明，长途出行 600 km 是主要容量约束；城市通勤 350 km 相对容易满足。
12. 灵敏度分析显示，`eta`、`rho_long`、电池单价、轻量化成本等对容量和成本影响较明显；`ecl_tau` 在当前设置范围内未改变最低成本方案。
13. 鲁棒性抽样 300 次均找到可行方案，平均最优容量约 `97.18 kWh`，但最优容量分布较宽，不能写成唯一无条件容量。

---

## 5. 尚未完成的任务

1. 尚未进行最终语言润色。
2. 尚未按竞赛格式规范完成排版。
3. 尚未检查图像是否需要中文坐标、统一字号、统一题注格式。
4. 尚未将 Markdown 正文转成最终提交格式，例如 Word/PDF。
5. 尚未完成最终论文终审。
6. 尚未最终核对参考文献格式。
7. 尚未核对论文封面、摘要页、页码、附录和提交要求。
8. 尚未将大表格整理为附录或电子附件清单。
9. 尚未人工确认是否需要更换、压缩或重画图 2，因为图 2 当前为代表性情景图。
10. 尚未做最终 AI 使用披露格式适配；已有记录在 `10_ai_usage/AI工具使用详情.md`，但需根据比赛要求调整。

---

## 6. 下一步应该做什么

建议下一步不要再改模型、不要重跑代码，按以下顺序推进：

1. 读取 `08_paper/main_paper_draft.md`，整体检查论文结构和小问回答是否顺畅。
2. 对第 5 章模型建立进行人工审阅，确认四个模型是否足够规范、是否有重复或过长问题。
3. 检查第 7--9 章结果分析与模型章节是否衔接自然。
4. 检查五张图在 Markdown 中是否能正常显示；若不能，改成适合最终提交格式的图片插入方式。
5. 做语言润色，重点压缩过长段落，保持数学建模论文风格。
6. 按竞赛格式规范整理标题、摘要、关键词、表格编号、图题、参考文献和附录。
7. 做最终有效性审查：
   - 四问是否都有明确结论；
   - 每个结论是否有公式、表格、图或政策资料支撑；
   - 情景参数是否仍被标注为情景；
   - 是否存在把模型结果写成真实车型认证结论的问题。
8. 根据比赛要求处理 AI 使用披露。

---

## 7. 需要重点读取哪些文件

新对话应优先读取：

1. `09_audit/session_handoff.md`
2. `08_paper/main_paper_draft.md`
3. `09_audit/question_requirement_audit.md`
4. `09_audit/final_optimized_validity_audit.md`
5. `09_audit/optimized_code_run_report.md`
6. `04_models/optimized_model_formula_version.md`
7. `03_notes/final_optimized_route.md`
8. `00_problem/00_problem.pdf`
9. `07_tables/best_combined_by_xb.csv`
10. `07_tables/capacity_intervals.csv`
11. `07_tables/pareto_front_xb60.csv`
12. `07_tables/sensitivity_analysis.csv`
13. `07_tables/robustness_summary.csv`
14. `11_references/GB36980_key_clauses.md`
15. `11_references/source_notes.md`
16. `10_ai_usage/AI工具使用详情.md`

如要做格式排版，还应读取：

1. `00_problem/format/WZUMCM_format_cover.doc`
2. `00_problem/rules/WZU_competition_notice_2026.pdf`

---

## 8. 不要读取哪些无关文件

除非用户明确要求，新对话不需要读取：

1. 根目录无关优秀论文原文；
2. `00_raw_papers/` 中与本题无关的论文；
3. `02_knowledge_base/` 中与本题无关的知识卡；
4. Google Scholar、百度学术、中国知网入口；
5. 当前赛题讨论、答案、论坛、GitHub 解题仓库、CSDN、知乎、小红书、贴吧、社交平台内容；
6. 未核验真实竞品车型数据；
7. Codex 官方入口、Codex Skills、AGENTS.md 作为论文证据；
8. 工信部栏目页作为直接证据；
9. 与本项目无关的其它 `04_projects/` 项目。

---

## 9. 当前风险、不确定性和低置信度问题

### 9.1 高优先级风险

1. 车型分类缺失：题面未给座椅排数、驱动型式、高性能/运动/越野判定字段，因此当前普通车型分支只是主情景假设。
2. `M_max` 未给：无法严格验证标准适用范围，只能按题目“纯电动乘用车”主线建模。
3. 基础电耗 `12.0 kWh/100 km` 的法规测试口径未完全核验，当前作为认证口径主情景基准。
4. 当前论文是情景结果，不是真实车型认证结论，后续润色时必须保留边界声明。

### 9.2 中优先级风险

1. `x_b=55/60/65 kWh` 是情景参数，不是题面事实。
2. `eta=0.90`、`rho_city=1.00`、`rho_long=1.15` 是情景参数，缺少实测校准。
3. 轻量化包 `0/100/150/200 kg` 是包级情景，不是 CTP、CTB、CTC、全铝车身单项真实减重。
4. 成本模型只包含电池容量成本和轻量化直接成本，不包含研发、制造、供应链、规模效应等固定或间接成本。
5. 当前能耗模型只采用题面质量--电耗线性近似，不包含风阻、滚阻、热管理、温度、驾驶行为等因素。
6. 图像当前为英文坐标，最终论文可能需要中文化或统一图表风格。

### 9.3 低置信度或需谨慎表述的问题

1. 第 4 问关于市场竞争格局和用户购车选择的内容主要是模型结果支持下的定性分析，不能写成真实市场预测。
2. `ecl_tau` 敏感性未改变最优方案，应如实写“当前情景下未成为主导约束”，不能强行写标准变化影响最大。
3. Pareto 前沿不是唯一最优证明，只能作为权衡候选。
4. 轻量化组合名称中出现 CTP/CTB/CTC/全铝车身，但其减重是包级情景，不是单项技术实测数据。
5. 鲁棒性抽样可行率为 1.00 只限于当前参数抽样范围，不代表真实全场景必然可行。

---

## 10. 建议给新 Codex 对话的启动提示词

```text
请接手当前项目：

04_projects/WZU2026_A_EV_Battery/

请先读取：
1. 09_audit/session_handoff.md
2. 08_paper/main_paper_draft.md
3. 09_audit/question_requirement_audit.md
4. 09_audit/final_optimized_validity_audit.md
5. 09_audit/optimized_code_run_report.md
6. 04_models/optimized_model_formula_version.md
7. 07_tables/best_combined_by_xb.csv
8. 07_tables/capacity_intervals.csv
9. 07_tables/pareto_front_xb60.csv
10. 07_tables/sensitivity_analysis.csv
11. 07_tables/robustness_summary.csv
12. 11_references/GB36980_key_clauses.md
13. 11_references/source_notes.md
14. 10_ai_usage/AI工具使用详情.md

当前不要重新设计模型，不要修改代码，不要引入真实车型认证数据，除非发现重大错误并经我确认。

当前任务建议是：对 main_paper_draft.md 做论文格式化、语言润色、图表题注统一和最终有效性审查。

必须遵守：
1. 不把 x_b、eta、rho_city、rho_long 写成题面事实；
2. 不把模型结果写成真实车型认证结论；
3. 不拆分 CTP/CTB/CTC/全铝车身单项真实减重；
4. 不把 Pareto 候选写成唯一最优；
5. 第四问建议必须由模型结果和政策资料共同支撑；
6. 不搜索当前赛题讨论、答案、GitHub 解题仓库、CSDN、知乎、小红书、贴吧或社交平台内容；
7. 如果只做润色，不要改模型公式、代码或结果表格。
```

---

## 11. 交接备注

当前用户明确要求生成交接文件后不要继续推进建模。因此，新对话或下一轮应等待用户明确指令，不应自动继续润色、排版、审查或修改论文。
