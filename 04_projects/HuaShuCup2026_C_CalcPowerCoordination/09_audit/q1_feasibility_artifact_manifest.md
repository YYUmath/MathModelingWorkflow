# 问题一最小可行性实验产物清单

| 产物 | 路径 | 作用 | 状态 |
|---|---|---|---|
| 主入口 | `05_code/run_all.py` | 一键运行最小实验 | 已运行成功 |
| 实验实现 | `05_code/run_q1_feasibility.py` | 数据审计、预测、调度、审计、导出 | 已运行成功 |
| 运行说明 | `05_code/README.md` | 环境、命令与边界 | 已完成 |
| 分层统计 | `05_data_processed/q1_feasibility/arrival_gpu_series_summary.csv` | 18 条需求序列摘要 | 已生成 |
| 最终测试明细 | `05_data_processed/q1_feasibility/q1_test_predictions_selected_model.csv` | 入选模型 2376–2399 预测与误差带 | 已生成 |
| 小实例任务 | `05_data_processed/q1_feasibility/q1_small_instance_tasks.csv` | 调度复核的 6 条实际任务 | 已生成 |
| 验证模型表 | `07_tables/q1_feasibility/q1_validation_model_metrics.csv` | 朴素、岭回归、HGBR 的验证比较 | 已生成 |
| 分层验证表 | `07_tables/q1_feasibility/q1_validation_metrics_by_series.csv` | 区域×类型误差 | 已生成 |
| 最终测试表 | `07_tables/q1_feasibility/q1_test_metrics_selected_model.csv` | 仅入选模型的最终测试指标 | 已生成 |
| 精确调度表 | `07_tables/q1_feasibility/q1_small_schedule_exact.csv` | 小实例精确基线 | 已生成 |
| 滚动调度表 | `07_tables/q1_feasibility/q1_small_schedule_greedy.csv` | 小实例滚动构造 | 已生成 |
| 调度比较表 | `07_tables/q1_feasibility/q1_small_schedule_comparison.csv` | 目标值与运行时间比较 | 已生成 |
| 约束审计表 | `07_tables/q1_feasibility/q1_small_schedule_constraint_audit.csv` | 原单位硬约束复核 | 已生成 |
| 环境快照 | `09_audit/q1_feasibility_environment.json` | Python 与依赖记录 | 已生成 |
| 运行摘要 | `09_audit/q1_feasibility_run_summary.json` | 输入、规模与运行状态 | 已生成 |
| 可行性报告 | `09_audit/q1_feasibility_report.md` | 人类可读结论与下一步 | 已生成 |

所有原始官方 Excel 均保持只读，未被覆盖。
