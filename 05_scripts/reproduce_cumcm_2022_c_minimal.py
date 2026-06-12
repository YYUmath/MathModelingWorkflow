"""Minimal reproducible baseline for CUMCM 2022 C.

This script is not a reproduction of C155's exact paper results. It rebuilds a
small, auditable workflow from the official attachment:

official xlsx audit -> compositional preprocessing -> baseline classification
-> unknown-sample prediction -> subclass clustering and association summaries.
"""

from __future__ import annotations

import json
import math
import re
from dataclasses import dataclass
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, silhouette_score
from sklearn.model_selection import StratifiedKFold, cross_val_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier, export_text


RANDOM_SEED = 20260525
VALID_SUM_MIN = 85.0
VALID_SUM_MAX = 105.0
ZERO_EPSILON = 1e-6


@dataclass(frozen=True)
class Paths:
    repo_root: Path
    input_xlsx: Path
    output_dir: Path

    @classmethod
    def from_repo_root(cls, repo_root: Path) -> "Paths":
        input_xlsx = repo_root / "00_raw_papers" / "CUMCM_2022_C" / "C_attachment.xlsx"
        if not input_xlsx.exists():
            input_xlsx = (
                repo_root
                / "00_raw_papers"
                / "CUMCM_2022_C"
                / "problem_attachment_cn"
                / "附件.xlsx"
            )
        return cls(
            repo_root=repo_root,
            input_xlsx=input_xlsx,
            output_dir=repo_root
            / "06_outputs"
            / "tables"
            / "cumcm_2022_c_minimal_reproduction",
        )


def normalize_artifact_id(value: object) -> str:
    text = "" if pd.isna(value) else str(value).strip()
    match = re.search(r"\d+", text)
    if match:
        return str(int(match.group(0)))
    return text


def ensure_output_dir(path: Path) -> None:
    path.mkdir(parents=True, exist_ok=True)


def write_csv(df: pd.DataFrame, path: Path) -> None:
    df.to_csv(path, index=False, encoding="utf-8-sig")


def component_columns(sheet2: pd.DataFrame) -> list[str]:
    return list(sheet2.columns[1:])


def numeric_component_frame(df: pd.DataFrame, columns: list[str]) -> pd.DataFrame:
    numeric = df.loc[:, columns].apply(pd.to_numeric, errors="coerce")
    return numeric.fillna(0.0)


def closure_matrix(values: pd.DataFrame) -> pd.DataFrame:
    row_sums = values.sum(axis=1)
    if (row_sums <= 0).any():
        bad_rows = list(values.index[row_sums <= 0])
        raise ValueError(f"Component rows with non-positive sums cannot be normalized: {bad_rows}")
    return values.div(row_sums, axis=0)


def zero_replacement_values(combined_closed: pd.DataFrame) -> pd.Series:
    replacements = {}
    for col in combined_closed.columns:
        positive = combined_closed.loc[combined_closed[col] > 0, col]
        replacements[col] = max(float(positive.min()) / 2.0, ZERO_EPSILON) if len(positive) else ZERO_EPSILON
    return pd.Series(replacements)


def clr_transform(closed: pd.DataFrame, replacements: pd.Series) -> pd.DataFrame:
    replaced = closed.copy()
    for col in replaced.columns:
        replaced.loc[replaced[col] <= 0, col] = replacements[col]
    replaced = replaced.div(replaced.sum(axis=1), axis=0)
    logs = np.log(replaced)
    clr = logs.sub(logs.mean(axis=1), axis=0)
    return clr


def build_known_dataset(
    metadata: pd.DataFrame,
    sheet2: pd.DataFrame,
    comp_cols: list[str],
) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    meta = metadata.copy()
    meta["artifact_key"] = meta["文物编号"].map(normalize_artifact_id)

    known = sheet2.copy()
    known["artifact_key"] = known["文物采样点"].map(normalize_artifact_id)
    known_components = numeric_component_frame(known, comp_cols)
    known["component_sum"] = known_components.sum(axis=1)
    known["valid_by_official_sum_rule"] = known["component_sum"].between(VALID_SUM_MIN, VALID_SUM_MAX)

    merged = known.merge(
        meta[["artifact_key", "纹饰", "类型", "颜色", "表面风化"]],
        on="artifact_key",
        how="left",
        suffixes=("", "_metadata"),
    )
    audit = merged[
        [
            "文物采样点",
            "artifact_key",
            "类型",
            "表面风化",
            "component_sum",
            "valid_by_official_sum_rule",
        ]
    ].copy()
    model_mask = merged["valid_by_official_sum_rule"] & merged["类型"].notna()
    model_rows = merged.loc[model_mask].reset_index(drop=True)
    model_components = known_components.loc[model_mask].reset_index(drop=True)
    return model_rows, model_components, audit


def build_unknown_dataset(sheet3: pd.DataFrame, comp_cols: list[str]) -> tuple[pd.DataFrame, pd.DataFrame]:
    unknown = sheet3.copy()
    unknown_components = numeric_component_frame(unknown, comp_cols)
    unknown["component_sum"] = unknown_components.sum(axis=1)
    return unknown, unknown_components


def choose_classifier(
    x: pd.DataFrame,
    y: pd.Series,
) -> tuple[str, object, pd.DataFrame]:
    classifiers: list[tuple[str, object]] = [
        (
            "decision_tree_depth3",
            DecisionTreeClassifier(max_depth=3, random_state=RANDOM_SEED),
        ),
        (
            "logistic_regression_balanced",
            make_pipeline(
                StandardScaler(),
                LogisticRegression(
                    max_iter=5000,
                    class_weight="balanced",
                    random_state=RANDOM_SEED,
                ),
            ),
        ),
    ]

    class_counts = y.value_counts()
    min_class_count = int(class_counts.min())
    n_splits = min(5, min_class_count)
    metrics = []

    for name, clf in classifiers:
        fitted = clf.fit(x, y)
        train_pred = fitted.predict(x)
        train_accuracy = accuracy_score(y, train_pred)

        cv_mean = math.nan
        cv_std = math.nan
        if n_splits >= 2:
            cv = StratifiedKFold(n_splits=n_splits, shuffle=True, random_state=RANDOM_SEED)
            scores = cross_val_score(clf, x, y, cv=cv, scoring="accuracy")
            cv_mean = float(scores.mean())
            cv_std = float(scores.std(ddof=0))

        metrics.append(
            {
                "model": name,
                "n_samples": len(y),
                "class_counts": json.dumps(class_counts.to_dict(), ensure_ascii=False),
                "train_accuracy": float(train_accuracy),
                "cv_splits": n_splits if n_splits >= 2 else 0,
                "cv_accuracy_mean": cv_mean,
                "cv_accuracy_std": cv_std,
            }
        )

    metric_df = pd.DataFrame(metrics)
    metric_df["selection_score"] = metric_df["cv_accuracy_mean"].fillna(metric_df["train_accuracy"])
    metric_df = metric_df.sort_values(
        by=["selection_score", "model"],
        ascending=[False, True],
    ).reset_index(drop=True)
    selected_name = str(metric_df.loc[0, "model"])
    selected = dict(classifiers)[selected_name].fit(x, y)
    return selected_name, selected, metric_df.drop(columns=["selection_score"])


def classifier_feature_table(model_name: str, model: object, feature_names: list[str]) -> pd.DataFrame:
    if model_name == "decision_tree_depth3":
        importances = model.feature_importances_
        return pd.DataFrame(
            {
                "feature": feature_names,
                "importance": importances,
            }
        ).sort_values(by="importance", ascending=False)

    logistic = model.named_steps["logisticregression"]
    coefficients = logistic.coef_
    if coefficients.shape[0] == 1:
        rows = [
            {
                "feature": feature,
                "importance": abs(float(coef)),
                "coefficient": float(coef),
            }
            for feature, coef in zip(feature_names, coefficients[0])
        ]
    else:
        rows = []
        for class_label, class_coef in zip(logistic.classes_, coefficients):
            for feature, coef in zip(feature_names, class_coef):
                rows.append(
                    {
                        "class": class_label,
                        "feature": feature,
                        "importance": abs(float(coef)),
                        "coefficient": float(coef),
                    }
                )
    return pd.DataFrame(rows).sort_values(by="importance", ascending=False)


def classifier_classes(model: object) -> np.ndarray:
    if hasattr(model, "classes_"):
        return model.classes_
    if hasattr(model, "named_steps"):
        return model.named_steps["logisticregression"].classes_
    raise AttributeError("Classifier does not expose classes_.")


def top_features(feature_table: pd.DataFrame, limit: int = 5) -> list[str]:
    return list(feature_table.drop_duplicates("feature").head(limit)["feature"])


def subclass_clustering(
    known_rows: pd.DataFrame,
    x_clr: pd.DataFrame,
    selected_features: list[str],
) -> tuple[pd.DataFrame, pd.DataFrame]:
    label_rows = []
    summary_rows = []
    for glass_type in sorted(known_rows["类型"].dropna().unique()):
        mask = known_rows["类型"] == glass_type
        subset = x_clr.loc[mask.to_numpy(), selected_features]
        if len(subset) < 4:
            summary_rows.append(
                {
                    "type": glass_type,
                    "n_samples": len(subset),
                    "n_clusters": 0,
                    "silhouette": math.nan,
                    "note": "too few samples for k=2 baseline clustering",
                }
            )
            continue
        clustering = KMeans(n_clusters=2, n_init=20, random_state=RANDOM_SEED)
        labels = clustering.fit_predict(subset)
        silhouette = math.nan
        if len(set(labels)) > 1 and min(np.bincount(labels)) >= 2:
            silhouette = float(silhouette_score(subset, labels))
        summary_rows.append(
            {
                "type": glass_type,
                "n_samples": len(subset),
                "n_clusters": 2,
                "silhouette": silhouette,
                "note": "baseline only; not C155 subclass reproduction",
            }
        )
        for sample, label in zip(known_rows.loc[mask, "文物采样点"], labels):
            label_rows.append(
                {
                    "sample": sample,
                    "type": glass_type,
                    "baseline_cluster": int(label),
                }
            )
    return pd.DataFrame(label_rows), pd.DataFrame(summary_rows)


def association_top_pairs(
    known_rows: pd.DataFrame,
    raw_closed: pd.DataFrame,
    clr_values: pd.DataFrame,
    top_n: int = 10,
) -> pd.DataFrame:
    rows = []
    for glass_type in sorted(known_rows["类型"].dropna().unique()):
        mask = known_rows["类型"] == glass_type
        for space_name, matrix in [("raw_closed", raw_closed), ("clr", clr_values)]:
            subset = matrix.loc[mask.to_numpy()]
            corr = subset.corr().replace([np.inf, -np.inf], np.nan)
            for i, left in enumerate(corr.columns):
                for right in corr.columns[i + 1 :]:
                    value = corr.loc[left, right]
                    if pd.isna(value):
                        continue
                    rows.append(
                        {
                            "type": glass_type,
                            "space": space_name,
                            "component_a": left,
                            "component_b": right,
                            "correlation": float(value),
                            "abs_correlation": abs(float(value)),
                        }
                    )
    result = pd.DataFrame(rows)
    if result.empty:
        return result
    return (
        result.sort_values(["type", "space", "abs_correlation"], ascending=[True, True, False])
        .groupby(["type", "space"], as_index=False)
        .head(top_n)
        .reset_index(drop=True)
    )


def write_report(
    path: Path,
    selected_model: str,
    tree_text: str | None,
    output_files: list[Path],
) -> None:
    lines = [
        "# CUMCM 2022 C Minimal Reproduction Report",
        "",
        "This is a baseline reproduction workflow built from the official attachment.",
        "It does not claim to reproduce C155's exact decision-tree thresholds, clustering labels, grey relational matrix, or sensitivity intervals.",
        "",
        "## Model",
        "",
        f"- selected baseline classifier: `{selected_model}`",
        f"- random seed: `{RANDOM_SEED}`",
        "- preprocessing: official row-sum validity filter, closure normalization, per-component zero replacement, CLR transform",
        "",
        "## Output Files",
        "",
    ]
    for output_file in output_files:
        lines.append(f"- `{output_file.as_posix()}`")
    if tree_text:
        lines.extend(
            [
                "",
                "## Decision Tree Text (CLR Feature Space)",
                "",
                "```text",
                tree_text,
                "```",
            ]
        )
    lines.extend(
        [
            "",
            "## Boundary",
            "",
            "- OCR appendix code is not used as runnable source.",
            "- Numerical agreement with C155 is not asserted.",
            "- High baseline accuracy is treated as a separability signal, not as proof of generalization.",
            "- This run can support `candidate -> validated_reference` discussion, not a stable Skill rule.",
        ]
    )
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> None:
    repo_root = Path(__file__).resolve().parents[1]
    paths = Paths.from_repo_root(repo_root)
    if not paths.input_xlsx.exists():
        raise FileNotFoundError(f"Official attachment not found: {paths.input_xlsx}")
    ensure_output_dir(paths.output_dir)

    metadata = pd.read_excel(paths.input_xlsx, sheet_name="表单1")
    sheet2 = pd.read_excel(paths.input_xlsx, sheet_name="表单2")
    sheet3 = pd.read_excel(paths.input_xlsx, sheet_name="表单3")
    comp_cols = component_columns(sheet2)

    known_rows, known_components, known_audit = build_known_dataset(metadata, sheet2, comp_cols)
    unknown_rows, unknown_components = build_unknown_dataset(sheet3, comp_cols)

    known_closed = closure_matrix(known_components)
    unknown_closed = closure_matrix(unknown_components)
    combined_closed = pd.concat([known_closed, unknown_closed], ignore_index=True)
    replacements = zero_replacement_values(combined_closed)
    known_clr = clr_transform(known_closed, replacements)
    unknown_clr = clr_transform(unknown_closed, replacements)

    y = known_rows["类型"].astype(str)
    selected_model, classifier, metrics = choose_classifier(known_clr, y)
    unknown_pred = classifier.predict(unknown_clr)
    probabilities = classifier.predict_proba(unknown_clr)
    classes = classifier_classes(classifier)
    probability_df = pd.DataFrame(
        probabilities,
        columns=[f"prob_{label}" for label in classes],
    )
    unknown_predictions = pd.concat(
        [
            unknown_rows[["文物编号", "表面风化", "component_sum"]].reset_index(drop=True),
            pd.Series(unknown_pred, name="predicted_type"),
            probability_df,
        ],
        axis=1,
    )

    feature_table = classifier_feature_table(selected_model, classifier, comp_cols)
    selected_features = top_features(feature_table, limit=5)
    cluster_labels, cluster_summary = subclass_clustering(known_rows, known_clr, selected_features)
    association_pairs = association_top_pairs(known_rows, known_closed, known_clr)

    audit_summary = pd.DataFrame(
        [
            {"item": "input_xlsx", "value": paths.input_xlsx.as_posix()},
            {"item": "metadata_rows", "value": len(metadata)},
            {"item": "sheet2_rows", "value": len(sheet2)},
            {"item": "sheet3_rows", "value": len(sheet3)},
            {"item": "sheet2_valid_rows", "value": int(known_audit["valid_by_official_sum_rule"].sum())},
            {"item": "sheet2_invalid_rows", "value": int((~known_audit["valid_by_official_sum_rule"]).sum())},
            {"item": "model_rows_after_type_merge", "value": len(known_rows)},
            {"item": "component_count", "value": len(comp_cols)},
            {"item": "random_seed", "value": RANDOM_SEED},
        ]
    )
    zero_table = pd.DataFrame(
        {
            "component": replacements.index,
            "replacement_proportion": replacements.values,
        }
    )

    output_files = [
        paths.output_dir / "data_audit_summary.csv",
        paths.output_dir / "known_sample_audit.csv",
        paths.output_dir / "zero_replacement_table.csv",
        paths.output_dir / "classification_metrics.csv",
        paths.output_dir / "feature_importance.csv",
        paths.output_dir / "unknown_predictions.csv",
        paths.output_dir / "subclass_clustering_labels.csv",
        paths.output_dir / "subclass_clustering_summary.csv",
        paths.output_dir / "association_top_pairs.csv",
        paths.output_dir / "artifact_manifest.csv",
        paths.output_dir / "reproduction_report.md",
    ]

    write_csv(audit_summary, output_files[0])
    write_csv(known_audit, output_files[1])
    write_csv(zero_table, output_files[2])
    write_csv(metrics, output_files[3])
    write_csv(feature_table, output_files[4])
    write_csv(unknown_predictions, output_files[5])
    write_csv(cluster_labels, output_files[6])
    write_csv(cluster_summary, output_files[7])
    write_csv(association_pairs, output_files[8])

    manifest = pd.DataFrame(
        {
            "artifact": [path.name for path in output_files],
            "path": [path.as_posix() for path in output_files],
            "role": [
                "audit summary",
                "known sample validity and metadata merge audit",
                "CLR zero replacement record",
                "baseline classifier metrics",
                "baseline classifier feature importance",
                "unknown sample baseline predictions",
                "baseline subclass cluster labels",
                "baseline subclass cluster summary",
                "raw vs CLR association top pairs",
                "artifact manifest",
                "human-readable reproduction report",
            ],
        }
    )
    write_csv(manifest, output_files[9])

    tree_text = None
    if selected_model == "decision_tree_depth3":
        tree_text = export_text(classifier, feature_names=comp_cols)
    write_report(output_files[10], selected_model, tree_text, output_files)

    print(f"input: {paths.input_xlsx}")
    print(f"output_dir: {paths.output_dir}")
    print(f"selected_model: {selected_model}")
    print(f"known_rows_for_model: {len(known_rows)}")
    print(f"unknown_rows: {len(unknown_rows)}")
    print(f"artifacts: {len(output_files)}")


if __name__ == "__main__":
    main()
