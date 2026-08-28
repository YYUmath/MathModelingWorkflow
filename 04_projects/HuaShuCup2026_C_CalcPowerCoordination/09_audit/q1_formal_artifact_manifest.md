# 问题一正式执行产物清单

> 本清单由`run_q1_formal.py`根据本次正式运行结果自动生成；不得手工维护任务数量。

## 运行入口

| 脚本 | 作用 |
|---|---|
| `05_code/run_all.py` | 依次执行训练期统计诊断、周期性分析、预筛选验证、0--2375重训与正式调度 |
| `05_code/run_q1_formal.py` | 生成最终预测、5万任务调度、统计表、约束审计、图表和正式报告 |

## 本次运行的关键数据

| 项目 | 数量 |
|---|---:|
| 全部调度任务 | 50,000 |
| 2376--2399实际到达任务 | 538 |
| 最终24小时活跃任务（含继承） | 543 |
| 跨越2400的末端结清任务 | 125 |
| 未调度任务 | 0 |
| 区域×任务类型输入统计行 | 18 |

## 核心产物

| 类别 | 路径 | 用途 |
|---|---|---|
| 输入统计表 | `07_tables/q1_formal/q1_formal_input_region_tasktype_summary.csv` | 区域×任务类型的任务数、GPU需求与时长特征 |
| 完整调度清单 | `05_data_processed/q1_formal/q1_full_task_schedule.csv` | 全部50,000条任务的执行区、起止时刻和服务指标 |
| 最终24小时清单 | `05_data_processed/q1_formal/q1_final24_arriving_task_schedule.csv` | 2376--2399实际到达任务的调度方案 |
| 区域小时台账 | `05_data_processed/q1_formal/q1_region_hour_metrics.csv` | GPU、IT与设施负荷复算 |
| 预测明细 | `05_data_processed/q1_formal/q1_formal_test_predictions.csv` | 2376--2399最终测试的18条序列预测 |
| 约束审计 | `07_tables/q1_formal/q1_formal_constraint_audit.csv` | 原单位硬约束复核 |
| 正式报告 | `09_audit/q1_formal_execution_report.md` | 结果、边界和可行性结论 |
| 证据映射 | `09_audit/q1_figure_table_claim_evidence_map.md` | 图表、表格和论文结论的映射 |

## 图形

| 图形 | 结论角色 |
|---|---|
| `q1_input_region_tasktype_summary.png` | 说明预测对象的区域与任务类型异质性 |
| `q1_forecast_vs_actual.png` | 最终24小时预测与实际需求对比 |
| `q1_final24_gpu_utilization_heatmap.png` | 六区域GPU利用率与容量余量 |
| `q1_final24_schedule_gantt.png` | 最终24小时调度方案与末端结清 |
| `q1_terminal_clearance_gpu_utilization.png` | 2400--2405末端结清和2406归零 |

官方Excel始终只读。当前结果证明调度可行，不证明全时域全局最优。
