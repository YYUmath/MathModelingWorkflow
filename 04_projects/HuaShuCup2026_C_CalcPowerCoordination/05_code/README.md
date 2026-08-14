# 问题一代码运行说明

## 输入

默认只读使用项目根目录下、被 Git 忽略的 `data_raw/`。也可以通过
`--data-dir <附件数据目录>` 显式指定官方附件数据目录。

不会修改官方工作簿。

## 环境

- Python：Codex 捆绑 Python 3.12；
- 核心依赖：NumPy、Pandas、OpenPyXL、SciPy 1.18.0、scikit-learn 1.9.0、XGBoost 3.4.0、LightGBM 4.7.0；
- 随机种子：20260807。

`scikit-learn` 已安装到捆绑 Python 标准环境。临时目录和项目目录安装曾因 Windows 应用控制策略阻止 DLL 加载而失败；对标准环境中新安装的 `sklearn` 和 `scipy` 文件解除下载来源阻止标记后，`HistGradientBoostingRegressor` 已通过实际导入和运行验证。

## 一键运行全部问题一流程

```powershell
python .\05_code\run_all.py --data-dir .\data_raw
```

该入口依次运行：训练期统计诊断、训练期周期性分析、预筛选候选验证、模型锁定后的0--2375重训，以及正式全量调度。最终测试集2376--2399只在模型锁定后评估一次。

只运行正式阶段可使用：

```powershell
python .\05_code\run_q1_formal.py --data-dir .\data_raw
```

如官方数据目录变化，可传入：

```powershell
& '<python.exe>' 'run_all.py' --data-dir '<附件数据目录>'
```

## 代码与结果流

| 环节 | 实现 | 主要输出 |
|---|---|---|
| 训练期统计诊断 | `run_q1_forecast_eda.py` | 18条细序列统计、候选排除表、`q1_forecast_statistical_prescreen.md` |
| 周期性检验 | `run_q1_periodicity_analysis.py` | ACF、频谱、日/周相位图和`q1_type_total_periodicity_analysis.md` |
| 预筛选模型验证 | `run_q1_prescreened_model_selection.py` | 周画像、XGBoost、LightGBM的验证表与唯一最终测试表 |
| 正式全量执行 | `run_q1_formal.py` | 5万任务清单、区域小时指标、正式预测、约束审计和运行摘要 |
| 正式统计与可视化 | `run_q1_formal.py` | 区域×类型输入统计表/图、预测图、甘特图、GPU利用率热力图和末端结清图 |

## 复现边界

1. 候选集先由0–2351小时统计和周期性诊断确定；仅在2352–2375验证期选择模型，锁定后以0–2375重训。
2. 2376–2399只用于最终测试，后续不得用该时段继续调参。
3. 小规模精确验证脚本`run_q1_dispatch_validation.py`只验证约束实现和算法量级，不代表全量全局最优性。
4. 正式调度已完成0–2375回放和2400–2405末端结清；问题一方案是可行基线，不是全时域全局最优性证明。
