# Official Guidance Cross-Case Taxonomy

- Created: 2026-05-26
- Source set: official guidance notes and source packets for CUMCM 2022-2024 A/B/C, plus the 2025 C official lecture and C023/C132 case contrast.
- Boundary: this taxonomy summarizes training evidence. It is not a Skill rule set.

## 1. Four-Way Separation Table

| Case | Official explicit lesson | Paper author choice | Reusable training evidence | Do not generalize |
|---|---|---|---|---|
| CUMCM 2022 A | Mechanism reasoning and physical validation matter before parameter optimization. | A001 uses a specific dynamic-response and search route. | mechanism output should feed a power/objective interface, then optimization. | A001 genetic algorithm settings, exact optima, OCR appendix code. |
| CUMCM 2022 B | Invalid information use and ambiguity must be checked in bearing-only localization. | B030 selects specific reference aircraft and radius values. | sensing-information availability is an interface constraint. | FY02/FY05/FY08 reference choice or exact formula cases as universal route. |
| CUMCM 2022 C | Composition data and small-sample classification need validity and sensitivity checks. | C155 uses specific thresholds, labels, and association methods. | keep preprocessing, classification, unknown prediction, and sensitivity in one auditable chain. | exact thresholds, exact unknown labels, perfect metrics, grey relational analysis as default. |
| CUMCM 2023 A | Physical evaluator and rated-output/template compliance are hard gates. | A0165 uses a structured optical-efficiency route with unresolved rated-output risk. | evaluator-before-optimizer is useful, but this case remains blocked for Skill evidence. | 60 MW compliance assumptions, heliostat-specific formulas, ternary search as default. |
| CUMCM 2023 B | Coverage problems need explicit overlap definitions and route audit on actual data. | B477 uses particular preprocessing and optimization choices. | route design must be paired with overlap/leakage evidence. | modified moth-flame algorithm, random-forest preprocessing, route length values. |
| CUMCM 2023 C | Forecasting and optimization must be connected through demand-price-profit interfaces. | C228 uses specific retail data cleaning and model choices. | price, demand, replenishment, loss, and profit must form one contract. | LSTM, PSO, NSGA-II, exact cleaning thresholds, exact numerical decisions. |
| CUMCM 2024 A | A reused state generator should support feasibility gates and later searches. | A163 uses specific collision and path simplifications. | state-generator output must feed collision, path, and speed constraints. | exact S path, selected simplifications, OCR appendix code. |
| CUMCM 2024 B | Sampled or estimated defect rates must carry uncertainty into decision models. | B159 uses a specific Bayesian route and decision implementation. | parameter status must be labeled as known, estimated, bounded, or distributional. | B159 prior, sample-size function, production-quality-control Skill creation. |
| CUMCM 2024 C | Official templates and hard feasibility constraints are part of the answer. | C038 uses a specific optimization and risk-extension route. | workbook-to-optimization-to-template audit is reusable. | DEGA/GA as default, CVaR as mandatory, heatmaps without model integration. |
| CUMCM 2025 C / C023 | Repeated effects, gestation/probability-aware ordered BMI grouping and a usable abnormality rule matter. | C023 uses logit-LMM, monotone/DP grouping and FDR/three-zone decisions. | define observation unit; construct probability/risk before grouping; write the action rule rather than only a classifier. | C023 thresholds, segment count, dynamic-programming loss, reported values and code. |
| CUMCM 2025 C / C132 | The same official cautions apply; method sophistication does not replace fit and interpretability. | C132 uses GPR/GA, MLP-LSTM-DeepHit and LightGBM/Optuna stacking. | complex algorithms require subject-level common-contract validation and explicit downstream decision use. | deep/survival/stacking route, accuracy scenarios and reported 94.7%/97%/99.7% values. |

## 2. Cross-Case Error Categories

| Error category | Cases where observed or warned | Completion evidence needed before checklist proposal |
|---|---|---|
| constraint-contract violation | 2023 A, 2023 B, 2024 C, WZU2026 | explicit constraint table, violation count, source script, and paper claim mapping |
| algorithm-first modeling | 2022 A, 2023 A, 2023 B, 2023 C, 2024 C | rejected route table and minimum feasibility test |
| decorative model stacking | 2023 C, 2024 B, WZU2026 | data/result/conclusion interface table |
| unreproduced numerical claims | most OCR excellent papers | runnable command or explicit confidence reduction |
| output-template inconsistency | 2022 A, 2023 A, 2024 A, 2024 C | official template existence, generated file, body-result consistency audit |
| unbounded abstract claims | 2024 A, WZU2026 | sentence-level claim-evidence map and limitation check |
| row-wise leakage under repeated observations | 2025 C | group-count audit, subject-level split, repeated-measure model or justified alternative |
| ordinary classification substituted for a decision rule | 2025 C | action regions/thresholds, error costs, calibration/retest handling and class-aware evidence |
| routine preprocessing without problem effect | 2022 C, 2023 C, 2025 C | recording-mechanism explanation and downstream sensitivity comparison |

## 3. Skill Evolution Boundary

These categories can support future Skill references, templates, or checklists after more evidence. They do not currently justify:

1. any `SKILL.md` main instruction change;
2. a new Skill;
3. a default model selection rule;
4. a default algorithm recommendation.

## 4. Next Evidence Batch

| Priority | Batch target | Why |
|---|---|---|
| P0 | CUMCM 2022 C reproduction closure | best current candidate for compositional-data reusable checklist |
| P0 | CUMCM 2024 C multi-year/template export | strongest artifact-template route, but incomplete |
| P0 | CUMCM 2023 B route audit | tests whether geometry coverage lessons generalize beyond text analysis |
| P0 | CUMCM 2024 B uncertainty rerun | tests sampled-parameter decision interface |
| P1 | WZU2026 final workflow reverse distillation | provides project-level contrast to official-source cases |

## 5. Contract Links

| Batch target | Contract |
|---|---|
| CUMCM 2022 C reproduction closure | `02_knowledge_base/07_official_guidance/source_packets/CUMCM_2022_C_reproduction_completion_contract.md` |
| CUMCM 2023 B route audit | `02_knowledge_base/07_official_guidance/source_packets/CUMCM_2023_B_route_audit_completion_contract.md` |
| CUMCM 2024 B uncertainty rerun | `02_knowledge_base/07_official_guidance/source_packets/CUMCM_2024_B_uncertainty_decision_completion_contract.md` |
| CUMCM 2024 C multi-year/template export | `02_knowledge_base/07_official_guidance/source_packets/CUMCM_2024_C_multiyear_template_completion_contract.md` |
| WZU2026 final workflow reverse distillation | `04_projects/WZU2026_A_EV_Battery/09_audit/project_workflow_evidence_map_2026-05-26.md` |
