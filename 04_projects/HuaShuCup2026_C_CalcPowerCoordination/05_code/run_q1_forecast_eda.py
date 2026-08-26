from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

from run_q1_feasibility import (
    DEFAULT_DATA_DIR,
    PROJECT_ROOT,
    TASK_TYPES,
    aggregate_arrival_gpu,
    read_inputs,
    validate_inputs,
)


TRAIN_END = 2351
TABLE_DIR = PROJECT_ROOT / "07_tables" / "q1_forecast_selection"
AUDIT_DIR = PROJECT_ROOT / "09_audit"


def lag_correlation(values: np.ndarray, lag: int) -> float:
    if len(values) <= lag or values.std(ddof=0) <= 1e-12:
        return np.nan
    return float(np.corrcoef(values[lag:], values[:-lag])[0, 1])


def seasonal_explained_ratio(values: np.ndarray, period: int) -> float:
    overall_mean = float(values.mean())
    total_ss = float(((values - overall_mean) ** 2).sum())
    if total_ss <= 1e-12:
        return 0.0
    phases = np.arange(len(values)) % period
    group_means = pd.Series(values).groupby(phases).transform("mean").to_numpy(dtype=float)
    return float(((group_means - overall_mean) ** 2).sum() / total_ss)


def series_row(name: str, values: np.ndarray, level: str) -> dict[str, object]:
    mean = float(values.mean())
    std = float(values.std(ddof=0))
    return {
        "Level": level,
        "Series": name,
        "MeanGPU": mean,
        "StdGPU": std,
        "CoefficientOfVariation": std / mean if mean > 1e-12 else np.nan,
        "ZeroHourRate": float((values == 0).mean()),
        "Lag1Correlation": lag_correlation(values, 1),
        "Lag24Correlation": lag_correlation(values, 24),
        "Lag168Correlation": lag_correlation(values, 168),
        "HourlySeasonalExplainedRatio": seasonal_explained_ratio(values, 24),
        "WeeklySeasonalExplainedRatio": seasonal_explained_ratio(values, 168),
    }


def main(data_dir: Path = DEFAULT_DATA_DIR) -> None:
    data = read_inputs(data_dir)
    input_audit = validate_inputs(data)
    y, series_keys, _ = aggregate_arrival_gpu(data["workload"], input_audit["regions"])
    train = y[:, : TRAIN_END + 1]

    rows = []
    for sid, (region, task_type) in enumerate(series_keys):
        rows.append(series_row(f"{region}×{task_type}", train[sid], "区域×任务类型"))
    for task_type in TASK_TYPES:
        ids = [sid for sid, (_, kind) in enumerate(series_keys) if kind == task_type]
        rows.append(series_row(task_type, train[ids].sum(axis=0), "任务类型跨区域总量"))
    rows.append(series_row("AllTasks", train.sum(axis=0), "全系统总量"))
    statistics = pd.DataFrame(rows)

    detailed = statistics[statistics["Level"] == "区域×任务类型"]
    aggregate = statistics[statistics["Level"] == "任务类型跨区域总量"]
    decision = pd.DataFrame([
        {
            "CandidateFamily": "24/168小时季节朴素",
            "Decision": "排除",
            "StatisticalReason": "训练期细序列的1/24/168小时滞后相关性均接近0，直接复制前日/前周值缺乏依据",
        },
        {
            "CandidateFamily": "递推线性自回归与复杂递推树模型",
            "Decision": "排除",
            "StatisticalReason": "细序列高变异且大量零值，弱自相关下递推会累积误差；此前摸底结果仅作排除证据",
        },
        {
            "CandidateFamily": "收缩周周期均值",
            "Decision": "保留为基线",
            "StatisticalReason": "周期解释度有限但非零，可作为低方差、可解释的基准，不作为默认主模型",
        },
        {
            "CandidateFamily": "正则化XGBoost",
            "Decision": "保留",
            "StatisticalReason": "可在共享样本中刻画非线性与区域/类型交互；使用浅树、强正则与较大最小叶节点抑制随机尖峰过拟合",
        },
        {
            "CandidateFamily": "正则化LightGBM",
            "Decision": "保留",
            "StatisticalReason": "与XGBoost作为独立实现对照；若不能在验证集胜出即淘汰，不因模型名称采用",
        },
    ])

    TABLE_DIR.mkdir(parents=True, exist_ok=True)
    AUDIT_DIR.mkdir(parents=True, exist_ok=True)
    statistics.to_csv(TABLE_DIR / "q1_train_only_statistical_diagnosis.csv", index=False, encoding="utf-8-sig")
    decision.to_csv(TABLE_DIR / "q1_forecast_candidate_prescreen.csv", index=False, encoding="utf-8-sig")

    def median_text(frame: pd.DataFrame, column: str) -> str:
        return f"{float(frame[column].median()):.4f}"

    report = f"""# 问题一预测：模型筛选前统计诊断

> 数据边界：本报告只使用0--{TRAIN_END}小时训练期数据；未读取2352小时之后的数据来决定候选模型。

## 1. 训练期统计结论

- 区域×类型细序列数：{len(detailed)}；其变异系数中位数为 {median_text(detailed, 'CoefficientOfVariation')}，零到达小时占比中位数为 {median_text(detailed, 'ZeroHourRate')}。
- 细序列滞后相关系数中位数：1小时 {median_text(detailed, 'Lag1Correlation')}、24小时 {median_text(detailed, 'Lag24Correlation')}、168小时 {median_text(detailed, 'Lag168Correlation')}。
- 细序列小时周期解释率中位数为 {median_text(detailed, 'HourlySeasonalExplainedRatio')}，周周期解释率中位数为 {median_text(detailed, 'WeeklySeasonalExplainedRatio')}。
- 任务类型总量的1/24/168小时滞后相关系数中位数分别为 {median_text(aggregate, 'Lag1Correlation')}、{median_text(aggregate, 'Lag24Correlation')}、{median_text(aggregate, 'Lag168Correlation')}。

这些统计量表明：细粒度到达需求高变异、稀疏且短期自相关弱。预测的主结果应定位为任务类型总量的短期参考；区域×类型结果用于空间分解和不确定性说明，不应宣称为逐格精确预测。

## 2. 候选预筛选

| 候选族 | 决定 | 统计依据 |
|---|---|---|
"""
    for row in decision.itertuples(index=False):
        report += f"| {row.CandidateFamily} | {row.Decision} | {row.StatisticalReason} |\n"
    report += """

## 3. 后续验证规则

仅对“收缩周周期基线、正则化XGBoost、正则化LightGBM”在2352--2375验证期进行比较。主选型指标为三类任务跨区域总到达GPU需求的WAPE；区域×类型细粒度WAPE只作为不确定性指标。验证优胜者才允许用0--2375重训并生成2376--2399的最终预测。
"""
    (AUDIT_DIR / "q1_forecast_statistical_prescreen.md").write_text(report, encoding="utf-8")
    print({
        "training_end": TRAIN_END,
        "statistics_path": str(TABLE_DIR / "q1_train_only_statistical_diagnosis.csv"),
        "prescreen_path": str(TABLE_DIR / "q1_forecast_candidate_prescreen.csv"),
        "report_path": str(AUDIT_DIR / "q1_forecast_statistical_prescreen.md"),
    })


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="华数杯2026 C题问题一预测训练期统计诊断")
    parser.add_argument("--data-dir", type=Path, default=DEFAULT_DATA_DIR)
    args = parser.parse_args()
    main(args.data_dir)
