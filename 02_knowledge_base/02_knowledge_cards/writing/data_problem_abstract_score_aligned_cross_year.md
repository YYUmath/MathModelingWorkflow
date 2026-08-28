---
card_id: data_problem_abstract_score_aligned_cross_year
source_case: CUMCM_2022_C_C155; CUMCM_2023_C_C228; CUMCM_2024_C_C038
source_paper: official excellent papers C155, C228, C038
evidence_source: CUMCM_2025_overall_evaluation; CUMCM_2026_C_multiyear_commentary; CUMCM_2026_format_notice
knowledge_type: writing_pattern
task_tags: abstract_writing; data_modeling; scoring_alignment; claim_evidence
model_tags: data_preprocessing; statistical_modeling; prediction_validation; optimization_interface
data_tags: compositional_small_sample; sparse_time_panel; constrained_decision_data; repeated_observation
domain_tags: general_data_problem
recommended_views: writing_view; validation_view
pipeline_position: after all question packets are accepted and before full-paper release
input_type: final question results, validation evidence, official scoring guidance, multiple official cases
output_type: score-aligned abstract and sentence-level evidence map
transferability: high
risk_of_blind_imitation: medium
---

# Data-Problem Abstract: Cross-Year Score-Aligned Evidence Chain

## 1. Core reusable experience

For a data-oriented problem, keep the team's concise opening plus question-level
paragraph habit, but let evidence density determine paragraph length. A data
paragraph should normally answer this chain:

```text
question target
-> material data condition
-> problem-specific mathematical object
-> common validation contract
-> principal metric or uncertainty
-> decision use, applicability boundary, or downstream handoff
```

The chain is a reader-and-evidence sequence, not mandatory wording.

## 2. Evidence triangulation rule

No single year, paper, abstract, algorithm, or award example is a judging
standard. Use at least three source roles:

| Source role | What it can decide | What it cannot decide |
|---|---|---|
| official evaluation or format rule | scoring dimensions, compliance, common failure signals | detailed model or sentence template |
| official problem-specific or multi-year commentary | data semantics, preprocessing cautions, professional validity | universal structure for every data problem |
| multiple official excellent-paper cases from different years | candidate narrative order, evidence placement, concise expression | official scoring weights or universally optimal wording |

If the sources conflict, preserve the conflict and prioritize the current
problem, mathematical validity, official guidance, and reproducible evidence.

## 3. Cross-year evidence

| Case or guidance | Reusable abstract lesson | Non-transferable part |
|---|---|---|
| 2022 C / C155 | expose compositional-data validity, small-sample classification, and sensitivity boundaries | specific CLR-like processing, deleted samples, and classifier choice |
| 2023 C / C228 plus official guidance | connect sparse transaction panels to demand, pricing, replenishment, and decision feasibility | LSTM, PSO, or association mining as default tools |
| 2024 C / C038 plus official guidance | connect uncertain data and correlations to constrained plans and template feasibility | DEGA, CVaR, or paper-specific thresholds |
| 2025 C in the official multi-year commentary | repeated observations, subgroup imbalance, BMI grouping, and leakage-aware validation must be respected | treating one displayed 2025 paper as the sole writing benchmark |

## 4. Score-facing checks

Before release, every data-question paragraph should make it possible to answer:

1. Is the data treatment faithful to the real observation unit, group structure,
   time order, missingness, and sample size?
2. Does the model express the actual relation, prediction, classification,
   uncertainty, or decision object rather than a list of algorithms?
3. Were serious candidates compared under the same split, metric, and output
   definition?
4. Is the main numerical result stated with a metric, range, uncertainty, or
   applicability boundary?
5. Does the result support the next question or final decision?

These checks align with the broad official dimensions of reasonable
assumptions, modeling creativity, correct results, and clear expression. They
are not a fabricated numerical scoring formula.

## 5. Applicable and unsuitable conditions

Applicable when the problem contains statistical description, prediction,
classification, clustering, evaluation, or data-driven optimization.

Do not apply mechanically when:

- the data question is secondary to a mechanism proof and the evidence sequence
  is better organized by mechanism;
- the contest explicitly specifies another abstract structure;
- final results and validation evidence are not yet available;
- a model name is being used as a substitute for data semantics or validation.

## 6. Blind-imitation risk and reproduction suggestion

The main risk is to copy a polished paragraph from one award paper while
ignoring different sampling units, time structure, validation leakage, or
decision interfaces. Reproduce this card by auditing at least three years of
official cases plus current official evaluation/guidance, then create a
sentence-level table:

| Abstract sentence | Data condition | Model object | Validation | Metric/result | Boundary/downstream use |
|---|---|---|---|---|---|

Any unsupported cell requires revision, deletion, or an explicit limitation.
