# WZU2026_A_EV_Battery 项目交接文件

交接时间：2026-05-12  
当前阶段：第一问、第二问、第三问已有可运行代码、结果表、图件和分问 Word；第三问已完成最终版重构。下一步建议进入第四问建模与全文整合。

## 1 当前总体状态

项目路径：

`D:\MathModelingWorkflow\04_projects\WZU2026_A_EV_Battery`

当前主线模型为：

1. 第一问：政策合规性判定 + 容量--能量密度--整备质量--电耗限值耦合 + 分场景基础多目标优化。
2. 第二问：在第一问合规候选集基础上，加入用户续航需求、政策合规要求、整车轻量化需求，求城市通勤和长途出行最优容量，并给中型 SUV 合规容量区间。
3. 第三问：以前两问为基准求解器，重点做关键参数敏感性、技术减重--容量增益、能量密度响应和 Monte Carlo 情景鲁棒性。

注意：第三问最终版使用 `q3_final_*` 文件。此前 `q3_clean_*` 文件是历史版本，后续不要作为主版本引用。

## 2 第一问当前可用版本

主代码：

`05_code/q1_clean_solver.py`

运行命令：

```bash
python 04_projects/WZU2026_A_EV_Battery/05_code/q1_clean_solver.py
```

运行报告：

`09_audit/q1_clean_run_report.md`

关键结果：

| 场景 | 推荐容量/kWh | 能量密度/(Wh/kg) | 电池质量/kg | 轻量化水平 | 场景续航/km | 综合合规裕度 |
|---|---:|---:|---:|---|---:|---:|
| 城市通勤 | 43.102 | 179.592 | 240.000 | 集成化+全铝车身减重200 kg | 378.961 | 0.430 |
| 长途出行 | 92.633 | 181.633 | 510.000 | 集成化+全铝车身减重200 kg | 600.318 | 0.601 |

主要输出：

- `07_tables/q1_clean_policy_candidates.csv`
- `07_tables/q1_clean_scenario_candidates.csv`
- `07_tables/q1_clean_recommendations.csv`
- `06_figures/q1_clean_fig1_density_mass_limit.png/.svg`
- `06_figures/q1_clean_fig2_scenario_pareto.png/.svg`
- `06_figures/q1_clean_fig3_recommendation.png/.svg`

## 3 第二问当前可用版本

主代码：

`05_code/q2_clean_solver.py`

Word 导出：

`05_code/export_q2_clean_word.py`

当前 Word：

`08_paper/q2_clean_paper_section_visual_revised.docx`

运行报告：

`09_audit/q2_clean_run_report.md`

关键结果：

| 场景 | 最优容量/kWh | 能量密度/(Wh/kg) | 电池质量/kg | 轻量化水平 | 场景续航/km | 综合得分 |
|---|---:|---:|---:|---|---:|---:|
| 城市通勤 | 43.622 | 193.878 | 225.000 | 集成化+全铝车身减重200 kg | 377.034 | 0.965 |
| 长途出行 | 95.000 | 200.000 | 475.000 | 集成化+全铝车身减重200 kg | 605.941 | 0.957 |

中型 SUV 合规容量区间：

| 区间类型 | 容量下界/kWh | 容量上界/kWh | 说明 |
|---|---:|---:|---|
| policy_only | 40.000 | 130.000 | 仅政策合规 |
| city | 40.000 | 130.000 | 政策合规且满足城市通勤 |
| long | 92.633 | 130.000 | 政策合规且满足长途出行 |
| joint_city_long | 92.633 | 130.000 | 同时满足城市和长途 |

主要输出：

- `07_tables/q2_clean_scenario_candidates.csv`
- `07_tables/q2_clean_optimal_capacities.csv`
- `07_tables/q2_clean_suv_capacity_intervals.csv`
- `07_tables/q2_clean_suv_joint_interval.csv`
- `06_figures/q2_clean_fig1_three_objective_pareto.png/.svg`
- `06_figures/q2_clean_fig2_capacity_feasibility_map.png/.svg`
- `06_figures/q2_clean_fig3_optimum_engineering_profile.png/.svg`

## 4 第三问最终版

第三问最终版已经经过模型建立审查并重写代码和可视化。

模型审查文件：

`09_audit/q3_model_establishment_review.md`

主代码：

`05_code/q3_final_solver.py`

运行命令：

```bash
python 04_projects/WZU2026_A_EV_Battery/05_code/q3_final_solver.py
```

Word 导出脚本：

`05_code/export_q3_clean_word.py`

说明：脚本名仍含 `clean`，但现在读取的是 `q3_final_*` 表格和图件，输出最终版文件。

最终版 Word：

`08_paper/q3_final_paper_section.docx`

最终版 Markdown：

`08_paper/q3_final_paper_section.md`

运行报告：

`09_audit/q3_final_run_report.md`

Word 导出报告：

`09_audit/q3_final_word_export_report.md`

公式转换结果：无公式转换失败。

### 4.1 第三问模型建立逻辑

第三问现在按如下逻辑写：

1. 关键参数选取与扰动参数体系；
2. 技术减重与电池容量增益量化模型；
3. 配置空间与能量密度影响分析模型；
4. 参数敏感性与鲁棒性模型。

前两问模型只作为基准求解器引用：

- 全局求解器：`M_s(theta)`，输出最优容量、成本、容量区间、推荐技术组合和可行性；
- 固定组合求解器：`M_s(theta,z)`，用于比较某一等效轻量化技术组合下的容量区间。

### 4.2 第三问关键结果

基准最优方案：

| 场景 | 最优容量/kWh | 能量密度/(Wh/kg) | 电池质量/kg | 技术组合 | 场景续航/km | 综合得分 |
|---|---:|---:|---:|---|---:|---:|
| 城市通勤 | 43.622 | 193.878 | 225.000 | CTC+全铝 | 377.034 | 0.965 |
| 长途出行 | 95.000 | 200.000 | 475.000 | CTC+全铝 | 605.941 | 0.957 |

技术减重--容量增益：

| 场景 | 组合 | 等效减重/kg | 容量下界/kWh | 下界下降/kWh | 容量收益/(kWh/万元) |
|---|---|---:|---:|---:|---:|
| 城市通勤 | CTP | 100 | 41.837 | 2.735 | 5.469 |
| 城市通勤 | CTB | 125 | 41.112 | 3.459 | 5.535 |
| 城市通勤 | CTC | 150 | 40.500 | 4.071 | 5.429 |
| 城市通勤 | CTC+全铝 | 200 | 40.000 | 4.571 | 4.571 |
| 长途出行 | CTP | 100 | 99.357 | 6.602 | 13.204 |
| 长途出行 | CTB | 125 | 97.653 | 8.306 | 13.290 |
| 长途出行 | CTC | 150 | 95.878 | 10.082 | 13.442 |
| 长途出行 | CTC+全铝 | 200 | 92.633 | 13.327 | 13.327 |

敏感性结论：

- 综合敏感性最高参数：长途场景下电池单价，`aggregate_sensitivity = 0.295`。
- 成本敏感性最高参数：长途场景下电池单价，`cost_sensitivity = 0.884`。
- 容量下界对轻量化减重幅度较敏感，长途场景下 `floor_sensitivity = -0.142`。
- 在当前扰动范围内，技术路线没有发生切换，`switch_flag=False`。
- 当前样车和参数范围下，电耗限值标准系数在 ±5% 情景内未产生明显边界效应。

鲁棒性结果：

| 场景 | 可行率 | 容量均值/kWh | 5%-95% 区间/kWh | 最常见技术组合 | 选择频率 |
|---|---:|---:|---|---|---:|
| 城市通勤 | 1.000 | 43.420 | [42.520, 44.317] | CTC+全铝 | 1.000 |
| 长途出行 | 1.000 | 96.238 | [94.113, 98.041] | CTC+全铝 | 1.000 |

### 4.3 第三问最终版输出清单

表格：

- `07_tables/q3_final_base_optima.csv`
- `07_tables/q3_final_global_intervals.csv`
- `07_tables/q3_final_package_intervals.csv`
- `07_tables/q3_final_technology_gain.csv`
- `07_tables/q3_final_density_effect.csv`
- `07_tables/q3_final_sensitivity.csv`
- `07_tables/q3_final_robustness_samples.csv`
- `07_tables/q3_final_robustness_summary.csv`
- `07_tables/q3_final_decision_mapping.csv`

图件：

- `06_figures/q3_final_fig1_capacity_floor_gain.png/.svg`
- `06_figures/q3_final_fig2_gain_efficiency.png/.svg`
- `06_figures/q3_final_fig3_sensitivity_heatmap.png/.svg`
- `06_figures/q3_final_fig4_density_response.png/.svg`
- `06_figures/q3_final_fig5_robustness.png/.svg`

## 5 重要边界与不要误写的地方

1. CTP、CTB、CTC、CTC+全铝在当前模型中是等效技术组合情景，不是单项真实实测减重。
2. 题面只给综合轻量化可实现 100--200 kg，不能声称某单项技术真实减重为 100 kg 或 150 kg。
3. `x_max=130 kWh` 是搜索边界内上界，不是物理最大容量。
4. Monte Carlo 是情景鲁棒性分析，不是真实市场概率预测。
5. 第三问敏感性中电耗限值标准系数影响为 0，原因是当前基准可行域存在合规裕度；不能写成标准不重要，只能写成当前样车和扰动范围内未成为主导边界。
6. 第三问代码中 `q3_final_*` 是最终版，`q3_clean_*` 是历史版本，后续论文和第四问建议优先引用 `q3_final_*`。

## 6 下一步建议

### 6.1 进入第四问

第四问应基于前三问结果回答：

1. GB 36980.1-2025 标准对车企研发方向的影响；
2. 对市场竞争格局和用户购车选择的影响；
3. 不同车型定位、用户群体、市场竞争环境下的容量设计和选型建议；
4. 政府部门政策优化建议。

第四问不要空泛写产业建议，应建立“模型结果--产业含义--建议”的证据链。建议使用以下结果：

- 第一问：容量--质量--电耗限值耦合和综合合规裕度；
- 第二问：城市通勤 43.622 kWh、长途 95.000 kWh，以及中型 SUV 长途合规容量下界 92.633 kWh；
- 第三问：轻量化对长途容量下界下降明显、成本对电池单价最敏感、鲁棒性下 CTC+全铝选择稳定。

### 6.2 全文整合

全文整合时建议：

1. 统一第一、第二、第三问中的“城市通勤”和“长途出行”容量口径；
2. 统一“轻量化水平”和“等效技术组合”的说法；
3. 在摘要中不要写过多小数，建议写约 43.6 kWh 和 95.0 kWh；
4. 图件优先选最终版图，不混用旧版 q3_clean 图；
5. 最后统一检查所有公式是否为原生公式对象。

## 7 可复现命令

第一问：

```bash
python 04_projects/WZU2026_A_EV_Battery/05_code/q1_clean_solver.py
```

第二问：

```bash
python 04_projects/WZU2026_A_EV_Battery/05_code/q2_clean_solver.py
```

第三问最终版：

```bash
python 04_projects/WZU2026_A_EV_Battery/05_code/q3_final_solver.py
```

第三问 Word：

```bash
python 04_projects/WZU2026_A_EV_Battery/05_code/export_q3_clean_word.py
```

## 8 当前推荐继续工作的文件

如果继续写第四问，建议优先打开：

1. `09_audit/q3_final_run_report.md`
2. `08_paper/q3_final_paper_section.docx`
3. `07_tables/q3_final_decision_mapping.csv`
4. `09_audit/question_requirement_audit.md`
5. `03_notes/problem_constraints.md`

