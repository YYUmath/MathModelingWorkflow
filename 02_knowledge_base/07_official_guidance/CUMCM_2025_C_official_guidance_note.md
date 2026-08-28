# CUMCM 2025 C Official Guidance Note

## Source record

| Field | Record |
|---|---|
| Source organization | 全国大学生数学建模竞赛组委会 / 中国大学生在线官方专题 |
| Source type | official post-contest problem lecture slides |
| Official URL | https://dxs.moe.gov.cn/zx/a/hd_sxjm_sxjmstjp_2025sxjmstjp/251202/2025781.shtml |
| Access date | 2026-08-28 |
| Local originals | `00_raw_papers/CUMCM_2025/official_C_guidance/images/` (54 images) |
| OCR navigation | `00_raw_papers/CUMCM_2025/official_C_guidance/official_C_guidance_ocr.txt` |
| Manifest | `00_raw_papers/CUMCM_2025/official_C_guidance/source_manifest.json` |
| Verification | key conclusion slides 49--52 read at original resolution and cross-checked with OCR |

OCR is a navigation aid. The original slide images determine the interpretation.

## Transferable official requirements and cautions

### Q1: relation modeling

- Pearson correlation alone only explores linear association.
- Spearman/nonlinear association and random effects or grouping mechanisms are useful when justified by the data.
- Direct multivariate linear fitting of complex data may lack interpretability.

Workflow implication: define subject/group and repeated-measure structure, inspect nonlinear form, compare interpretable candidates, and state what the relationship means. Do not promote a specific mixed-effects specification as mandatory.

### Q2 and Q3: ordered grouping and timing optimization

- The questions are progressive.
- BMI groups should reflect differences induced by gestational week or by the probability of exceeding 4%, then combine attainment probability with maternal potential risk to choose group timings.
- K-means or hierarchical clustering directly on BMI ignores the gestational covariate and the required between-group difference object.

Workflow implication: establish `attainment probability/risk -> ordered interval difference -> group boundary and time objective` before selecting a segmentation/search algorithm.

### Q4: abnormality decision

- Most teams used XGBoost or logistic regression as ordinary classifiers.
- The official lecture distinguishes abnormality decision from ordinary classification and reports that most submissions did not produce a reasonable usable decision scheme.
- Fixed deep-learning use across all questions is criticized as `data change, method fixed`; adaptability and interpretability are required.

Workflow implication: define actions, thresholds or regions, error costs, calibration, quality/retest handling and subject-level validation. Accuracy alone cannot complete the question.

### Data preprocessing and method selection

- The attachment does not require routine cleaning, deletion, imputation or balancing that does not help solve the problem.
- The task emphasizes statistical analysis and optimization; pure machine-learning/big-data methods and their generic evaluation criteria are not suitable defaults here.

Workflow implication: every data operation must follow the recording mechanism and show its effect on validity. This is a problem-specific caution, not a universal prohibition on preprocessing or machine learning.

## Scoring-facing writing implications

The lecture does not provide an abstract scoring table. Its failure signals can nevertheless be translated into paper evidence:

| Official modeling signal | What the body must explain | What the abstract should preserve |
|---|---|---|
| repeated/grouped structure | observation unit, random/group effects, grouped validation | material group structure and the relation object |
| ordered BMI grouping | difference measure, risk objective, ordered cuts | why the groups arise and what timing/risk result follows |
| abnormality decision | action rule, threshold/calibration, error tradeoff, retest/uncertain region | executable decision and class-aware evidence |
| no routine preprocessing | reason and consequence of each material operation | only preprocessing that changes validity |
| method must fit data | baseline comparison, interpretability and limitation | mathematical object and actual advantage, not a model list |

## Comparison with official display papers

- C023 is broadly aligned with the lecture in its mixed-effects relation model, probability/risk-based ordered segmentation and attempt at a three-zone statistical decision. Its numerical and code results remain unreproduced.
- C132 is aligned in recognizing repeated measures and time-to-event structure, but its high-capacity Q3/Q4 stack and accuracy-focused presentation require stronger subject-level validation and decision-rule evidence under the lecture's cautions.
- The conflict is preserved. Official display status does not override direct official guidance or turn every model/language choice into a reusable rule.

## Skill-evolution decisions

Adopted:

- repeated-observation unit contract;
- statistical object before algorithm in data-question prose;
- decision-rule versus ordinary-classification pitfall;
- team-progressive abstract profile with task/basis-first openings;
- formal-body internal-process-language audit.

Not adopted:

- any fixed LMM/GPR/GA/DeepHit/LightGBM route;
- any reported group cut, threshold, accuracy or error scenario;
- a universal ban on machine learning;
- connector count or conclusion-first writing as an official scoring rule.

## Evidence boundary and remaining gap

This note completes review of the available official 2025 C lecture slides. It does not reproduce either display paper. A recent source-verifiable official video transcript devoted specifically to general CUMCM paper writing was not found; no detailed writing rule is inferred from an event title or older course outline.
