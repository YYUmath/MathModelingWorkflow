from __future__ import annotations

import argparse
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.font_manager as fm
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.signal import periodogram

from run_q1_feasibility import (
    DEFAULT_DATA_DIR,
    PROJECT_ROOT,
    TASK_TYPES,
    aggregate_arrival_gpu,
    read_inputs,
    validate_inputs,
)


TRAIN_END = 2351
MAX_LAG = 336
TABLE_DIR = PROJECT_ROOT / "07_tables" / "q1_forecast_selection"
FIGURE_DIR = PROJECT_ROOT / "06_figures" / "q1"
AUDIT_DIR = PROJECT_ROOT / "09_audit"


def configure_plotting() -> None:
    font_path = Path(r"C:\Windows\Fonts\msyh.ttc")
    if font_path.exists():
        fm.fontManager.addfont(str(font_path))
        plt.rcParams["font.sans-serif"] = [fm.FontProperties(fname=str(font_path)).get_name(), "DejaVu Sans"]
    plt.rcParams.update({
        "axes.unicode_minus": False,
        "figure.dpi": 130,
        "savefig.dpi": 300,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "font.size": 10,
    })


def acf(values: np.ndarray, max_lag: int) -> np.ndarray:
    centered = values.astype(float) - float(values.mean())
    denominator = float(np.dot(centered, centered))
    if denominator <= 1e-12:
        return np.zeros(max_lag + 1, dtype=float)
    return np.asarray([
        float(np.dot(centered[lag:], centered[: len(centered) - lag]) / denominator)
        for lag in range(max_lag + 1)
    ])


def explained_ratio(values: np.ndarray, period: int) -> float:
    phases = np.arange(len(values)) % period
    overall = float(values.mean())
    total_ss = float(((values - overall) ** 2).sum())
    if total_ss <= 1e-12:
        return 0.0
    fitted = pd.Series(values).groupby(phases).transform("mean").to_numpy(dtype=float)
    return float(((fitted - overall) ** 2).sum() / total_ss)


def phase_profile(values: np.ndarray, period: int) -> np.ndarray:
    phases = np.arange(len(values)) % period
    profile = pd.Series(values).groupby(phases).mean().reindex(range(period)).to_numpy(dtype=float)
    baseline = float(values.mean())
    return profile / baseline if baseline > 1e-12 else profile


def top_periods(values: np.ndarray, lower: int = 2, upper: int = MAX_LAG, count: int = 5) -> list[tuple[float, float]]:
    frequencies, power = periodogram(values.astype(float), detrend="linear", scaling="spectrum")
    periods = np.divide(1.0, frequencies, out=np.full_like(frequencies, np.inf), where=frequencies > 0)
    valid = (periods >= lower) & (periods <= upper)
    candidates = sorted(zip(periods[valid], power[valid]), key=lambda item: item[1], reverse=True)
    chosen: list[tuple[float, float]] = []
    for period, value in candidates:
        if all(abs(period - prior) > 1.0 for prior, _ in chosen):
            chosen.append((float(period), float(value)))
        if len(chosen) == count:
            break
    return chosen


def main(data_dir: Path = DEFAULT_DATA_DIR) -> None:
    configure_plotting()
    data = read_inputs(data_dir)
    input_audit = validate_inputs(data)
    y, series_keys, _ = aggregate_arrival_gpu(data["workload"], input_audit["regions"])
    train = y[:, : TRAIN_END + 1]
    type_series = {
        task_type: train[[sid for sid, (_, kind) in enumerate(series_keys) if kind == task_type]].sum(axis=0)
        for task_type in TASK_TYPES
    }
    confidence_bound = 1.96 / np.sqrt(len(train[0]))

    acf_rows = []
    peak_rows = []
    summary_rows = []
    for task_type, values in type_series.items():
        values_acf = acf(values, MAX_LAG)
        for lag in range(1, MAX_LAG + 1):
            acf_rows.append({"TaskType": task_type, "LagHour": lag, "ACF": float(values_acf[lag])})
        candidates = [lag for lag in range(2, MAX_LAG + 1) if abs(values_acf[lag]) > confidence_bound]
        top_acf_lags = sorted(candidates, key=lambda lag: abs(values_acf[lag]), reverse=True)[:5]
        for rank, (period, power) in enumerate(top_periods(values), start=1):
            peak_rows.append({
                "TaskType": task_type,
                "Rank": rank,
                "DominantPeriodHour": period,
                "SpectralPower": power,
                "ACFAtNearestIntegerLag": float(values_acf[int(round(period))]),
            })
        summary_rows.append({
            "TaskType": task_type,
            "MeanGPU": float(values.mean()),
            "CoefficientOfVariation": float(values.std(ddof=0) / values.mean()),
            "ACF1": float(values_acf[1]),
            "ACF24": float(values_acf[24]),
            "ACF168": float(values_acf[168]),
            "MaxAbsACF_2to336": float(np.abs(values_acf[2:]).max()),
            "SignificantACFCount_2to336": int(len(candidates)),
            "HourlyProfileExplainedRatio": explained_ratio(values, 24),
            "WeeklyProfileExplainedRatio": explained_ratio(values, 168),
            "TopACFLags": ", ".join(str(lag) for lag in top_acf_lags) if top_acf_lags else "none",
        })

    TABLE_DIR.mkdir(parents=True, exist_ok=True)
    FIGURE_DIR.mkdir(parents=True, exist_ok=True)
    AUDIT_DIR.mkdir(parents=True, exist_ok=True)
    acf_table = pd.DataFrame(acf_rows)
    peak_table = pd.DataFrame(peak_rows)
    summary = pd.DataFrame(summary_rows)
    acf_table.to_csv(TABLE_DIR / "q1_type_total_acf_lag1_336.csv", index=False, encoding="utf-8-sig")
    peak_table.to_csv(TABLE_DIR / "q1_type_total_spectral_peaks.csv", index=False, encoding="utf-8-sig")
    summary.to_csv(TABLE_DIR / "q1_type_total_periodicity_summary.csv", index=False, encoding="utf-8-sig")

    colors = {"AITraining": "#4C78A8", "BatchInference": "#F58518", "RealTimeInference": "#54A24B"}
    fig, axes = plt.subplots(1, 2, figsize=(11.0, 4.1), constrained_layout=True)
    for task_type in TASK_TYPES:
        values = type_series[task_type]
        axes[0].plot(range(1, MAX_LAG + 1), acf(values, MAX_LAG)[1:], lw=1.1, color=colors[task_type], label=task_type)
        freqs, power = periodogram(values.astype(float), detrend="linear", scaling="spectrum")
        periods = np.divide(1.0, freqs, out=np.full_like(freqs, np.inf), where=freqs > 0)
        valid = (periods >= 2) & (periods <= MAX_LAG)
        axes[1].plot(periods[valid], power[valid], lw=1.0, color=colors[task_type], label=task_type)
    axes[0].axhline(confidence_bound, color="#888888", ls="--", lw=0.8, label="95%近似界")
    axes[0].axhline(-confidence_bound, color="#888888", ls="--", lw=0.8)
    axes[0].axvline(24, color="#B0B0B0", ls=":", lw=0.9)
    axes[0].axvline(168, color="#B0B0B0", ls=":", lw=0.9)
    axes[0].set(xlabel="滞后小时", ylabel="自相关系数", title="训练期任务类型总量的自相关函数", xlim=(1, MAX_LAG))
    axes[1].set(xlabel="候选周期（小时）", ylabel="谱功率", title="训练期去趋势周期图", xlim=(2, MAX_LAG))
    axes[0].legend(frameon=False, fontsize=8, ncol=2)
    axes[1].legend(frameon=False, fontsize=8)
    figure_acf = FIGURE_DIR / "q1_type_total_periodicity_acf_spectrum.png"
    fig.savefig(figure_acf, bbox_inches="tight", facecolor="white")
    plt.close(fig)

    fig, axes = plt.subplots(2, 1, figsize=(10.0, 6.5), constrained_layout=True)
    for task_type in TASK_TYPES:
        axes[0].plot(range(24), phase_profile(type_series[task_type], 24), marker="o", ms=2.4, lw=1.2, color=colors[task_type], label=task_type)
        axes[1].plot(range(168), phase_profile(type_series[task_type], 168), lw=1.0, color=colors[task_type], label=task_type)
    for ax, title, xlabel in [
        (axes[0], "按小时相位的均值 / 全期均值", "小时相位（0--23）"),
        (axes[1], "按周相位的均值 / 全期均值", "周相位（0--167）"),
    ]:
        ax.axhline(1.0, color="#888888", lw=0.8, ls="--")
        ax.set(title=title, xlabel=xlabel, ylabel="归一化均值")
        ax.legend(frameon=False, ncol=3, fontsize=8)
    figure_profile = FIGURE_DIR / "q1_type_total_periodicity_phase_profiles.png"
    fig.savefig(figure_profile, bbox_inches="tight", facecolor="white")
    plt.close(fig)

    summary_lines = ["| 任务类型 | ACF(1) | ACF(24) | ACF(168) | 最大绝对ACF | 95%界外滞后数 | 小时周期解释率 | 周周期解释率 |", "|---|---:|---:|---:|---:|---:|---:|---:|"]
    for row in summary.itertuples(index=False):
        summary_lines.append(
            f"| {row.TaskType} | {row.ACF1:.4f} | {row.ACF24:.4f} | {row.ACF168:.4f} | {row.MaxAbsACF_2to336:.4f} | {row.SignificantACFCount_2to336} | {row.HourlyProfileExplainedRatio:.2%} | {row.WeeklyProfileExplainedRatio:.2%} |"
        )
    report = f"""# 问题一预测：训练期周期性分析

> 数据边界：只使用0--{TRAIN_END}小时历史需求；周期性结论不使用验证期或最终测试期信息。

## 1. 判定方法

- 自相关函数扫描1--{MAX_LAG}小时，近似95%随机波动界为 $\\pm {confidence_bound:.4f}$。
- 用去线性趋势周期图筛查2--{MAX_LAG}小时内的优势频率；频谱峰必须同时得到相应ACF或相位剖面的支持，才可解释为稳定周期。
- 分别计算24小时和168小时相位均值解释的方差比例。

## 2. 结果

{chr(10).join(summary_lines)}

训练期三类任务总量在1、24、168小时处均未呈现稳定强自相关；小时与周相位解释率有限。因此，不能将日/周复制式季节模型视为主模型，也不能把频谱中的局部尖峰直接视为可外推周期。周期均值仅保留为低方差基线。

## 3. 模型筛选影响

1. 排除：24/168小时朴素复制、依赖强滞后结构的ARIMA/SARIMA与高阶递推模型；它们要求稳定的自相关或季节结构，而本训练集未提供该证据。
2. 保留基线：收缩周相位均值，用来检验复杂模型是否真正超过低方差预测。
3. 保留比较：强正则的XGBoost和LightGBM，仅作为“弱、非线性历史信号是否仍有增益”的验证候选；若验证期不优于基线则淘汰。
4. 主结论粒度：三类任务的跨区域总量；区域×类型拆分只给出不确定性，不以其细粒度点预测误差做主结论。

## 4. 图表—结论对应

| 图表 | 结论角色 | 支持结论 | 边界 |
|---|---|---|---|
| `{figure_acf.name}` | 候选排除 | 无稳定24/168小时相关峰，排除朴素季节复制与强递推模型 | ACF只检验线性时序依赖 |
| `{figure_profile.name}` | 基线定位 | 相位均值的起伏有限，周期模型只应作为低方差基线 | 相位均值不能预测随机尖峰 |
| `q1_type_total_spectral_peaks.csv` | 周期筛查 | 频谱峰必须与ACF、相位剖面共同解释 | 单个谱峰不是周期性证明 |
"""
    report_path = AUDIT_DIR / "q1_type_total_periodicity_analysis.md"
    report_path.write_text(report, encoding="utf-8")
    print({
        "summary_path": str(TABLE_DIR / "q1_type_total_periodicity_summary.csv"),
        "acf_path": str(TABLE_DIR / "q1_type_total_acf_lag1_336.csv"),
        "spectral_path": str(TABLE_DIR / "q1_type_total_spectral_peaks.csv"),
        "report_path": str(report_path),
        "figure_acf": str(figure_acf),
        "figure_profiles": str(figure_profile),
    })


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="华数杯2026 C题问题一训练期周期性分析")
    parser.add_argument("--data-dir", type=Path, default=DEFAULT_DATA_DIR)
    args = parser.parse_args()
    main(args.data_dir)
