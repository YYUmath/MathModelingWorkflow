"""问题一三层预测稳健性检验。"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from xgboost import XGBRegressor

from run_q1_feasibility import (
    DEFAULT_DATA_DIR, RANDOM_SEED, TASK_TYPES, aggregate_arrival_gpu,
    feature_vector, metric_row, read_inputs, recursive_sklearn_forecast,
)
from run_q1_formal import FORMAL_MODEL, FORMAL_XGB_CONFIG, configure_plotting


PROJECT_ROOT = Path(__file__).resolve().parents[1]
TABLE_DIR = PROJECT_ROOT / "07_tables" / "stability"
FIG_DIR = PROJECT_ROOT / "06_figures" / "stability"
AUDIT_DIR = PROJECT_ROOT / "09_audit"
TEST_START, TEST_END = 2376, 2399


def window_training_matrix(
    y: np.ndarray, end_hour: int, window: int, series_keys: list[tuple[str, str]], regions: list[str]
) -> tuple[np.ndarray, np.ndarray]:
    """仅保留最近窗口中的训练样本，特征仍只使用当时可观测的历史。"""
    start = max(168, end_hour - window + 1)
    x_rows, target = [], []
    for sid in range(y.shape[0]):
        for hour in range(start, end_hour + 1):
            x_rows.append(feature_vector(y[sid, :hour], hour, sid, series_keys, regions))
            target.append(float(y[sid, hour]))
    return np.vstack(x_rows), np.asarray(target)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--data-dir", type=Path, default=DEFAULT_DATA_DIR)
    args = parser.parse_args()
    for d in (TABLE_DIR, FIG_DIR, AUDIT_DIR):
        d.mkdir(parents=True, exist_ok=True)
    configure_plotting()

    data = read_inputs(args.data_dir)
    regions = sorted(data["gpu"].Region.astype(str).unique())
    y, series_keys, _ = aggregate_arrival_gpu(data["workload"], regions)
    pred_file = PROJECT_ROOT / "05_data_processed" / "q1_formal" / "q1_formal_test_predictions.csv"
    pred = pd.read_csv(pred_file)

    # 第一层：区域×任务类型的最终测试分组误差。
    group = (
        pred.groupby(["Region", "TaskType"], as_index=False)
        .agg(Actual=("ActualArrivalGPU", "sum"), AbsError=("AbsoluteError", "sum"))
    )
    group["WAPE"] = group.AbsError / group.Actual.replace(0, np.nan)

    # 第二层：有效训练窗口变化。
    rows = []
    actual = y[:, TEST_START:TEST_END + 1]
    for window in (336, 672, 1344, 2376):
        x, target = window_training_matrix(y, TEST_START - 1, window, series_keys, regions)
        model = XGBRegressor(random_state=RANDOM_SEED, **FORMAL_XGB_CONFIG)
        model.fit(x, target)
        forecast = recursive_sklearn_forecast(model, y, TEST_START, TEST_END, series_keys, regions)
        row = metric_row(FORMAL_MODEL, actual, forecast)
        row.update({"TrainingWindow_h": window, "TrainingSampleCount": int(len(target))})
        rows.append(row)
    windows = pd.DataFrame(rows)

    # 第三层：24 步递归预测误差随预测步长的变化。
    pred["HorizonStep"] = pred.Hour - TEST_START + 1
    horizon = (
        pred.groupby("HorizonStep", as_index=False)
        .agg(Actual=("ActualArrivalGPU", "sum"), AbsError=("AbsoluteError", "sum"))
    )
    horizon["WAPE"] = horizon.AbsError / horizon.Actual.replace(0, np.nan)

    group.to_csv(TABLE_DIR / "q1_stability_group_wape.csv", index=False, encoding="utf-8-sig")
    windows.to_csv(TABLE_DIR / "q1_stability_training_window.csv", index=False, encoding="utf-8-sig")
    horizon.to_csv(TABLE_DIR / "q1_stability_recursive_horizon.csv", index=False, encoding="utf-8-sig")

    matrix = group.pivot(index="Region", columns="TaskType", values="WAPE").reindex(index=regions, columns=TASK_TYPES)
    fig, ax = plt.subplots(figsize=(7.2, 4.2), constrained_layout=True)
    im = ax.imshow(matrix.to_numpy(float), cmap="YlGnBu", vmin=0)
    ax.set_xticks(range(len(TASK_TYPES)), TASK_TYPES, rotation=20, ha="right")
    ax.set_yticks(range(len(regions)), regions)
    for i in range(len(regions)):
        for j in range(len(TASK_TYPES)):
            ax.text(j, i, f"{matrix.iloc[i,j]:.1%}", ha="center", va="center")
    fig.colorbar(im, ax=ax, label="WAPE")
    ax.set_title("问题一预测稳健性：区域×任务类型分组误差")
    fig.savefig(FIG_DIR / "q1_stability_group_wape.png", dpi=450, bbox_inches="tight", facecolor="white")
    plt.close(fig)

    fig, axes = plt.subplots(1, 2, figsize=(10.5, 3.8), constrained_layout=True)
    axes[0].plot(windows.TrainingWindow_h, windows.WAPE * 100, marker="o", color="#2F6B9A")
    axes[0].set_xlabel("有效训练窗口/h"); axes[0].set_ylabel("WAPE/%"); axes[0].set_title("不同训练窗口")
    axes[0].grid(axis="y", alpha=.3)
    axes[1].plot(horizon.HorizonStep, horizon.WAPE * 100, marker="o", ms=3, color="#C44E52")
    axes[1].set_xlabel("递归预测步长/h"); axes[1].set_ylabel("WAPE/%"); axes[1].set_title("24小时递归预测误差")
    axes[1].grid(axis="y", alpha=.3)
    fig.savefig(FIG_DIR / "q1_stability_window_horizon.png", dpi=450, bbox_inches="tight", facecolor="white")
    plt.close(fig)

    audit = {
        "model": FORMAL_MODEL,
        "three_layers": ["region_tasktype_group_error", "training_window", "recursive_horizon"],
        "max_group_wape": float(group.WAPE.max()),
        "training_window_wape_range": [float(windows.WAPE.min()), float(windows.WAPE.max())],
        "horizon_wape_range": [float(horizon.WAPE.min()), float(horizon.WAPE.max())],
        "boundary": "窗口检验仅改变训练样本有效窗口；递归预测仍严格只使用预测起点前可观测历史。",
    }
    (AUDIT_DIR / "q1_stability_audit.json").write_text(json.dumps(audit, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(audit, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
