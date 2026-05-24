# CUMCM 2024 B Case Study: B159 生产过程中的决策优化

## 1. Source And Input Completeness

| Item | Status | Evidence | Confidence | Notes |
|---|---|---|---|---|
| Official problem statement exists and is readable | yes | `00_raw_papers/CUMCM_2024_B/CUMCM_2024_B_problem_statement.txt`; official URL https://dxs.moe.gov.cn/zx/a/hd_sxjm_sthb/240605/1887443.shtml | high | Extracted from the official B题 PDF. |
| Official excellent paper exists | yes | B159 official page https://dxs.moe.gov.cn/zx/a/hd_sxjm_sxjmlw_2024qgdxssxjmjslwzs_2024btlw/241104/1977943.shtml | high | The page is an official excellent-paper display page. |
| Excellent paper text extractable | yes, via OCR | `00_raw_papers/CUMCM_2024_B/B159_official_paper_ocr.txt` | medium-high | 37 page images OCRed; formulas and appendix code contain OCR noise. |
| Attachments or datasets exist | problem PDF only in inspected official archive | `00_raw_papers/CUMCM_2024_B/CUMCM_2024_B_problem_statement.pdf` | medium-high | No separate data file or result template was found for B. |
| Official result templates exist | no separate template found | official problem PDF and extracted text | medium-high | The problem asks for decision schemes and indicator values, not xlsx/csv/txt outputs. |
| Paper result files exist as separate artifacts | not verified | Official paper page provides images and appendix text only | low | Do not claim submitted code/result files are consistent with the paper body. |
| Code or supplementary materials exist | appendix code snippets visible | B159 OCR pages 24-36 | low-medium | Appendix lists R/Python code names and snippets; OCR is not reliable as runnable source. |
| Paper tables can be verified against result files | unable to verify | no downloaded submitted result files | low | Table values are paper-body claims unless independently reproduced. |
| Official post-contest guidance exists | yes | `02_knowledge_base/07_official_guidance/CUMCM_2024_B_official_guidance_note.md` | medium-high | Official lecture OCR is readable with formula/table noise. |

## 2. Scanned Paper Reading Note

- Reading method: official paper page images and official lecture page images were downloaded and OCRed with `paddleocr-local`.
- Verifiable page range: B159 has 37 page images; official guidance has 72 page images.
- Unverified content: exact formulas, appendix code operators, and exact table formatting in OCR-noisy passages.
- Confidence reduction reason: model logic is readable, but exact formula reproduction should refer to the original images or be rebuilt independently.

## 3. Official Problem Requirements

| Official requirement | Paper response | Fully addressed? | Evidence source | Risk |
|---|---|---|---|---|
| Q1: design a sampling plan with as few tests as possible for accepting/rejecting part batches at specified confidence levels | Builds one-sided hypothesis tests, defines a power/cost decision function, and reports an optimal sample size under chosen weights | partially | B159 OCR pages 4-7 | The paper's subjective weight-based sample-size choice differs from official lecture emphasis on defect-count thresholds, DQL/AQL, and OC curves. |
| Q2: decide part inspection, finished-product inspection, disassembly, and customer-return handling under six scenarios | Enumerates 16 strategies, derives expected profit per qualified product, and selects the maximum-profit strategy for each scenario | yes | B159 OCR pages 7-13 | Indicator definition must be kept explicit; no independent reproduction yet. |
| Q3: extend to `m` processes and `n` parts; solve the concrete 8-part, 3-semi-product system | Constructs a state-decision model and dynamic programming approach; reports an optimal expected profit of 56.7 yuan | mostly | B159 OCR pages 14-18 | State-space/code details are partially OCR noisy; optimality cannot be independently verified from OCR. |
| Q4: redo Q2/Q3 when defect rates come from sampling | Uses Bayesian estimation with Beta conjugate priors, recomputes Q2/Q3 expectations, and performs prior sensitivity | yes as an author route | B159 OCR pages 18-22 | Official guidance suggests interval/worst-case confidence treatment; Bayesian route is not the only expected route. |
| Provide decision basis and corresponding indicators | Provides tables of expected profit and final strategies | yes | B159 OCR pages 13, 19-20 | Paper tables cannot be checked against original code/result files. |

## 4. Artifact Verification

| Required artifact | Official template exists? | Paper result file exists? | Body-result consistency verified? | Evidence | Confidence impact |
|---|---|---|---|---|---|
| Official problem PDF | yes | not applicable | yes, text extracted | `CUMCM_2024_B_problem_statement.pdf`; `CUMCM_2024_B_problem_statement.txt` | high confidence in requirements |
| Separate data/result template | no separate file found | not applicable | not applicable | inspected official B materials available in packet | no template consistency claim needed |
| Paper appendix code | not official template | snippets visible, no files downloaded | no | B159 OCR pages 24-36 | reproduction confidence reduced |
| Paper numerical tables | not separate template | no separate result files | no | B159 OCR table pages | numerical claims remain paper-body claims |

## 5. Evidence Confidence

| Claim or section | Evidence source | Verification status | Confidence | Limitation |
|---|---|---|---|---|
| Official task chain Q1 -> Q2/Q3 -> Q4 | official problem statement | verified by extracted text | high | none material |
| B159 uses one-sided tests and sample-size decision function | B159 OCR pages 4-7 | readable | medium-high | exact formulas need image check |
| B159 enumerates 16 Q2 strategies | B159 OCR pages 7-13 | readable | medium-high | full formula list has OCR noise |
| B159 reports Q3 DP and 56.7 yuan | B159 OCR pages 14-18 | readable | medium | code not independently runnable |
| B159 reports Q4 Bayesian posterior and 54.2 yuan | B159 OCR pages 18-22 | readable | medium | posterior formulas have OCR noise |
| Official lecture favors DQL/AQL/OC and interval/worst-case uncertainty | official guidance OCR pages 11-39, 61-64 | readable | medium-high | table symbols have OCR noise |

## 6. Problem Background And Real-World Essence

This problem is a production quality-control and economic decision problem. The real-world essence is not merely estimating a defect rate; the estimated or assumed defect rate must drive inspection, disassembly, replacement, and reuse decisions under cost and revenue constraints.

The central modeling difficulty is that quality status is partly known and partly uncertain. Inspection converts uncertainty into information but costs money. Disassembly can recover value, but it also reintroduces quality-state questions for recycled parts or semi-products.

## 7. Overall Objective

Choose sampling and production decisions that balance:

- statistical risk in accepting or rejecting purchased parts,
- inspection cost,
- assembly and disassembly cost,
- customer replacement loss,
- expected profit or cost,
- robustness to defect-rate uncertainty.

## 8. Subproblem Decomposition

| Subproblem | Task essence | B159 route | Official guidance comparison |
|---|---|---|---|
| Q1 | sampling decision under confidence constraints | hypothesis testing plus power/cost tradeoff | guidance emphasizes `(n, L)` plans, DQL/AQL, OC curves, and defect-count thresholds |
| Q2 | small production-decision enumeration | 16 strategy expected-profit enumeration | broadly aligned; guidance stresses indicator definition and disassembly-information logic |
| Q3 | multi-stage production generalization | state-decision dynamic programming with memoization | guidance gives a simplified structured analysis and notes result may not be globally optimal |
| Q4 | uncertain defect rates from sampling | Bayesian posterior expectation and sensitivity | guidance suggests interval estimation or confidence-level worst-case substitution |

## 9. Logical Relation Among Subproblems

The four questions form a chain:

```text
Q1 sampling logic
-> defect-rate evidence and confidence interpretation
-> Q2/Q3 deterministic decision models
-> Q4 uncertainty-aware rerun of Q2/Q3
```

Q2 builds the basic economic decision mechanism. Q3 generalizes it to a production graph. Q4 should not create an unrelated model; it should change how defect-rate inputs are represented and propagated.

## 10. Overall Modeling Pipeline

| Stage | Role | Output |
|---|---|---|
| source and parameter definition | parse defect rates, costs, prices, replacement losses, disassembly costs | parameter table |
| sampling model | connect sample size, defect-count threshold, and decision risk | acceptance/rejection rule |
| Q2 expected-profit model | enumerate inspection/disassembly/customer-return strategies | best strategy per scenario |
| state interface | record whether parts/semi-products are known good, known bad, or uncertain | valid recycled-quality status |
| Q3 multi-stage model | extend decisions over parts, semi-products, and final product | production-stage strategy |
| uncertainty propagation | replace point defect rates with interval/worst-case or posterior distribution | robust or expected strategy |
| presentation layer | strategy table, indicator definition, sensitivity/validation | paper-ready decision evidence |

## 11. Data Flow And Result Flow

| Producer | Consumer | Interface |
|---|---|---|
| official table parameters | Q2 expected-profit formulas | defect rates, costs, price, replacement loss, disassembly cost |
| sampling model | Q4 decision model | defect-rate estimate, confidence bound, or posterior distribution |
| part/semi-product inspection | downstream assembly | known quality state or residual defect probability |
| disassembly decision | recycled component handling | recovered item type and whether inspection is required |
| Q2 strategy enumeration | Q3 model design | reusable decision primitives and cost/profit definitions |
| Q3 DP | paper result table | selected detection/disassembly strategy and expected profit |

## 12. Model Interface Analysis

The most important interface is the quality-state interface:

- Uninspected input has a defect probability.
- Inspected qualified input can be treated as known qualified in later stages.
- Disassembled material cannot automatically be treated as qualified unless its previous quality state is known.
- If the paper disassembles a defective product whose parts were never inspected, a follow-up inspection step is needed before reuse.

The second key interface is the indicator interface:

- A strategy table is only meaningful if cost/profit definition is fixed.
- Batch average profit and qualified-product profit are different indicators and should not be mixed in the same comparison.

## 13. Paper Narrative Structure

B159 follows a clear contest-paper structure:

1. problem restatement and production-flow figure,
2. problem-by-problem analysis,
3. assumptions and symbols,
4. Q1 statistical test,
5. Q2 enumeration and result table,
6. Q3 state-decision model and DP,
7. Q4 Bayesian uncertainty,
8. sensitivity analysis and model evaluation,
9. appendix code.

The abstract is relatively strong because it distills the whole model chain instead of only listing the four questions. Its weakness is that some result statements depend on code/tables that are not independently verified.

## 14. Full-Problem Strengths

- The paper connects all four problems through defect-rate evidence and production decisions.
- Q2 has a concrete enumeration structure and clear decision indicator.
- Q3 recognizes that full enumeration does not scale and switches to state-decision modeling.
- Q4 treats sampled defect rates as uncertain instead of fixed values.
- The paper includes a sensitivity-analysis idea for prior hyperparameters.

## 15. Full-Problem Risks And Weaknesses

- Q1 sample-size decision depends on subjective weights, and the paper does not fully align with the official lecture's DQL/AQL/OC framing.
- Q3 DP optimality cannot be verified from OCRed appendix code.
- The appendix code is visible but not reliably runnable after OCR.
- Some exact formulas and symbols are corrupted by OCR.
- Bayesian Q4 is an author route; official guidance also accepts interval/worst-case confidence treatment.
- The paper's numerical values cannot be checked against submitted source files.

## 16. Transferable Experience

1. Treat sampling as the producer of decision uncertainty, not as an isolated statistics exercise.
2. Before optimizing production decisions, define the economic indicator.
3. Enumerate small decision spaces; move to state-decision or dynamic programming when the production graph grows.
4. Audit recycled-material quality state after disassembly.
5. In Q4-style problems, propagate sampling uncertainty into downstream decisions.
6. Use decision tables that show both strategy and indicator value.

## 17. Non-Transferable Parts

- B159's exact weights for the Q1 decision function.
- The exact sample size `n=43`.
- Reported profits such as 56.7 yuan and 54.2 yuan.
- The exact 16-strategy formulas without rederiving for the target problem.
- The assumption that all-or-none inspection is adequate for every multi-stage system.

## 18. Recommended Knowledge Cards

| Card | Type | Purpose |
|---|---|---|
| `CUMCM_2024_B_sampling_to_decision_uncertainty_chain` | problem_decomposition | connect Q1 sampling, Q2/Q3 decisions, and Q4 uncertainty |
| `CUMCM_2024_B_hypothesis_test_sampling_acceptance_plan` | model_module | sampling plan with defect-count threshold and confidence/risk |
| `CUMCM_2024_B_expected_profit_decision_enumeration` | model_module | Q2-style finite decision enumeration |
| `CUMCM_2024_B_multistage_state_decision_dp` | model_module | Q3-style production graph state decision |
| `CUMCM_2024_B_defect_rate_to_decision_model_interface` | model_interface | defect-rate evidence to profit model |
| `CUMCM_2024_B_uncertain_defect_rate_propagation` | validation_pattern | Q4 uncertainty propagation |
| `CUMCM_2024_B_decision_basis_indicator_reporting` | writing_pattern | strategy table and indicator reporting |

## 19. Confidence And Limitations

Overall confidence: medium-high for task structure and reusable logic; medium for exact formulas and numerical reproduction.

The analysis is strong enough for training cards and candidate pipeline extraction. It is not strong enough to treat B159's code or numerical tables as verified reproducible artifacts.
