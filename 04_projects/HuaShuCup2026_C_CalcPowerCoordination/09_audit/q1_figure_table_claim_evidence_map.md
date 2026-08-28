# 问题一图表—结论证据映射

| 图表 | 目的 | 数据源 | 代码路径 | 论文位置 | 支持结论 | 风险或边界 |
|---|---|---|---|---|---|---|
| q1_input_region_tasktype_summary.png | 展示区域×类型的任务量、到达GPU需求与时长特征 | 官方任务记录的分组统计 | `05_code/run_q1_formal.py` | 问题一数据统计与预测对象定义 | 区域、任务类型的规模和时长异质性要求保留分层信息 | 描述性统计不代表可稳定预测的周期规律 |
| q1_forecast_vs_actual.png | 对比最终24小时预测与实际需求 | 官方任务记录的分层聚合与正式预测表 | `05_code/run_q1_formal.py` | 问题一预测结果分析 | 入选模型能够提供可复算预测，但误差不可忽略 | 不能据此声称高精度或替代实际任务 |
| q1_final24_gpu_utilization_heatmap.png | 展示区域逐小时GPU利用率 | 基础滚动调度的 `Overlap` 聚合 | `05_code/q1_delay_sensitive_dispatch.py` | 问题一调度结果 | 调度未超过区域可用GPU并保留容量余量 | 利用率按官方GPU-hour口径计算 |
| q1_final24_schedule_gantt.png | 展示任务连续占用、区域分配与末端结清 | 2376–2399实际到达任务及2376继承任务调度清单 | `05_code/q1_delay_sensitive_dispatch.py` | 问题一调度方案 | 所有任务连续执行，图中包含2376继承任务和2400–2405结清过程 | 任务密集，不逐条标注TaskID；完整清单另存CSV |
| q1_terminal_clearance_gpu_utilization.png | 审计2400–2405末端结清 | 区域—小时GPU占用表 | `05_code/q1_delay_sensitive_dispatch.py` | 问题一末端审计 | 末端任务逐步结清且2406无任务 | 虚线到2406表示终端归零，不是新增执行小时 |
| `q1_formal_dispatch_metrics.csv` | 记录六项服务与容量结果指标 | 最终任务清单和区域小时聚合表 | `05_code/q1_delay_sensitive_dispatch.py` | 问题一模型求解 | 调度规则与结果指标一致 | 指标不是全局最优性证明 |
| `q1_formal_constraint_audit.csv` | 原单位复核全部硬约束与指标一致性 | 正式调度清单、区域参数和时延表 | `05_code/run_q1_formal.py` | 附录/结果审计 | 调度可行性及结果指标可复核 | 滚动算法不构成全时域全局最优证明 |
