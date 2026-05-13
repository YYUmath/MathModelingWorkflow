# 第二问可视化修订说明

修订时间：2026-05-10

## 修订原则

第二问图件应直接服务题目要求：在第一问合规候选集基础上，突出续航需求、政策合规要求和整车轻量化需求三个目标，并说明两种场景最优容量和中型 SUV 合规容量区间的形成原因。因此，本轮不再使用“容量--综合得分曲线”和“目标函数柱状对比”作为主要解释图。

## 图件清单

| 图件 | 输出路径 | 图型 | 支持结论 |
|---|---|---|---|
| 三目标 Pareto 解空间 | `06_figures/q2_clean_fig1_three_objective_pareto.png` | 三维散点图 | 第二问代表性解来自续航需求、政策合规和整车轻量化三目标的 Pareto 折中，长途场景整体移向较大容量区域。 |
| 容量可行域约束叠加收缩 | `06_figures/q2_clean_fig2_capacity_feasibility_map.png` | 容量轴可行密度图 | 政策和城市通勤约束对容量下界影响较小，长途需求将容量下界抬升至约 92.63 kWh。 |
| 推荐方案关键工程量对照 | `06_figures/q2_clean_fig3_optimum_engineering_profile.png` | 工程量矩阵图 | 长途推荐容量增大对应电池质量、整备质量和认证电耗上升，但仍保持政策合规裕度。 |

## 替换关系

| 原图 | 问题 | 新图 |
|---|---|---|
| `q2_clean_fig1_objective_score` | 主要展示综合得分，未直接突出题目三目标 | `q2_clean_fig1_three_objective_pareto` |
| `q2_clean_fig2_suv_capacity_intervals` | 只是区间条形图，难以体现可行域密度和约束叠加 | `q2_clean_fig2_capacity_feasibility_map` |
| `q2_clean_fig3_optimum_decomposition` | 两场景目标函数柱状对比解释力不足 | `q2_clean_fig3_optimum_engineering_profile` |

## 可复现性

图件由 `05_code/q2_clean_solver.py` 统一生成，运行命令为：

```powershell
python q2_clean_solver.py
```

Word 文档由 `05_code/export_q2_clean_word.py` 生成，输出为：

```text
08_paper/q2_clean_paper_section_visual_revised.docx
```

## 二次优化记录

根据后续审查，本轮继续做了图面细节优化：

1. 去除图内大标题，避免与 Word 图注重复；
2. 三维 Pareto 图保留场景点型和推荐方案星标，减少额外文字标注；
3. 容量可行域图取消遮挡区间数字的图例，改为在顶部直接标注两条推荐容量线；
4. 推荐方案对照图由强对比热力格改为同一指标内归一化连线图，保留真实数值，便于解释容量、续航、质量、电耗和裕度的工程差异。

## 三次优化记录

继续根据图面检查进行重排：

1. 三维 Pareto 图减少散点数量、弱化网格、缩短 Z 轴标签，并拉开色条距离；
2. 容量区间图改为阶梯式区间收缩图，删除可行密度底图，避免背景压过结论；
3. 容量区间图将区间数值放入条内，并用双向箭头直接标注长途需求导致的下界抬升；
4. 推荐方案对照图由表格图改为长途相对城市变化率水平条形图，兼顾视觉表达和真实数值标注。
