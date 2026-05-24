# CUMCM 2024 B Official Guidance Note

## 1. Source Verification

| Field | Value |
|---|---|
| guidance_id | `CUMCM_2024_B_official_guidance` |
| contest | CUMCM / 高教社杯全国大学生数学建模竞赛 |
| year | 2024 |
| problem | B |
| title | `生产过程中的决策问题` |
| official URL | https://dxs.moe.gov.cn/zx/a/hd_sxjm_sxjmstjp_2024sxjmstjp/241127/1980968.shtml |
| source organization | China University Student Online / 全国大学生数学建模竞赛 official display |
| speaker shown in OCR | 薛毅，北京工业大学 |
| access date | 2026-05-17 |
| local OCR | `00_raw_papers/CUMCM_2024_B/official_guidance_ocr.txt` |
| confidence | medium-high |

## 2. Reading Note

- Reading method: official page images were downloaded and OCRed with the local `paddleocr-local` environment.
- Verifiable range: 72 page images.
- Confidence reduction: formulas, table symbols, and some English abbreviations have OCR noise, but the problem-by-problem logic is readable.

## 3. Official Guidance By Problem

### Problem 1: Sampling Inspection

The lecture frames the first problem as one-sided hypothesis testing, but it also stresses that a practical sampling plan is not just a closed-form sample-size formula.

Reusable guidance:

- The rejection decision should depend on both sample size and observed defective count.
- For the 95% rejection condition, the lecture gives examples such as 3 samples with 2 defectives, 34 samples with 7 defectives, and 110 samples with 17 defectives as rejection-boundary style calculations.
- For the 90% acceptance condition, the lecture connects the upper confidence limit with the maximum acceptable bad-quality level, and discusses DQL, AQL, and OC curves.
- Sequential probability ratio testing is discussed as a possible idea, but the lecture notes that ordinary SPRT does not directly satisfy the contest demand for a minimum fixed sampling count; truncated variants are needed if used.
- A key competition comment is that whether a common formula is used is less important than whether the sampling count is related to the observed defective count.

Training interpretation:

- Store this as a `validation_pattern` and `model_module` idea, not as one mandatory formula.
- Avoid treating a sample-size formula independent of the observed defect count as a complete answer.

### Problem 2: Two-Part Production Decision

The lecture decomposes production decisions into part inspection, finished-product inspection, and handling of defective finished products.

Reusable guidance:

- Enumerate decision strategies explicitly before computing indicators.
- If a defective product is disassembled and some parts were not previously inspected, those parts must be inspected after disassembly to prevent defective parts from circulating indefinitely.
- The expected-profit or expected-cost definition must be stated. The lecture distinguishes average cost/profit over a production batch from cost/profit per qualified finished product.
- Simulation can be used as a check against expected-value formulas, not as a substitute for the decision model.

Training interpretation:

- This is a strong source for an expected-profit decision-enumeration card.
- It also supports a model-interface card: disassembly changes the quality-status information available to later stages.

### Problem 3: Multi-Stage Generalization

The lecture treats the 8-part, 3-semi-product, final-product system as a generalization of Problem 2, but simplifies the strategy space.

Reusable guidance:

- Define the production graph and stage interfaces before optimization.
- In the semi-product stage, detection can turn a probabilistic quality state into a known qualified state for the final assembly stage.
- If semi-products were already inspected, the final assembly stage should not pretend their defect rates are still unknown.
- The lecture's final strategy is presented as a good solution, not necessarily a proven global optimum.

Training interpretation:

- Store the production-stage state handoff as reusable knowledge.
- Do not copy the all-or-none simplification as a universal optimization rule.

### Problem 4: Defect Rates From Sampling

The lecture suggests handling sampled defect rates through interval estimation or confidence-level worst-case substitution before rerunning the Problem 2/3 decision logic.

Reusable guidance:

- Parameter uncertainty should be propagated into downstream decisions.
- Worst-case confidence bounds can change the optimal inspection strategy.
- The lecture example indicates that more conservative defect-rate estimates lead to broader inspection.

Training interpretation:

- This should update validation thinking: sampled parameters are not fixed ground truth.
- It should remain a card/checklist candidate until repeated across cases.

## 4. Competition Paper Comments

The guidance explicitly warns against mechanically using formulas or online answers without adapting them to the problem. It also shows examples where answers compare strategy costs/profits visually but may not correctly respect the sampling and decision logic.

Transferable writing lesson:

- State the decision objective and indicator definition before presenting results.
- Present decision tables with enough columns to show the action and the indicator value.
- Use figures such as OC curves only when they clarify risk behavior, not as decorative statistical plots.

## 5. Difference From B159 Excellent Paper

| Topic | Official guidance | B159 paper | Training boundary |
|---|---|---|---|
| Q1 sampling | DQL/AQL/OC curve; sampling plan should involve sample size and observed defect count | Hypothesis-test power and subjective cost-effectiveness decision function; reports an optimal sample size such as `n=43` under chosen weights | Treat B159's objective function as one possible author choice, not official guidance. |
| Q2 decision | Expected cost/profit under explicit strategies; simulation as check | Expected profit per qualified product over 16 strategies | Broadly aligned, but indicator definition must be stated. |
| Q3 generalization | Simplified multi-stage analysis; result may be good but not necessarily optimal | State-decision dynamic programming with memoization; reports 56.7 yuan | DP is reusable if interfaces and state space are explicit; reported value is paper-specific. |
| Q4 uncertainty | Interval estimation / confidence-level worst-case substitution | Bayesian Beta posterior integration and sensitivity analysis; reports 54.2 yuan | Both are legitimate uncertainty routes; do not merge them into one official requirement. |

## 6. Reusable Guidance To Store

1. Sampling decisions must include both sample size and defect-count threshold.
2. Production decisions need a clear objective definition: batch-level average profit or qualified-product profit.
3. Disassembly creates an information-state interface; uninspected recycled parts must be inspected before reuse.
4. Multi-stage production models must pass quality-state information between stages.
5. Sampled defect rates must be propagated as uncertainty, interval, or conservative bound, not treated as certain truth.

## 7. Do-Not-Generalize Notes

- Do not treat any single `(n, L)` sampling scheme as universal without specifying `p0`, `p1`, `alpha`, `beta`, and distribution approximation.
- Do not treat B159's Bayesian route as official guidance; it is a paper choice.
- Do not claim official result artifacts are verified; no separate submitted result files were available in this training packet.
