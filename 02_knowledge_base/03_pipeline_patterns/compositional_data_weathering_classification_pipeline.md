# Compositional Data Weathering Classification Pipeline

| Field | Value |
|---|---|
| pipeline_id | compositional_data_weathering_classification_pipeline |
| source_case | `02_knowledge_base/01_case_studies/CUMCM_2022_C_case_study.md` |
| contest | CUMCM |
| maturity | validated_reference |
| evidence_count | 1 |
| source_cases | `CUMCM_2022_C_case_study` |
| validation_evidence | `06_outputs/mock_judging_2022_abc_first_pass.md`; `06_outputs/tables/cumcm_2022_c_minimal_reproduction/reproduction_report.md` |
| should_update_after_more_cases | yes, before `reusable_template` or `stable_pipeline` promotion |

## 1. Why This Pattern Is Worth Storing

This pipeline captures a reusable composition-aware data-analysis chain:

```text
official workbook audit
-> component-sum validity and transformation
-> weathering/type relation analysis
-> weathering restoration under unpaired-data assumptions
-> type classification and subclass clustering
-> unknown-sample identification
-> composition-aware association analysis
```

The pattern is useful when a problem combines percentage-composition data, degradation/weathering effects, classification, clustering, and association analysis.

## 2. Applicable Problem Features

Use this pattern when:

1. variables are component proportions or percentages;
2. the problem gives an official validity rule for component sums;
3. sample categories are partly known and unknown samples must be identified;
4. degradation, weathering, or process effects shift observed composition;
5. association analysis among components is required.

## 3. Unsuitable Problems

Do not use this pattern when:

1. variables are independent absolute quantities;
2. no component closure or proportional constraint exists;
3. the task is pure forecasting or resource optimization;
4. unknown samples do not share the same feature schema as known samples;
5. weathering/restoration lacks any defensible grouping assumption.

## 4. Recommended Main Pipeline

```text
1. Source workbook and schema audit
2. Component-sum validity filtering
3. Missing-value and zero-handling rule
4. Normalization and CLR/ILR or other composition-aware transformation
5. Weathering-factor association analysis
6. Weathered vs unweathered composition comparison
7. Pre-weathering restoration with explicit unpaired-data assumptions
8. Supervised type classifier with evaluation
9. Variable selection and unsupervised subclass clustering
10. Unknown-sample prediction through the same preprocessing/classifier interface
11. Composition-aware component association analysis
12. Sensitivity, stability, and limitation reporting
```

## 5. Conservative Route

| Stage | Method | Advantage | Risk |
|---|---|---|---|
| Preprocessing | Official validity rule, normalization, simple zero handling, CLR where valid | Traceable and official-aligned | Zero handling must be justified. |
| Weathering relation | Fisher/Yates/chi-square plus descriptive transformed statistics | Easy to audit | Small samples limit significance claims. |
| Classification | Simple decision tree or logistic model with cross-check | Interpretable | Perfect metrics can be misleading. |
| Subclassification | k-means or hierarchical clustering after variable selection | Explainable | Variable selection can dominate result. |
| Association | Transformed-space correlation plus caveat | Official-aligned | May miss nonlinear relationships. |

## 6. Moderate Innovation Route

| Stage | Method | Advantage | Risk |
|---|---|---|---|
| Preprocessing | ILR/CLR with explicit zero replacement and inverse transform | Stronger statistical basis | More explanation needed. |
| Weathering restoration | Distribution matching with bootstrap uncertainty | Honest uncertainty | Requires careful implementation. |
| Classification | Random forest or PLS-DA with feature importance | Handles nonlinear patterns | Less transparent than a small tree. |
| Subclassification | Feature-selection loop plus cluster metrics | Better stability evidence | More moving parts. |
| Association | Spearman/distance correlation or composition-aware covariance | Broader relationship view | Harder to present concisely. |

## 7. High-risk High-reward Route

| Stage | Method | Advantage | Risk |
|---|---|---|---|
| Preprocessing | Full compositional-data statistical framework | Rigorous | Too advanced for time-limited contest writing. |
| Restoration | Bayesian or Dirichlet-style distribution model | Uncertainty-aware | Strong assumptions and implementation burden. |
| Classification | Ensemble plus calibrated probabilities | Strong predictive presentation | Overkill on small samples. |
| Association | Network inference for compositional data | Rich interpretation | Easy to overclaim. |

## 8. Subproblem-to-stage Mapping

| Subproblem role | Pipeline stage | Input | Output |
|---|---|---|---|
| Q1 factor relation | association tests | Sheet 1 metadata | weathering-type/color/decoration relation |
| Q1 composition pattern | transformed descriptive statistics | Sheet 1 + Sheet 2 | weathering composition differences |
| Q1 restoration | distribution matching | weathered and unweathered groups | predicted pre-weathering composition |
| Q2 classification | supervised classifier | known labeled samples | type rule and feature importance |
| Q2 subclassification | variable selection and clustering | type-separated samples | subclass labels and interpretation |
| Q3 identification | classifier reuse | Sheet 3 unknown samples | predicted type labels |
| Q4 association | transformed association analysis | type-separated component matrix | association differences |

## 9. Model Interface Table

| Previous stage | Output | Next stage | Interface requirement |
|---|---|---|---|
| Workbook audit | valid component matrix | preprocessing | official validity rule and row-removal log |
| Preprocessing | transformed component matrix | all models | identical handling for known and unknown samples |
| Weathering analysis | weathering effect assumptions | restoration | state unpaired-data limitation |
| Type classifier | trained rule | unknown identification | same features and transformation |
| Variable selection | selected variables | subclass clustering | explain why selected variables define distances |
| Association model | association matrix | paper conclusion | account for compositional closure |

## 10. Risks of Blind Imitation

1. Treating percentages as independent raw variables.
2. Applying log-ratio transforms without zero handling.
3. Deleting valid data beyond the official rule.
4. Claiming paired weathering prediction without paired data.
5. Reporting perfect classifier metrics without small-sample caution.
6. Using clustering without variable-selection and cluster-count justification.
7. Using raw Pearson correlation on closed composition data.

## 11. Minimum Feasibility Test

Before using this route formally:

1. inspect workbook sheets and row-sum validity;
2. create a transformed component matrix and verify inverse-transform sums;
3. reproduce one factor association test;
4. train a simple classifier with reproducible split or cross-validation;
5. apply identical preprocessing to unknown samples;
6. run at least one clustering stability check;
7. compare raw and transformed association summaries.

## 12. Maturity Note

This pattern is a validated reference, not a stable pipeline.

Validation evidence:

1. one official-source case study: `CUMCM_2022_C_case_study`;
2. one mock-judging pass: `06_outputs/mock_judging_2022_abc_first_pass.md`;
3. one minimal baseline reproduction run from the official attachment: `06_outputs/tables/cumcm_2022_c_minimal_reproduction/reproduction_report.md`.

This supports using the pattern as a reviewed route reference with caveats. It does not support promotion to `reusable_template`, `stable_pipeline`, or `SKILL.md` rule until additional cases or project reuse confirm the pattern and a reusable checklist/script/template is approved.
