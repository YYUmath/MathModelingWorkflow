from pathlib import Path

import numpy as np
import pandas as pd

from feasibility_models import PolynomialRidge
from run_stage6_8_feasibility import FEATURES, TARGETS, load_data, metrics, model_factories


PROJECT = Path(__file__).resolve().parents[1]
TABLE_DIR = PROJECT / "07_tables"
AUDIT_DIR = PROJECT / "09_audit"


def markdown_table(frame):
    formatted = frame.copy()
    for column in formatted.select_dtypes(include=[np.number]).columns:
        formatted[column] = formatted[column].map(lambda value: f"{value:.6g}")
    headers = [str(column) for column in formatted.columns]
    lines = [
        "| " + " | ".join(headers) + " |",
        "| " + " | ".join(["---"] * len(headers)) + " |",
    ]
    lines.extend("| " + " | ".join(map(str, row)) + " |" for row in formatted.to_numpy())
    return "\n".join(lines)


def predict_split(data, target, train_mask, test_mask):
    x_train = data.loc[train_mask, FEATURES].to_numpy(float)
    y_train = data.loc[train_mask, target].to_numpy(float)
    x_test = data.loc[test_mask, FEATURES].to_numpy(float)
    y_test = data.loc[test_mask, target].to_numpy(float)
    model = PolynomialRidge(degree=3, ridge=1e-4).fit(x_train, y_train)
    scale = float(data[target].max() - data[target].min())
    return metrics(y_test, model.predict(x_test), scale)


def level_holdout_tests(data):
    rows = []
    for target in TARGETS:
        for feature in FEATURES:
            levels = sorted(data[feature].unique())
            for level_index, level in enumerate(levels):
                test_mask = data[feature] == level
                train_mask = ~test_mask
                result = predict_split(data, target, train_mask, test_mask)
                holdout_type = "boundary_extrapolation" if level_index in (0, len(levels) - 1) else "internal_layer_interpolation"
                rows.append(
                    {
                        "target": target,
                        "held_feature": feature,
                        "held_level": level,
                        "holdout_type": holdout_type,
                        "test_count": int(test_mask.sum()),
                        **result,
                    }
                )
    return pd.DataFrame(rows)


def strict_model_comparison(data):
    rows = []
    factories = model_factories()
    for target in TARGETS:
        scale = float(data[target].max() - data[target].min())
        for model_name, factory in factories.items():
            truths = []
            predictions = []
            for feature in FEATURES:
                levels = sorted(data[feature].unique())
                for level in levels[1:-1]:
                    test_mask = data[feature] == level
                    train_mask = ~test_mask
                    x_train = data.loc[train_mask, FEATURES].to_numpy(float)
                    y_train = data.loc[train_mask, target].to_numpy(float)
                    x_test = data.loc[test_mask, FEATURES].to_numpy(float)
                    model = factory().fit(x_train, y_train)
                    truths.extend(data.loc[test_mask, target].to_numpy(float))
                    predictions.extend(model.predict(x_test))
            result = metrics(np.asarray(truths), np.asarray(predictions), scale)
            rows.append({"target": target, "model": model_name, **result})
    return pd.DataFrame(rows)


def corner_block_tests(data):
    rows = []
    cases = [
        ("high_a_high_b", (data["pin_width_ratio"] >= 0.20) & (data["manifold_depth_ratio"] >= 4.0)),
        ("high_a_high_n", (data["pin_width_ratio"] >= 0.20) & (data["pin_rows"] >= 8)),
        ("high_b_high_n", (data["manifold_depth_ratio"] >= 4.0) & (data["pin_rows"] >= 8)),
        ("high_all", (data["pin_width_ratio"] >= 0.20) & (data["manifold_depth_ratio"] >= 4.0) & (data["pin_rows"] >= 8)),
    ]
    for target in TARGETS:
        for case_name, test_mask in cases:
            result = predict_split(data, target, ~test_mask, test_mask)
            rows.append(
                {
                    "target": target,
                    "held_block": case_name,
                    "test_count": int(test_mask.sum()),
                    **result,
                }
            )
    return pd.DataFrame(rows)


def polynomial_structure_check(data):
    x = data[FEATURES].to_numpy(float)
    rows = []
    for target in TARGETS:
        y = data[target].to_numpy(float)
        scale = float(y.max() - y.min())
        for degree in (1, 2, 3, 4):
            model = PolynomialRidge(degree=degree, ridge=1e-12).fit(x, y)
            result = metrics(y, model.predict(x), scale)
            rows.append({"target": target, "degree": degree, **result})
    return pd.DataFrame(rows)


def precision_check(data):
    rows = []
    for target in TARGETS:
        values = data[target].to_numpy(float)
        for decimals in range(3, 11):
            if np.allclose(values, np.round(values, decimals), rtol=0, atol=5e-13):
                rows.append(
                    {
                        "target": target,
                        "minimum_decimal_places_consistent_with_values": decimals,
                        "unique_values": int(data[target].nunique()),
                    }
                )
                break
    return pd.DataFrame(rows)


def main():
    TABLE_DIR.mkdir(parents=True, exist_ok=True)
    AUDIT_DIR.mkdir(parents=True, exist_ok=True)
    _, data = load_data()

    level_results = level_holdout_tests(data)
    strict_comparison = strict_model_comparison(data)
    block_results = corner_block_tests(data)
    structure = polynomial_structure_check(data)
    precision = precision_check(data)

    level_results.to_csv(TABLE_DIR / "q2_prediction_realism_level_holdout.csv", index=False)
    strict_comparison.to_csv(TABLE_DIR / "q2_prediction_realism_strict_model_comparison.csv", index=False)
    block_results.to_csv(TABLE_DIR / "q2_prediction_realism_corner_blocks.csv", index=False)
    structure.to_csv(TABLE_DIR / "q2_prediction_realism_polynomial_structure.csv", index=False)
    precision.to_csv(TABLE_DIR / "q2_prediction_realism_precision.csv", index=False)

    summary = level_results.groupby(["target", "holdout_type"])["nrmse"].agg(["mean", "max"]).reset_index()
    summary.to_csv(TABLE_DIR / "q2_prediction_realism_summary.csv", index=False)

    lines = [
        "# Q2 代理模型预测效果真实性压力测试",
        "",
        "## 核心判断",
        "",
        "- 当前极低误差主要说明附件数据在给定全因子设计域内高度规则，不代表真实制造、工况扰动或设计域外预测同样精确。",
        "- 随机交叉验证属于域内插值，测试点通常被相邻网格训练点包围，因此会给出偏乐观但并非错误的结果。",
        "- 完整参数层和角落块留出更接近新结构预测；应以这些结果界定代理模型的可信使用范围。",
        "",
        "## 完整参数层留出 NRMSE 汇总",
        "",
        markdown_table(summary),
        "",
        "## 角落块留出 NRMSE",
        "",
        markdown_table(block_results[["target", "held_block", "test_count", "nrmse", "r2"]]),
        "",
        "## 全内部参数层留出下的候选模型比较",
        "",
        markdown_table(strict_comparison[["target", "model", "nrmse", "r2", "mae"]]),
        "",
        "## 多项式结构检查",
        "",
        markdown_table(structure[["target", "degree", "nrmse", "r2", "mae"]]),
        "",
        "## 使用边界",
        "",
        "1. 可将重复交叉验证结果表述为附件设计域内插值精度。",
        "2. 不应将其表述为真实芯片实验预测精度或设计域外泛化精度。",
        "3. 奇数排数、边界附近和结构扰动场景应携带更严格验证误差或额外安全裕度。",
    ]
    (AUDIT_DIR / "q2_prediction_realism_audit.md").write_text("\n".join(lines), encoding="utf-8")


if __name__ == "__main__":
    main()
