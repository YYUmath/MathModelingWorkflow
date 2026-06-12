---
case_id: CUMCM_2022_C_C155
source_problem_statement: 00_raw_papers/CUMCM_2022_C/CUMCM_2022_C_problem_statement.txt
source_paper: 00_raw_papers/CUMCM_2022_C/C155_official_paper_ocr.txt
source_attachments: 00_raw_papers/CUMCM_2022_C/problem_attachment_cn/附件.xlsx
source_result_files: not_available
source_code_or_supplement: OCR appendix snippets only
competition: CUMCM
year: 2022
problem: C
award: official excellent paper display
domain_tags: [archaeological_glass, compositional_data, chemical_composition]
task_tags: [data_preprocessing, association_analysis, classification, clustering, sensitivity_analysis]
pipeline_tags: [compositional_data_weathering_classification]
transferability: high
risk_of_blind_imitation: high
problem_fit_confidence: high
evidence_confidence: medium-high
analysis_confidence: medium-high
---

# CUMCM 2022 C Full-Problem Case Study

## 0. Input Completeness Check

| Item | Exists? | Readable or verifiable? | Notes |
|---|---|---|---|
| Official problem statement | yes | yes | Official C-problem PDF extracted to `CUMCM_2022_C_problem_statement.txt`; text is readable. |
| Excellent paper | yes | yes, via OCR | C155 official display page contains 41 image pages OCRed with `paddleocr-local`. |
| Attachments or datasets | yes | yes | `附件.xlsx` extracted; workbook schema audited. |
| Official result templates | no | not applicable | C problem provides data attachment but no result template. |
| Paper result files | no | no | No separate submitted support files were found on the official display page. |
| Code or supplementary materials | appendix snippets | OCR only | C155 appendix code is visible but OCR-corrupted; do not treat as runnable source. |
| Text extraction status | mixed | usable | Problem PDF text and workbook data are structured; paper and guidance are image OCR. |
| Scanned paper status | image-based display | medium-high readability | Formulas, tables, and code require image checks before reproduction. |

Scanned-paper note:

- Reading method: official display images downloaded and OCRed with `paddleocr-local`.
- Verifiable page range: C155 pages 1-41; official guidance pages 1-42.
- Unverified content: exact numerical tables, appendix code, and OCR formula details.
- Confidence reduction reason: OCR noise affects dense formulas and code; original submitted support files are unavailable.

## 1. Official Problem Requirements

The official problem asks teams to analyze ancient glass composition data with two known types: high-potassium glass and lead-barium glass. The dataset has compositional characteristics: component percentages should sum to 100%, and rows with component sums between 85% and 105% are considered valid.

| Subproblem | Official requirement | Data source |
|---|---|---|
| Q1 | Analyze the relation between surface weathering and glass type, decoration, color; compare chemical composition patterns with/without weathering by type; predict pre-weathering composition for weathered samples. | Sheet 1 and Sheet 2 |
| Q2 | Analyze classification rules for high-potassium and lead-barium glass; choose suitable chemical components for subclassification; report method, result, rationality, and sensitivity. | Sheet 1 and Sheet 2 |
| Q3 | Identify the type of unknown glass samples in Sheet 3 and analyze sensitivity. | Sheet 3 plus Q2 model |
| Q4 | Analyze component association within different glass types and compare association differences between types. | Sheet 2 and classification results |

Official attachment schema:

| Sheet | Rows x columns | Role |
|---|---:|---|
| `表单1` | 59 x 5 | artifact metadata: ID, decoration, type, color, weathering |
| `表单2` | 70 x 15 | known-sample component percentages |
| `表单3` | 9 x 16 | unknown-sample component percentages and weathering status |

For `表单2`, 69 data rows were audited; 67 satisfy the 85%-105% component-sum rule. Samples `15` and `17` have sums below 85% and match C155's removal decision.

## 2. Paper's Interpretation of the Problem

C155 interprets the problem as compositional-data preprocessing followed by association testing, weathering restoration, supervised classification, unsupervised subclassification, unknown-sample discrimination, and component association analysis.

The paper's route is:

```text
validity filtering and missing-value handling
-> normalization and CLR-like transformation
-> chi-square/Yates factor association tests
-> weathered/unweathered descriptive statistics
-> clustering-derived weathering stages
-> transformed-space trend model for pre-weathering prediction
-> decision-tree classification for high-potassium vs lead-barium
-> R-type variable clustering and Q-type subclass clustering
-> unknown-sample classification and clustering cross-check
-> grey relational analysis for component association
```

C155's route is official-aligned on compositional-data awareness, but exact thresholds, classification results, and sensitivity claims are not independently reproduced.

## 3. Official Problem vs Paper Response

| Official requirement | Paper response | Fully addressed? | Evidence source | Risk |
|---|---|---|---|---|
| Q1 relation between weathering and type/decoration/color | Uses chi-square and Yates-corrected tests; reports weathering related to type, not color or decoration. | mostly | C155 OCR pages 5-10; official guidance pages 9 and 17 | Exact p-values are OCR/paper claims; Fisher exact test is an alternative official route. |
| Q1 weathering/unweathering composition patterns | Groups by type and weathering status; uses descriptive statistics and boxplots. | yes as author route | C155 OCR pages 10-11 | Summary statistics not reproduced. |
| Q1 pre-weathering composition prediction | Uses Q-type clustering to infer weathering stages and transformed-space regression/trend shift. | partially | C155 OCR pages 11-18; official guidance pages 14 and 20 | Official guidance frames this as unpaired distribution matching under strong assumptions; C155's stage model is author-specific. |
| Q2 classification rules and subclassification | Uses decision tree for type classification; R-type clustering for variables and Q-type clustering for subclasses; reports sensitivity. | mostly | C155 OCR pages 18-24; official guidance pages 10 and 21-26 | Decision-tree thresholds and clustering stability are not reproduced. |
| Q3 unknown-sample type identification | Reuses Q2 decision tree and Q-type clustering cross-check. | yes as author route | C155 OCR pages 24-25; official guidance pages 11, 27-28 | Unknown-sample labels should not be trusted until model is reproduced. |
| Q4 component association and type differences | Uses grey relational analysis. | partially | C155 OCR pages 25-29; official guidance pages 12-13 and 29-32 | Official guidance warns raw compositional correlations can mislead; grey relation needs justification. |

## 4. Artifact Verification

| Required artifact | Official template exists? | Paper result file exists? | Body-result consistency verified? | Evidence | Confidence impact |
|---|---|---|---|---|---|
| `附件.xlsx` Sheet 1 | yes | not applicable | schema verified | official attachment | High confidence in metadata availability. |
| `附件.xlsx` Sheet 2 | yes | not applicable | schema and validity counts verified | official attachment | High confidence in data-cleaning boundary. |
| `附件.xlsx` Sheet 3 | yes | not applicable | schema verified | official attachment | High confidence in unknown-sample data availability. |
| C155 paper tables | not a template | no | no | C155 OCR | Numerical claims not reproduced. |
| C155 appendix code | not a template | OCR snippets only | no | C155 OCR appendix | Useful for workflow tracing, not executable evidence. |
| Official guidance | yes | not applicable | not applicable | `CUMCM_2022_C_official_guidance_note.md` | Raises confidence in route-level audit. |

## 5. Evidence Confidence

| Claim or section | Evidence source | Verification status | Confidence | Limitation |
|---|---|---|---|---|
| Official task and workbook schema | Official problem PDF and `附件.xlsx` | verified | high | None beyond workbook interpretation. |
| 85%-105% validity rule and invalid samples | Official statement and workbook audit | verified | high | Only row sums checked; no deeper data cleaning run. |
| C155 uses compositional transformation | C155 OCR and official guidance | readable | medium-high | OCR calls it CLR/alr inconsistently; formula details need image check. |
| C155 decision-tree thresholds | C155 OCR | paper-body claim | medium | Not reproduced. |
| C155 unknown-sample classification | C155 OCR | paper-body claim | medium | Not reproduced; official reference table OCR is incomplete. |
| C155 grey relational association | C155 OCR | readable | medium | Method appropriateness must be argued against compositional-data warning. |

## 6. Problem Background and Real-World Essence

The problem concerns chemical-composition analysis of ancient glass artifacts. The real-world issue is that weathering changes observed surface composition, which can distort type identification and component-association conclusions.

The mathematical essence is:

```text
composition-constrained data
-> valid-data and transformation audit
-> weathering/type relationship and restoration assumptions
-> classification and subclassification
-> unknown-sample identification
-> composition-aware association analysis
```

## 7. Overall Objective

Build a traceable data-analysis route that respects compositional-data constraints, explains weathering effects, classifies glass types and subtypes, identifies unknown samples, and compares component associations across glass types.

## 8. Subproblem Decomposition

| Subproblem | Official requirement | Paper's mathematical task | Input | Output | Later use |
|---|---|---|---|---|---|
| Q1 factor relation | Weathering vs type/decoration/color | categorical association tests | Sheet 1 | significant or non-significant relations | Supports weathering-aware grouping. |
| Q1 composition patterns | Weathered/unweathered chemical patterns by type | descriptive statistics and boxplots | Sheet 1 + Sheet 2 | component change patterns | Supports restoration assumptions. |
| Q1 restoration | Predict pre-weathering composition | clustering stages and transformed-space trend shift | Sheet 2 weathered points | predicted unweathered compositions | Can feed classification checks. |
| Q2 classification | Type rules for high-potassium vs lead-barium | supervised classification | known samples | type classifier and important components | Feeds Q3 unknown identification. |
| Q2 subclassification | Subclasses within each type | variable selection and clustering | known samples | subclass labels and features | Supports interpretability. |
| Q3 unknown identification | Identify Sheet 3 samples | Q2 classifier plus cross-check | Sheet 3 | predicted type labels | Final discriminant conclusion. |
| Q4 association | Compare component associations by type | association analysis | transformed component matrix | association patterns and differences | Domain interpretation and model discussion. |

## 9. Logical Relation Among Subproblems

The logical relation is coherent if interfaces are made explicit:

```text
Q1 cleans and transforms data
-> Q1 analyzes weathering effects and restoration assumptions
-> Q2 builds type/subtype rules on the transformed or cleaned data
-> Q3 reuses Q2 rules for unknown samples
-> Q4 uses type-separated data and transformation choices to compare component associations
```

The main risk is that Q4 or clustering can become detached if transformation and variable-selection choices are not justified.

## 10. Overall Modeling Pipeline

Official workbook
-> sheet schema and validity audit
-> missing-value and component-sum handling
-> compositional transformation
-> factor association and weathering-pattern analysis
-> weathering restoration under distribution-matching assumptions
-> supervised type classifier
-> variable selection and subclass clustering
-> unknown-sample identification
-> component association analysis
-> sensitivity and limitation reporting

## 11. Data Flow and Result Flow

| Stage | Input | Method | Output | How the output is used later |
|---|---|---|---|---|
| Workbook audit | `附件.xlsx` | sheet schema, row-sum validity check | clean valid dataset | All later models. |
| Composition preprocessing | component percentages | fill nondetected as zero, normalize, transform | transformed component matrix | Statistics, classification, clustering, association. |
| Q1 factor analysis | metadata and weathering label | chi-square/Fisher/Yates style tests | relation between weathering and type/color/decoration | Explains grouping choices. |
| Q1 restoration | transformed component groups | distribution matching or trend model | predicted pre-weathering compositions | Supports classification and interpretation. |
| Q2 type classification | known labeled samples | decision tree or other supervised model | classifier and feature rules | Used by Q3. |
| Q2 subclassification | selected variables | clustering | subclasses and features | Paper interpretation and sensitivity analysis. |
| Q3 prediction | Sheet 3 transformed data | trained classifier and cross-check | unknown type labels | Final identification. |
| Q4 association | type-separated transformed data | correlation/association model | component association differences | Final scientific interpretation. |

## 12. Model Interface Analysis

| Previous module | Output | Next module | Interface method | Natural or not | Risk |
|---|---|---|---|---|---|
| Workbook audit | valid rows and component matrix | preprocessing | row-sum and missing-value rules | natural | Over-deleting valid data changes conclusions. |
| Preprocessing | transformed component data | all statistical models | CLR/ILR or other composition-aware transform | natural | Zero handling must be stated. |
| Q1 weathering analysis | weathering/type relation and patterns | Q1 restoration and Q2 split | grouping by type/weathering | natural | Weathering restoration has no paired samples. |
| Q2 classifier | classification rule | Q3 unknown identification | trained model applied to Sheet 3 | natural | Training/test performance can be inflated on small samples. |
| Q2 variable selection | selected components | subclass clustering | distance computed on selected transformed variables | natural | Variable selection controls clustering result. |
| Q4 association | association matrix | final comparison | transformed-space or composition-aware association | partially natural | Grey relational analysis needs compositional justification. |

## 13. Paper Narrative Structure

C155 follows a conventional data-analysis competition-paper structure:

1. abstract with preprocessing and subproblem methods;
2. problem restatement;
3. assumptions and symbols;
4. problem analysis;
5. Q1 model establishment and solution;
6. Q2 classification and subclassification;
7. Q3 unknown identification;
8. Q4 association analysis;
9. model pros and cons;
10. references and appendix.

The narrative is strong because it states compositional-data transformation early and reuses Q2 in Q3. Its main weakness is that some later methods, especially grey relational analysis and sensitivity claims, require stronger reproducibility and method-fit evidence.

## 14. Full-Problem Strengths

1. The paper recognizes compositional-data constraints rather than treating percentages as ordinary independent variables.
2. It audits invalid rows consistent with the official 85%-105% rule.
3. It separates type classification from subclass clustering.
4. It links Q2 classification to Q3 unknown identification.
5. It includes sensitivity analysis, although the exact evidence is not reproduced.

## 15. Full-Problem Risks and Weaknesses

1. Exact numerical results and code are not reproduced.
2. OCR formulas and appendix code are noisy.
3. Zero handling before log-ratio transformation needs careful reproduction.
4. Weathering restoration is inherently weak because pre/post paired samples are absent.
5. Small sample size can make perfect classifier metrics misleading.
6. Grey relational analysis should not be treated as the default solution to compositional association analysis.

## 16. Transferable Experience

| Transferable item | Where it transfers | Required guardrail |
|---|---|---|
| Official data-validity audit | any attachment-driven data problem | Record the exact official validity rule and rows removed. |
| Compositional transformation before modeling | percentage/proportion composition data | State zero handling and inverse transform. |
| Supervised vs unsupervised separation | classification plus subclassification tasks | Do not use type labels to justify unsupervised subclasses without care. |
| Q2 classifier to Q3 unknown identification interface | known-to-unknown sample problems | Apply identical preprocessing to training and unknown samples. |
| Composition-aware association warning | component correlation tasks | Avoid raw Pearson correlation on closed proportions. |

## 17. Non-Transferable Parts

1. C155's exact decision-tree thresholds.
2. C155's exact unknown-sample labels without reproduction.
3. C155's specific weathering-stage regression formulas.
4. C155's grey relational analysis as a universal Q4 route.
5. OCR appendix code.
6. Any reported sensitivity interval not independently recomputed.

## 18. Recommended Knowledge Cards

| Card | Type | Purpose |
|---|---|---|
| `CUMCM_2022_C_compositional_validity_clr_preprocessing` | data_processing | Preserve the workbook-validity and compositional-preprocessing contract. |
| `CUMCM_2022_C_weathering_restoration_distribution_matching` | model_module | Store the unpaired weathering-restoration modeling caution. |
| `CUMCM_2022_C_classification_to_unknown_identification_interface` | model_interface | Preserve the Q2-to-Q3 classifier interface. |
| `CUMCM_2022_C_variable_selection_subclass_clustering` | model_module | Capture variable selection before subclass clustering. |
| `CUMCM_2022_C_compositional_correlation_warning` | pitfall | Prevent misleading raw correlation on components. |
| `CUMCM_2022_C_classification_clustering_sensitivity_validation` | validation_pattern | Store stability checks for classification and subclassification. |

## 19. Confidence and Limitations

This case study has high confidence on official problem requirements and workbook schema, medium-high confidence on route-level comparison between C155 and official guidance, and only medium confidence on formula/table/code-level details. The main limitation is that C155's original code and support files are unavailable, so numerical reproduction remains pending.
