# C 题关键代码与复现清单

## 1. 提交包中的代码说明

论文正文只需说明关键算法、变量、约束和结果来源，不建议粘贴完整源代码。所有 `.py` 源文件应作为支撑材料随论文一并提交，并保留以下 AI 辅助代码说明（按最终平台记录核验后写入每个实际提交的 AI 辅助代码文件开头）：

```python
# 本程序及代码是在 AI 工具辅助下完成的。
# AI 工具名称：Codex；版本/型号：GPT-5；开发机构/公司：OpenAI；版本发布日期：2025-08-07。
```

如最终平台记录的实际模型与上述信息不同，必须以平台记录替换，且与“AI 工具使用详情”和参考文献保持一致。

## 2. 总入口

| 文件 | 作用 | 对应论文内容 |
|---|---|---|
| `05_code/run_all.py` | 统一运行问题一至问题四的正式计算与稳定性分析。 | 全文结果复现入口 |

推荐运行命令：

```powershell
python .\05_code\run_all.py --data-dir .\data_raw
```

## 3. 按问题归档的关键代码

| 问题 | 关键脚本 | 主要功能 | 主要输出位置 |
|---|---|---|---|
| 问题一 | `run_q1_forecast_eda.py`、`run_q1_periodicity_analysis.py`、`run_q1_prescreened_model_selection.py` | 数据质量、统计特征、周期性与候选预测模型筛选。 | `06_figures/`、`07_tables/` |
| 问题一 | `run_q1_formal.py`、`q1_delay_sensitive_dispatch.py`、`run_q1_stability_analysis.py` | 0—2375 小时重训练、2376—2399 小时预测与延迟敏感基础调度、预测稳健性检验。 | `06_figures/`、`07_tables/` |
| 问题二 | `run_q2_data_audit.py`、`q2_carbon_scheduler.py`、`run_q2_full_carbon_heuristic.py` | 指定数据核查、碳感知任务迁移与移时调度、固定负荷与储能购电口径处理。 | `06_figures/`、`07_tables/` |
| 问题二 | `run_q2_epsilon_alns_frontier.py`、`run_q2_output_report.py`、`run_q2_mechanism_visuals.py` | ε 约束/ALNS 策略比较、结果表和任务—低碳能源时空匹配图。 | `06_figures/`、`07_tables/` |
| 问题三 | `run_q3_data_audit.py`、`run_q3_storage_optimization.py`、`run_q3_visuals.py` | 储能参数核查、多目标储能调度、锚点/平衡方案与 SOC 可行性图。 | `06_figures/`、`07_tables/` |
| 问题四 | `run_q4_data_audit.py`、`run_q4_joint_coordinator.py`、`run_q4_scenarios.py` | 算力—储能协同优化、价格/新能源扰动情景及任务侧复核策略。 | `06_figures/`、`07_tables/` |
| 全文检验 | `run_optimization_stability_analysis.py` | 电价、碳强度、新能源出力、任务到达量和储能效率扰动下的优化稳健性。 | `07_tables/`、`09_audit/` |

## 4. 输入—输出边界

原始输入仅来自被 Git 忽略的 `data_raw/` 中由赛题附件提供的工作负荷、区域逐时电力参数、GPU 信息、网络时延、功率映射和储能信息；不得修改或覆盖原始文件。程序生成的中间结果、图表和表格存放于项目的 `06_figures/`、`07_tables/` 与 `09_audit/`。

## 5. 论文中的代码引用方式

在每一问“模型求解”末尾可使用以下文字：

> 采用 Python 实现上述求解流程，主入口为 `05_code/run_all.py`；本问的核心脚本及输入—输出对应关系见附录“关键代码与复现清单”。固定输入、参数和随机种子后，可复现本文表、图及稳健性检验结果。

提交前必须实际运行总入口，并核对图表、表格与正文数值一致；未能复现的结果不得保留在论文中。
