---
card_id: cross_case_abstract_claim_evidence_failure_patterns
source_case: cross_case:CUMCM_2024_A;CUMCM_2023_C;WZU2026_A_EV_Battery
source_paper: official excellent paper presentation notes and project final submission distillation
evidence_source: CUMCM_2024_A_after_body_abstract_model_chain; WZU2026_A_after_body_abstract_distillation; CUMCM_2023_C_data_collection_reasoning_pattern
knowledge_type: writing_pattern
task_tags: abstract_writing; claim_evidence; paper_structure; final_polish
model_tags: model_chain_summary; decision_chain; evidence_map
data_tags: abstract_draft; final_result; audit_report
domain_tags: general_competition_paper
recommended_views: writing_view; validation_view
pipeline_position: after full paper body and final audit
input_type: completed paper body, final results, validation evidence, current abstract
output_type: revised abstract and sentence-level claim-evidence map
transferability: high
risk_of_blind_imitation: low-medium
---

# Cross-Case Abstract Claim-Evidence Failure Patterns

## 1. Core reusable experience

The abstract should be written after the body is complete, then checked sentence by sentence against model outputs, figures, tables, or cited sources.

Recommended chain:

```text
problem contradiction -> model chain -> core results -> validation evidence -> bounded conclusion
```

## 2. Common failure patterns

| Failure pattern | Symptom | Repair |
|---|---|---|
| question-by-question listing only | abstract reads like a plan rather than a whole-paper conclusion | group the paper by model chain and evidence logic |
| unsupported performance adjective | words such as good, excellent, robust, effective appear without evidence | cite sensitivity, robustness, comparison, or remove the adjective |
| missing boundary | scenario or estimated result is written as a universal fact | add parameter or data boundary |
| method-name stacking | abstract lists models but not why they connect | state each model's role and handoff |
| result without source | numerical conclusion appears without table/figure/code support | map sentence to artifact before finalizing |

## 3. Evidence sources

| Source | Reusable lesson | Boundary |
|---|---|---|
| CUMCM 2024 A | dependent subproblems should be abstracted as a model chain | do not copy A163 wording or case terminology |
| CUMCM 2023 C | data-panel construction and decision chain need concise explanation | do not promote retail-specific cleaning choices |
| WZU2026 A | final abstract should distill full-paper results and robustness after body completion | project language itself is not a style exemplar |

The WZU project contributes only a negative/evidence-chain case. It does not
count as positive excellent-paper language evidence.

## 4. Applicable conditions

- The paper has a connected model chain.
- Final results and validation evidence already exist.
- The current abstract lists subproblems mechanically or overclaims.

## 5. Unsuitable conditions

- Early modeling design before results are generated.
- Contest instructions explicitly require a rigid question-by-question abstract.

## 6. Reproduction suggestions

Create a sentence-level table before final abstract delivery:

| Abstract sentence | Claim type | Supporting evidence | Boundary or limitation |
|---|---|---|---|

If a sentence has no evidence, revise or remove it.
