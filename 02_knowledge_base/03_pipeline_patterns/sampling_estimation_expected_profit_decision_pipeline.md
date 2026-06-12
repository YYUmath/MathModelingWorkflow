# Sampling Estimation Expected-Profit Decision Pipeline

## Metadata

| Field | Value |
|---|---|
| pattern_id | `sampling_estimation_expected_profit_decision_pipeline` |
| maturity | validated_reference |
| evidence_count | 1 |
| validation_evidence | `06_outputs/mock_judging_2023b_2024bc_second_pass.md` |
| source_cases | `CUMCM_2024_B_case_study` |
| source_type | official problem + official excellent paper + official guidance |
| created | 2026-05-17 |

## Problem Features

Use this pattern when:

- an early subproblem estimates or tests a quality/risk parameter,
- later subproblems consume that parameter in cost/profit decisions,
- decisions include inspection, rejection, replacement, disassembly, repair, or reuse,
- uncertainty in the estimated parameter must be propagated in a later subproblem,
- the paper must report both strategy and decision indicator.

## Stage Mapping

| Stage | Model role | Output |
|---|---|---|
| sampling rule | decide sample size and defect-count threshold | accept/reject rule or parameter confidence bound |
| deterministic decision model | use known defect rates in expected profit/cost | ranked strategies |
| quality-state interface | track known-good, known-bad, and unknown components | valid state transitions |
| multi-stage extension | extend decision logic over a production graph | stage-wise strategy |
| uncertainty propagation | rerun decisions using interval, worst-case, or posterior distribution | robust strategy or decision-change table |
| presentation layer | define indicator and show strategy table | auditable paper result |

## Interface Table

| Producer | Consumer | Interface |
|---|---|---|
| sampling model | deterministic decision model | point estimate, confidence bound, or posterior distribution |
| inspection decision | assembly stage | quality-state update |
| disassembly decision | reuse stage | recovered item type and required follow-up inspection |
| expected-profit model | strategy comparison | indicator value and unit |
| uncertainty propagation | final recommendation | changed or stable decision under parameter uncertainty |

## Verification Gates

- Sampling rule records both `n` and allowed/rejected defective count.
- Economic objective is explicitly defined before ranking strategies.
- Strategy enumeration is complete for the stated decision space.
- Disassembly never converts unknown quality into known qualified status without inspection.
- Q4-style uncertainty changes only parameter representation, not the entire model logic.
- Decision tables include units and explain whether the indicator is batch-level or qualified-product-level.

## Unsuitable Problems

- Problems where sampled data does not feed downstream decisions.
- Pure prediction problems with no inspection/replacement/reuse decision.
- Problems where the objective is qualitative ranking rather than expected economic outcome.

## Blind-Imitation Risks

- Copying a sample-size formula without defect-count thresholds.
- Ranking by profit while silently switching the definition of profit.
- Treating estimated defect rates as exact truth in uncertainty subproblems.
- Claiming DP global optimality without state-space and transition verification.

## Maturity Note

This pattern is a validated reference, not a stable pipeline.

Validation evidence:

1. one official-source case study: `CUMCM_2024_B_case_study`;
2. one second-pass mock-judging review: `06_outputs/mock_judging_2023b_2024bc_second_pass.md`.

This supports using the pattern as a reviewed route reference with caveats. It does not support promotion to `reusable_template`, `stable_pipeline`, or `SKILL.md` rule until a runnable sampling-to-decision engine, quality-state transition audit, uncertainty propagation output, and artifact manifest exist.
