# CUMCM 2022 C Reproduction Closure Report

- Created: 2026-05-26
- Source case: `02_knowledge_base/01_case_studies/CUMCM_2022_C_case_study.md`
- Contract: `02_knowledge_base/07_official_guidance/source_packets/CUMCM_2022_C_reproduction_completion_contract.md`
- Reproduction command recorded in prior maturity review: `python 05_scripts/reproduce_cumcm_2022_c_minimal.py`
- Output directory: `06_outputs/tables/cumcm_2022_c_minimal_reproduction/`
- Current maturity decision: stronger `validated_reference`; not yet `stable_pipeline` or Skill rule.

## 1. Closure Judgment

| Item | Judgment |
|---|---|
| Official workbook schema audit | closed for baseline workflow |
| Row-sum and invalid-row audit | closed for baseline workflow |
| Compositional preprocessing contract | partially closed; zero replacement and CLR are recorded |
| Baseline classifier report | closed for baseline workflow |
| Unknown-sample prediction interface | closed for baseline workflow |
| Clustering and association outputs | partially closed; baseline outputs exist |
| Artifact manifest | closed |
| C155 exact numerical reproduction | not closed |
| Skill upgrade readiness | not ready |

## 2. Artifact Inventory

| Artifact | Role |
|---|---|
| `data_audit_summary.csv` | workbook and data validity summary |
| `known_sample_audit.csv` | known-sample row-sum and validity audit |
| `zero_replacement_table.csv` | preprocessing support for compositional transformation |
| `classification_metrics.csv` | baseline classifier evidence |
| `feature_importance.csv` | baseline feature explanation |
| `unknown_predictions.csv` | Sheet 3 prediction interface output |
| `subclass_clustering_labels.csv` | subclass clustering assignment output |
| `subclass_clustering_summary.csv` | cluster summary output |
| `association_top_pairs.csv` | transformed association comparison support |
| `artifact_manifest.csv` | output traceability |
| `reproduction_report.md` | baseline reproduction report |

## 3. Contract Check

| Contract requirement | Status | Evidence | Remaining gap |
|---|---|---|---|
| workbook schema audit | complete | `data_audit_summary.csv`; `known_sample_audit.csv` | none for baseline |
| preprocessing contract | partial | `zero_replacement_table.csv`; reproduction report | needs reusable explanation of zero handling alternatives before template proposal |
| baseline classifier report | complete | `classification_metrics.csv`; `feature_importance.csv` | high metrics must remain bounded |
| unknown-sample prediction table | complete | `unknown_predictions.csv` | labels are baseline outputs, not C155 truth |
| clustering stability report | partial | clustering labels and summary | needs perturbation or alternative cluster-count comparison |
| association comparison | partial | `association_top_pairs.csv` | raw-vs-transformed warning should be summarized before checklist proposal |
| artifact manifest | complete | `artifact_manifest.csv` | none for baseline |

## 4. Reproduction Boundary

This closure does not reproduce:

1. C155's exact decision-tree thresholds;
2. C155's exact unknown-sample labels;
3. C155's exact weathering restoration equations;
4. C155's grey relational matrix;
5. C155's appendix code.

The reliable claim is narrower:

```text
The official attachment can support a runnable baseline workflow that audits
composition validity, applies consistent preprocessing, runs classification,
passes unknown samples through the same interface, and exports traceable artifacts.
```

## 5. Promotion Decision

This case can now support:

1. a future compositional-data reproduction checklist proposal;
2. a future classifier-to-unknown-interface template candidate;
3. a future validation warning about perfect metrics and small samples.

It still cannot support:

1. `SKILL.md` update;
2. new Skill creation;
3. default use of grey relational analysis;
4. exact numerical benchmark claims.

## 6. Next Evidence Needed

Before asking `skill-evolution-manager` for a support-layer proposal, add:

1. feature-set or perturbation sensitivity table;
2. raw-vs-transformed association comparison note;
3. short failure example showing what goes wrong with inconsistent preprocessing.
