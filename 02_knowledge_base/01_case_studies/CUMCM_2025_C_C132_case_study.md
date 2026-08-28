---
case_id: CUMCM_2025_C_C132
source_problem_statement: 00_raw_papers/CUMCM_2025/official_problem_archive/extracted/ProblemC/ProblemC.pdf
source_paper: C132 official display paper
source_attachments: 00_raw_papers/CUMCM_2025/official_problem_archive/extracted/ProblemC/data.xlsx
source_result_files: not available as separate submitted artifacts
source_code_or_supplement: appendix code shown in official paper images; not reproduced
competition: CUMCM
year: 2025
problem: C
award: official display paper; award tier not inferred
domain_tags: NIPT; prenatal_screening; clinical_statistics
task_tags: repeated_measures; prediction; survival_analysis; risk_optimization; classification
pipeline_tags: mixed_effects; GPR; genetic_algorithm; DeepHit; LightGBM
transferability: medium
risk_of_blind_imitation: high
problem_fit_confidence: medium-high
evidence_confidence: medium
analysis_confidence: medium-high
---

# CUMCM 2025 C C132 Case Study

## 0. Input completeness check

| Item | Exists? | Readable or verifiable? | Notes |
|---|---|---|---|
| Official problem statement | yes | yes | National CUMCM archive. |
| Excellent/display paper | yes | yes | 65 official page images; paper pp. 1--40, code appendix pp. 41--65. |
| Attachments or datasets | yes | yes | Official workbook and repeated-observation structure checked. |
| Paper result files | no | no | No original fitted objects, predictions or split files. |
| Code or supplementary materials | partial | image/OCR only | Code is visible but was not reconstructed/executed. |
| Text extraction status | complete | OCR for navigation | Exact equations/code require original images. |
| Official guidance | yes | yes | 2025 C official lecture pp. 49--52 cross-checked. |

## 1. Official problem requirements

The same four requirements described in the C023 case apply: repeated-measure male relation modeling; BMI-group timing/risk decision with error; multi-factor extension; and female-fetus abnormality decision from label, chromosome statistics, sequencing-quality and maternal variables.

## 2. Paper's interpretation of the problem

C132 builds a progressively more complex data-modeling chain. Q1 uses a linear mixed-effects model with REML and diagnostic comparison. Q2 aggregates to maternal trajectories, uses an improved Gaussian-process model to estimate earliest attainment, converts accuracy requirements to timing constraints, and applies a genetic algorithm to group/order decisions. Q3 reframes attainment as a time-to-event problem using static and sequence encoders with a DeepHit head, then reuses genetic optimization. Q4 uses LightGBM/Optuna specialist models and a stacked meta-model for abnormality labels.

## 3. Official problem vs paper response

| Official requirement | Paper response | Fully addressed? | Evidence source | Risk |
|---|---|---|---|---|
| Q1 relation and significance | Pearson exploration followed by LMM/REML, random-effect necessity test and residual diagnostics | mostly | pp. 1, 3, 9--15 | Initial Pearson step does not by itself address nonlinear relation; later LMM supplies the main route. |
| Q2 BMI groups and best time | maternal aggregation, improved GPR, risk formulation, accuracy scenarios and GA segmentation | mostly | pp. 1, 3, 15--25 | The meaning of “accuracy” and its conversion to clinical error require stronger justification. |
| Q3 multiple factors and attainment probability | MLP for static features, LSTM for sequences and DeepHit time-to-event output; GA decision layer | partial/mostly | pp. 1, 3, 25--34 | Model complexity is high relative to sample/group count; leakage and censoring definitions need strict audit. |
| Q4 female decision | LightGBM+Optuna specialist and stacked models | partial | pp. 1, 3, 34--39 | Official lecture warns that ordinary classification does not automatically yield a usable abnormality rule. |

## 4. Artifact verification

| Required artifact | Official template exists? | Paper result file exists? | Body-result consistency verified? | Evidence | Confidence impact |
|---|---|---|---|---|---|
| Q2/Q3 grouping and timing | no | no | body only | official tables/figures | values are author-reported |
| Q4 predictions/validation | no | no | body only | reported accuracy and discussion | split membership and subject leakage cannot be checked |
| appendix code | no | image pages only | not executed | official pp. 41--65 | reproducibility remains open |

## 5. Evidence confidence

| Claim or section | Evidence source | Verification status | Confidence | Limitation |
|---|---|---|---|---|
| official task/data structure | official PDF/workbook | verified | high | none material |
| C132 architecture and subsection order | images/OCR | verified | medium-high | formula OCR noise |
| numerical performance | images/OCR | author-reported | medium-low | no original split/prediction artifacts |
| fit with official lecture | direct comparison | verified | high for conflict identification | does not prove the paper's route wrong without reproduction |

## 6. Problem background and real-world essence

The paper recognizes repeated observations and time-varying attainment, but increasingly treats later questions as predictive-learning tasks. The central validity question is whether the richer predictor produces a calibrated, leakage-safe and clinically usable decision—not whether it is technically sophisticated.

## 7. Overall objective

Estimate concentration dynamics, predict attainment time, optimize BMI-group screening schedules under error requirements, and predict female abnormalities.

## 8. Subproblem decomposition

| Subproblem | Paper's mathematical task | Input | Output | Later use |
|---|---|---|---|---|
| Q1 | hierarchical relation estimation | repeated male data | fixed/random effects and diagnostics | Q2 interpretation |
| Q2 | nonlinear attainment prediction and combinatorial grouping | aggregated maternal data, BMI, accuracy scenarios | three BMI groups and times | baseline/contrast for Q3 |
| Q3 | censored time-to-event learning and group optimization | static plus longitudinal features | attainment probability curves and timing strategy | male recommendation |
| Q4 | multi-label/stacked classification | female features and labels | health/abnormality prediction | female conclusion |

## 9. Logical relation among subproblems

Q1 justifies subject heterogeneity. Q2 constructs a maternal-level attainment and group-decision workflow. Q3 replaces the Q2 predictor with a richer survival network while keeping a similar optimization layer. Q4 is a separate supervised prediction branch. The weakest handoff is not data availability but evidential: the paper must show that each complexity increase improves grouped out-of-sample decision quality.

## 10. Overall modeling pipeline

```text
official workbook
-> repeated-observation aggregation/audit
-> LMM relation and diagnostics
-> GPR attainment prediction
-> risk/accuracy constraint and GA grouping
-> MLP-LSTM-DeepHit time-to-event extension
-> GA timing optimization
-> LightGBM/Optuna stacking
-> reported validation and recommendation
```

## 11. Data flow and result flow

| Stage | Input | Method | Output | Later use |
|---|---|---|---|---|
| Q1 | row/subject observations | LMM/REML | heterogeneity and relation | motivates grouped structure |
| Q2 predictor | maternal histories | GPR | earliest attainment estimate | risk/GA fitness |
| Q2 optimizer | prediction plus BMI | GA | boundaries/times | screening strategy |
| Q3 predictor | static and sequences | MLP/LSTM/DeepHit | survival/attainment curve | revised GA fitness |
| Q4 | female features/labels | LightGBM/Optuna stack | predictions | reported classification conclusion |

## 12. Model interface analysis

| Previous module | Output | Next module | Interface method | Natural? | Risk |
|---|---|---|---|---|---|
| subject aggregation | maternal trajectory | GPR/DeepHit | one subject history | yes | aggregation may erase visit-level uncertainty |
| GPR/DeepHit | attainment distribution/time | risk optimization | fitness/constraint | yes in principle | calibration and uncertainty must propagate |
| predictor comparison | reported metrics | route selection | performance claim | incomplete | common grouped split not independently verified |
| Q4 probabilities | abnormality output | clinical decision | classification | weak | action thresholds/retest/error costs insufficiently explicit |

## 13. Paper narrative structure

The paper uses a clear conventional skeleton and lengthy technical subsections. Model definitions, network components and GA mechanics are explicit. However, the body often allocates more space to algorithm components than to problem-specific statistical assumptions, common-contract comparison and deployment boundaries.

## 14. Excellent-paper writing anatomy

- **Abstract:** one paragraph per question and generally progressive connectors; Q1/Q2 move from analysis/model to results, but Q3/Q4 become method-dense and foreground stacks of named models.
- **Problem analysis:** usefully identifies repeated measurements, temporal dynamics and censoring as reasons for model selection.
- **Model establishment:** detailed algorithm sections improve reproducibility in principle, including early stopping and repeated GA runs.
- **Results:** quantitative and visually explicit, but headline accuracy claims are stronger than the available external evidence.
- **Eligibility decision:** suitable as a `structure_only_reference` for question separation, inheritance and model-component explanation; unsuitable as a universal positive language benchmark for method density, innovation wording or performance claims.

## 15. Full-problem strengths

- Recognizes individual repeated-measure hierarchy and includes diagnostics for Q1.
- Attempts to model time-to-event/censoring rather than only a static concentration label.
- Describes GA mechanics, repeated runs and network stopping logic in more detail than name-only presentations.
- Reports scenario-dependent recommendations rather than one fixed point.

## 16. Full-problem risks and weaknesses

- The official lecture specifically warns against fixed pure-ML routes and ordinary-classification substitution; Q3/Q4 require stronger justification against this warning.
- The number of unique subjects, female positives and repeated trajectories makes high-capacity DeepHit/stacking especially sensitive to leakage and overfitting.
- Accuracy alone is inadequate for imbalanced abnormality decisions; subject-level splits, class-specific metrics, calibration and an executable action rule are needed.
- “Accuracy requirement” in Q2/Q3 may conflate measurement error, attainment probability and prediction confidence.
- Code images are not a runnable reproduction package.

## 17. Transferable experience

1. Explain repeated-measure and censoring structures before introducing models.
2. If a complex algorithm is used, document initialization, stopping, repeated runs and its exact output to the next module.
3. Compare complexity increases under the same subject-level split, metric, uncertainty and decision objective.
4. Use abstract connectors to expose real progression, not to connect model names.

## 18. Non-transferable parts

The GPR variant, three groups, accuracy scenarios, GA parameters, MLP/LSTM/DeepHit architecture, LightGBM/Optuna stack, reported 94.7%/97%/99.7% figures and exact decision times are paper-specific and unverified.

## 19. Recommended knowledge cards

| Card topic | Knowledge type | Transferability | Risk |
|---|---|---|---|
| repeated-observation unit contract | data_processing/validation | high | low |
| statistical object before algorithm | writing_pattern | high | low |
| decision rule is not ordinary classification | pitfall | high | medium |
| progressive data-question abstract | writing_pattern | high within team | medium |

## 20. Confidence and limitations

The structural reading is medium-high confidence because page images and OCR agree. Model-performance and reproducibility confidence is lower because original training splits, prediction outputs and runnable code were not supplied. C132 contributes a contrasting case; it is not treated as the sole or uniformly positive benchmark.
