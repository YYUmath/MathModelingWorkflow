# CUMCM 2022 C Official Guidance Note

## 1. Source Metadata

| Field | Value |
|---|---|
| Source title | 2022 全国大学生数学建模竞赛 C 题讲评：古代玻璃制品的成分分析与鉴别 |
| Source organization | China University Student Online / CUMCM official release channel |
| Lecturer | Deng Minghua, Peking University |
| URL | `https://dxs.moe.gov.cn/zx/a/hd_sxjm_sxjmstjp_2022sxjmstjp/230404/1834982.shtml` |
| Local OCR | `00_raw_papers/CUMCM_2022_C/official_guidance_C_ocr.txt` |
| Access date | 2026-05-25 |
| Source type | official post-contest guidance / judging commentary |
| Confidence | medium-high; section-level guidance is readable, while exact code-like tables and formulas remain OCR-sensitive |

## 2. Official Modeling Emphasis

The guidance identifies the data as compositional data. Although measurement error means the component sum is not exactly 100%, the problem explicitly states a valid range and the analysis should respect the constant-sum constraint.

Important official points:

1. conventional statistics can fail on compositional data because of the constant-sum constraint and induced collinearity;
2. transformations such as CLR or ILR can move the data from simplex space into Euclidean space before using conventional models;
3. weathering-restoration prediction lacks paired pre-weathering and post-weathering observations, so it is a distribution-matching problem under strong assumptions;
4. Q2 combines supervised classification for high-potassium vs lead-barium and unsupervised subclassification;
5. variable selection strongly affects clustering distance and subclass results;
6. raw Pearson correlation on compositional proportions can be misleading and biased negative.

## 3. Official Problem-Level Guidance

| Subproblem | Official guidance | Transferable lesson |
|---|---|---|
| Q1 | Analyze discrete-factor relationships and weathering/unweathering composition patterns; for weathering restoration, compare weathered and unweathered populations rather than pretending paired samples exist. | Data preprocessing and compositional transformation are part of the model, not cosmetic preprocessing. |
| Q2 | Large-type classification is supervised; subclassification is unsupervised; sensitivity examines stability. | Separate classification, clustering, variable selection, and stability checks. |
| Q3 | Unknown sample identification is a discriminant problem; it can use two-type or four-type framing, but must consider compositional data and stability. | Prediction should reuse a validated classification interface from Q2. |
| Q4 | Component association analysis should account for compositionality; simple correlation only captures linear association and can be distorted. | Correlation or association results need a compositional-data caveat and ideally transformed-space analysis. |

## 4. Official Guidance vs C155 Paper

| Point | Official guidance | C155 paper | Alignment |
|---|---|---|---|
| Compositional data | Emphasizes CLR/ILR and constant-sum constraints. | Uses normalization and CLR-like transformed data for later analysis. | aligned |
| Q1 factor analysis | Notes chi-square conditions and recommends careful handling. | Uses Pearson chi-square where conditions hold and Yates correction where not. | broadly aligned |
| Weathering restoration | Says unpaired data require distribution matching under strong assumptions. | Uses clustering-derived weathering stages and regression/trend shift in transformed space. | aligned but author-specific |
| Q2 classification/subclassification | Supervised classification for type; unsupervised subclassification; variable selection matters. | Uses decision tree for type classification, R-type clustering for variables, Q-type clustering for samples. | aligned |
| Q3 unknown identification | Discriminant problem with sensitivity analysis. | Reuses Q2 decision tree and Q-type clustering cross-check. | aligned as author route |
| Q4 association | Warns raw Pearson correlation on compositional proportions is misleading. | Uses grey relational analysis; official guidance suggests transformed correlation and other association measures. | partially aligned; grey relation should not be generalized without justification |

## 5. Judging and Common Mistakes

| Issue | Official guidance signal | Training implication |
|---|---|---|
| Ignoring compositionality | The guidance calls compositional data the largest feature of the problem. | Any future solution must state how the constant-sum constraint is handled. |
| Over-deleting valid data | Q1 guidance says invalid data should be removed, but avoid deleting valid data. | Data-cleaning cards need validity rules and audit tables. |
| Misusing chi-square | The guidance notes chi-square applicability conditions. | Factor-association tests must include expected-count checks or Fisher/Yates alternatives. |
| Treating weathering prediction as paired supervised learning | The guidance says paired pre/post samples are absent. | Restoration must be framed as distribution matching, not direct supervised prediction. |
| Poor variable selection for clustering | Variable choice changes sample distances and clustering results. | Subclassification must report variable-selection logic and stability. |
| Raw compositional correlation | Proportional data can create misleading negative correlations. | Q4 association cards need a compositional-correlation warning. |

## 6. Reusable Lessons

1. For percentage-composition data, the preprocessing contract is part of the mathematical model.
2. The official valid-data rule should be converted into a reproducible data-cleaning audit before modeling.
3. Classification, subclassification, and unknown identification should be linked by explicit model interfaces.
4. Weathering restoration requires honest assumptions because no paired pre-weathering observations exist.
5. Association analysis on components should be done in a transformed or composition-aware framework, or at least presented with clear limitations.

## 7. What Should Not Be Generalized

1. Do not generalize C155's exact decision-tree thresholds without reproduction.
2. Do not generalize C155's grey relational analysis as the preferred Q4 method.
3. Do not copy C155's weathering-stage regression formulas without checking data and assumptions.
4. Do not update `SKILL.md` from this single case.
