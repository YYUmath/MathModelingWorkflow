# Stage 10 代码架构与结果追溯

## 1. 统一运行入口

```powershell
cd D:\MathModelingWorkflow\04_projects\APMCM2026_B_Chip_Thermal_Optimization\05_code
python -B -m unittest test_feasibility_models.py
python -B run_all.py
```

当前环境写入 `__pycache__` 可能被拒绝，因此统一使用 `-B`。正式运行约 7 秒。

## 2. 脚本职责

| 脚本 | 职责 | 主要输出 |
|---|---|---|
| `feasibility_models.py` | 响应面、RBF、Pareto、权重和风险修正公共函数 | 被其他脚本调用 |
| `test_feasibility_models.py` | 公共函数单元测试 | 7 个测试 |
| `run_stage6_8_feasibility.py` | 首轮最小可行性实验 | Stage 6–8 表图 |
| `run_stage10_formal_results.py` | Q2–Q5 正式结果、收敛性、敏感性和图表 | Stage 10 表图与运行记录 |
| `run_all.py` | 正式结果统一入口 | 调用 Stage 10 主程序 |

## 3. 数据与结果流

| 上游 | 数据接口 | 下游 |
|---|---|---|
| 附件 2 XLSX | 80 组有针肋 `(a,b,n,R*,P*,U*)` | Q2 代理比较 |
| Q2 三次响应面 | 三项预测函数、留整层误差、二次模型分歧 | Q2 响应分析、Q3 风险修正优化 |
| Q3 Pareto 集 | 471 个风险修正非支配候选 | Q4 权重空间、Q5 代表方案 |
| Q4 | 平衡候选、最小最大后悔方案 | Q5 比较与最终建议 |
| Q5 | 多扰动等级统计和条件工况表 | 最终结论与适用边界 |

## 4. 结论追溯

| 结论 | 代码 | 表格 | 图 |
|---|---|---|---|
| Q1 三参数机理规律 | 控制方程、几何关系与压降分解，不调用代理代码 | `stage6_detailed_model_design.md` | 后续绘制机理作用路径图 |
| Q2 三参数定量响应 | `run_stage10_formal_results.py::response_surface_effects` | `stage10_q2_response_surface_effect_summary.csv` | `stage10_q2_response_surface_slices.png` |
| 三次响应面胜出 | `compare_models` | `stage10_q2_model_comparison.csv`、`stage10_q2_leave_integer_layer_validation.csv` | `stage10_q2_surrogate_validation.png` |
| 全整数 Pareto 与代表方案 | `evaluate_candidates`、`choose_designs` | `stage10_q3_final_pareto.csv`、`stage10_q3_selected_designs.csv` | `stage10_q3_pareto_risk.png` |
| 网格与风险敏感性 | `grid_convergence`、`risk_sensitivity` | `stage10_q3_grid_convergence.csv`、`stage10_q3_risk_sensitivity.csv` | 结果表支撑 |
| 偏好鲁棒方案 | `weight_analysis` | `stage10_q4_weight_convergence.csv`、`stage10_q4_weight_region_summary.csv` | `stage10_q4_weight_regions.png` |
| 结构扰动稳定性 | `multi_level_stability` | `stage10_q5_multilevel_stability.csv` | `stage10_q5_multilevel_stability.png` |
| 工况条件边界 | `operating_scenarios` | `stage10_q5_operating_scenarios.csv` | 不作定量图 |

## 5. 复现信心与缺失资源

- 代码复现信心：高；单元测试和统一入口均已实际运行。
- 数据内预测信心：高；重复交叉验证和留整层验证均通过。
- 奇数排数工程信心：中低；没有直接样本或新增 CFD/试验。
- 工况波动定量信心：低；附件没有工况数据，仅能给条件性机理场景。
- 结果域外外推信心：低；尤其 `b=4.5` 为边界解，不能外推到更深歧管。
