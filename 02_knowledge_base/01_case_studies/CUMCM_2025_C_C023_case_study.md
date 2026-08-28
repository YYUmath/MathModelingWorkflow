---
case_id: CUMCM_2025_C_C023
source_problem_statement: 00_raw_papers/CUMCM_2025/official_problem_archive/extracted/ProblemC/ProblemC.pdf
source_paper: C023 official display paper
source_attachments: 00_raw_papers/CUMCM_2025/official_problem_archive/extracted/ProblemC/data.xlsx
source_result_files: not available as separate submitted artifacts
source_code_or_supplement: appendix code shown in official paper images; not reproduced
competition: CUMCM
year: 2025
problem: C
award: official display paper; award tier not inferred
domain_tags: NIPT; prenatal_screening; clinical_statistics
task_tags: repeated_measures; statistical_relation; ordered_grouping; risk_optimization; decision_rule
pipeline_tags: mixed_effects; dynamic_programming; error_sensitivity; multiple_testing
transferability: medium-high
risk_of_blind_imitation: high
problem_fit_confidence: high
evidence_confidence: medium-high
analysis_confidence: medium-high
---

# CUMCM 2025 C C023 Case Study

## 0. Input completeness check

| Item | Exists? | Readable or verifiable? | Notes |
|---|---|---|---|
| Official problem statement | yes | yes | National CUMCM archive; hash recorded in the source record. |
| Excellent/display paper | yes | yes | 122 official page images; pages 1--28 contain the paper and appendices, later pages contain displayed code/output material. |
| Attachments or datasets | yes | yes | Official `data.xlsx`; male and female sheets were inspected. |
| Official result templates | no separate template required | yes | The task asks for models, groups, timings, and a decision method rather than a filled workbook template. |
| Paper result files | no | no | Original intermediate/result files are unavailable. |
| Code or supplementary materials | partial | image/OCR only | Appendix code was not reconstructed or executed. |
| Text extraction status | complete | OCR for navigation | Formulae and code require original-image confirmation. |
| Official guidance | yes | yes | 2025 C official lecture, 54 slide images; key pages 49--52 checked against originals and OCR. |

## 1. Official problem requirements

1. Establish and test a relationship model between male-fetus Y-chromosome concentration, gestational week, BMI, and relevant indicators.
2. For male fetuses, form reasonable BMI groups and select an optimal NIPT time that balances early detection against the risk of non-attainment; analyze measurement error.
3. Extend the decision by considering height, weight, age and other factors, the proportion with Y concentration at least 4%, and test error; retain an executable BMI-group recommendation.
4. For female fetuses, use the abnormality label and X/Z/GC/read-ratio and maternal features to construct an abnormality decision method.

The workbook contains repeated measurements. In the male sheet, 1082 records correspond to 267 maternal codes and 260 codes repeat; in the female sheet, 605 records correspond to 147 codes and 143 repeat. Therefore rows are not independent observational units.

## 2. Paper's interpretation of the problem

C023 treats Q1--Q3 as one statistical-decision chain: use a mixed-effects model to recover gestational-week/BMI effects while accounting for between-person heterogeneity; turn the fitted concentration distribution into an attainment probability; then discretize an individual recommendation into ordered BMI intervals by dynamic programming and examine measurement-error sensitivity. Q4 is reframed as a quality-stratified statistical decision rule with multiple-testing control and repeat-test aggregation.

## 3. Official problem vs paper response

| Official requirement | Paper response | Fully addressed? | Evidence source | Risk |
|---|---|---|---|---|
| Q1 relationship and significance | logit-transform FF; quadratic fixed effects and random intercept/slope LMM; likelihood comparison and ICC | mostly | paper pp. 1, 4--10 | Exact coefficient/formula transcription is OCR-sensitive. |
| Q2 BMI groups, time, risk, error | derives probability of FF >= 4%; confidence threshold; monotone/PAVA construction and dynamic-programming segmentation; error factor sensitivity | mostly | pp. 1, 11--16 | Objective weights, confidence threshold and exact cuts are author choices. |
| Q3 multiple factors and attainable proportion | extends the LMM with age, pregnancy and birth covariates; modifies risk and grouping procedure | mostly | pp. 1, 17--21 | Clinical-range claims are not independently validated. |
| Q4 female abnormality method | male-sample calibration, covariate correction, empirical reference distribution, FDR control, two thresholds and repeated-test consistency | substantially | pp. 1, 22--24 | No external test set or submitted prediction file is available. |

## 4. Artifact verification

| Required artifact | Official template exists? | Paper result file exists? | Body-result consistency verified? | Evidence | Confidence impact |
|---|---|---|---|---|---|
| BMI interval/time recommendations | no | no separate file | body only | tables and text in official images | numerical reproduction remains open |
| Q4 decision output | no | no separate file | body only | rule and result discussion in official images | performance claims remain paper-reported |
| appendix code | no | image pages only | not executed | official display pages/OCR | code correctness cannot be certified |

## 5. Evidence confidence

| Claim or section | Evidence source | Verification status | Confidence | Limitation |
|---|---|---|---|---|
| Official task and repeated-measure structure | official PDF and workbook | directly checked | high | none material |
| C023 model chain | official page images plus OCR | structurally verified | medium-high | equations/code not reproduced |
| C023 numerical results | official page images | author-reported | medium | no independent result artifacts |
| Official criticism of row-independent or generic routes | official lecture pp. 49--52 | original/OCR cross-checked | high | problem-specific, not universal method prohibition |

## 6. Problem background and real-world essence

The core is not ordinary regression or classification. It is a repeated-measure statistical decision problem: estimate how a biomarker evolves with gestation and maternal condition, convert uncertain attainment into a timing-risk decision, compress that decision into usable ordered groups, and construct an interpretable female-fetus abnormality rule under small, imbalanced and quality-sensitive data.

## 7. Overall objective

Produce statistically credible relations and executable screening decisions while controlling measurement error, repeated-observation dependence and the cost of delayed or failed detection.

## 8. Subproblem decomposition

| Subproblem | Mathematical task | Input | Output | Later use |
|---|---|---|---|---|
| Q1 | repeated-measure relation estimation | male records, GA, BMI, FF | conditional FF model and variance structure | Q2/Q3 attainment probabilities |
| Q2 | ordered grouping and risk optimization | Q1 model, BMI, 4% threshold, error scale | BMI intervals and recommended week | baseline for Q3 |
| Q3 | covariate-aware decision extension | Q2 plus age/pregnancy/birth variables | revised intervals/times and sensitivity | final male recommendation |
| Q4 | statistical abnormality decision | female labels, Z/X/GC/read features, BMI, repeats | negative/observation/positive rule | final female recommendation |

## 9. Logical relation among subproblems

Q1 supplies a population-and-individual concentration model. Q2 converts it into a probability and timing-risk objective. Q3 keeps that decision object but enlarges the covariate set. Q4 shares data-quality and repeated-test reasoning but forms a separate decision rule. The chain is coherent only if the Q1 distributional output, Q2/Q3 probability definition and Q4 decision thresholds are kept explicit.

## 10. Overall modeling pipeline

```text
official repeated-observation workbook
-> observation-unit and variable audit
-> logit FF mixed-effects relation model
-> attainment probability and risk definition
-> monotone recommendation curve
-> ordered BMI segmentation and timing selection
-> covariate/error extension
-> female quality-stratified statistical decision rule
-> sensitivity and result interpretation
```

## 11. Data flow and result flow

| Stage | Input | Method | Output | Later use |
|---|---|---|---|---|
| relation | repeated male records | LMM and model comparison | conditional mean/variance | attainment probability |
| timing | fitted distribution and 4% threshold | probability/risk computation | individual/BMI-level time | segmentation |
| grouping | ordered BMI candidates | monotone fitting and DP | interval boundaries | executable recommendation |
| extension | additional covariates/error factor | extended LMM and re-optimization | revised timing | robustness statement |
| female decision | female features/labels/repeats | calibration, FDR and aggregation | three-zone decision | screening conclusion |

## 12. Model interface analysis

| Previous module | Output | Next module | Interface method | Natural? | Risk |
|---|---|---|---|---|---|
| Q1 LMM | conditional FF distribution | Q2 risk | probability FF >= 4% | yes | uncertainty propagation must include random effects/error |
| individual timing | monotone timing curve | group segmentation | ordered approximation loss | yes | arbitrary segment count/weights |
| Q2 baseline | model/decision object | Q3 | add covariates and re-estimate | yes | avoid merely shifting thresholds without evidence |
| repeated female tests | sample-level signals | Q4 person-level rule | consistency aggregation | yes | train/test grouping must be person-level |

## 13. Paper narrative structure

The body uses the conventional top-level order, but each question generally follows `task interpretation -> data/model basis -> formulation -> algorithm -> result/validation -> short conclusion`. Q2 and Q3 explicitly state inheritance and new information, which makes the progression visible. The code-heavy appendix and interactive-page material should not be imitated as formal-body prose.

## 14. Excellent-paper writing anatomy

- **Abstract:** one paragraph per question. Each paragraph first states the task/modeling basis, then the mathematical construction and solving action, then results and error/decision meaning. It does not generally lead with the final conclusion.
- **Q1:** explains why repeated observations create individual heterogeneity before selecting the LMM; compares alternatives before declaring the retained form.
- **Q2/Q3:** begins from the preceding model and makes the new risk/grouping/covariate layer explicit, preventing disconnected model stacking.
- **Q4:** organizes the result as a deployable decision process rather than stopping at a classifier name.
- **Weak language signals:** broad `创新性在于` claims, engineering/web deliverables in the abstract, and strong performance language without independent test artifacts should not be learned as positive language evidence.

## 15. Full-problem strengths

- The repeated-measure structure is matched by random effects rather than ignored.
- The BMI groups are outputs of a gestation/probability/risk decision, not clusters of BMI alone.
- Q2--Q3 form a genuine progressive model chain and include measurement-error sensitivity.
- Q4 attempts an interpretable three-zone rule and multiple-testing control, closer to the requested decision task than ordinary accuracy-only classification.

## 16. Full-problem risks and weaknesses

- Reported coefficients, thresholds, interval boundaries and performance are not independently reproduced.
- The exact weighting of timing risk and failure risk is problem- and paper-specific.
- Q4 still needs leakage-safe subject-level validation, class-aware metrics and calibration evidence to substantiate deployment claims.
- The appendix is not a verified runnable code package.

## 17. Transferable experience

1. Write the observation unit and repeated structure before choosing the data model.
2. Describe the statistical object before naming its estimation algorithm.
3. Derive ordered groups from the decision/risk difference that the problem asks about.
4. Write later questions as `accepted basis + new variables/constraints/risk + revalidation`.
5. For decision questions, report the rule, thresholds/regions, uncertainty and use, not only a classifier and accuracy.

## 18. Non-transferable parts

The exact logit/LMM terms, confidence level, number of BMI segments, dynamic-programming cost, error-scale grid, FDR/consistency thresholds, reported values and interactive webpage are not reusable defaults.

## 19. Recommended knowledge cards

| Card topic | Knowledge type | Transferability | Risk |
|---|---|---|---|
| repeated-observation unit before validation | data_processing/validation | high | low |
| progressive data-question abstract from basis to result | writing_pattern | high | medium |
| statistical object before algorithm name | writing_pattern | high | low |
| decision rule is not ordinary classification | pitfall | high | medium |

## 20. Confidence and limitations

High confidence applies to the official task, data structure and official lecture cautions. Medium-high confidence applies to the paper's model and narrative architecture. Numerical, formula and code claims remain medium or lower until reproduced from original artifacts. This case is one source in a multi-case comparison, not a judging standard.
