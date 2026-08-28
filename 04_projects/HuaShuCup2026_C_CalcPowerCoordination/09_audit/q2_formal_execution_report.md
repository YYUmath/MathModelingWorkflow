# 问题二正式运行与产物说明

## 可复现入口

在项目根目录运行：

```powershell
python 05_code/run_all.py --question q2
```

执行顺序为：输入审计 → 小样本精确枚举验证 → 全量容量可行基线 → 全量碳感知局部改进 → 以严格主方案为锚点的成本--碳与新能源--碳情景扫描 → 正式台账、图表和约束审计导出。

## 结果链

| 环节 | 脚本 | 核心产物 | 用途 |
|---|---|---|---|
| 输入审计 | `run_q2_data_audit.py` | `q2_task_flexibility_summary.csv`、基准能源表 | 核对五份官方输入与任务柔性 |
| 小样本验证 | `run_q2_small_exact_validation.py` | 候选表、精确比较表 | 验证缩小实例的约束和结算逻辑 |
| 全量主方案 | `run_q2_full_carbon_heuristic.py` | `q2_full_heuristic_schedule.csv` | 输出 50,000 条任务的可执行安排 |
| 前沿扫描 | `run_q2_epsilon_alns_frontier.py` | `q2_alns_epsilon_frontiers.csv/png`、非支配档案 | 随机化 LNS 成组破坏--重建，搜索成本--碳、新能源--碳情景 |
| 正式汇总 | `run_q2_output_report.py` | 区域小时台账、比较表、约束审计和结果图 | 支撑论文结果与结论 |
| 机制可视化 | `run_q2_mechanism_visuals.py` | 负荷时空热图、RegionD典型窗口、迁移矩阵 | 解释任务迁移与低碳能源的时空匹配机制 |

## 证据边界

严格主方案是每任务至多 8 个候选、至多 10 轮双向局部改进的可复现近似解；epsilon 前沿改用随机化 LNS 成组破坏--重建，并维护非支配档案。成本--碳组使用 \(C\le(1+\epsilon_C)C^*\)、\(\eta\ge\eta^0\)，新能源--碳组使用 \(C\le C^0\)、\(\eta\ge\eta^*-\epsilon_\eta\)，其中 \((C^*,\eta^*)\) 为严格方案，\((C^0,\eta^0)\) 为官方能源参考。小样本枚举的最优性和全量 epsilon 情景的可观察非支配关系，均不等价于 50,000 条任务完整候选空间的全局最优性证明。
