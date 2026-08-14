---
card_id: HuaShuCup2026_C_long_paper_claim_evidence_format_audit
source_material: project:HuaShuCup2026_C_CalcPowerCoordination
source_case: 02_knowledge_base/01_case_studies/HuaShuCup2026_C_compute_power_coordination_project_case.md
evidence_source: 09_audit/HuaShuCup2026_C_knowledge_deposition_evolution_review_20260811.md; 08_paper/figures/final-flow-outline.md; 08_paper/key_code_manifest.md
knowledge_type: writing_pattern
task_tags: competition_paper; multi_question; result_reporting; final_audit; format_compliance
model_tags: claim_evidence_map; baseline_boundary; optimization_writing; reproducibility
data_tags: result_table; figure; code_path; audit_record; AI_disclosure
domain_tags: general_competition_project
recommended_views: writing_view; validation_view; visualization_view; reproducibility_view
pipeline_position: long_manuscript_finalization
input_type: completed question sections, result tables, figures, code artifacts and contest rules
output_type: auditable long-form manuscript and submission package
applicable_conditions: multi-question competition paper with model chain, quantitative results and appendices
unsuitable_conditions: short proof-only paper or when official format is not yet known
reusable_parts: claim-evidence order; feasible-versus-status-reference labeling; code-to-figure mapping; final residual scan
non_reusable_parts: this project's page count, wording, figures, section names and numerical claims
transferability: medium-high
risk_of_blind_imitation: medium
recommended_combinations: chinese-paper-writer; model-validity-auditor; visualization-designer; code-reproduction-orchestrator
reproduction_suggestions: create a question-level evidence packet and a final artifact audit before layout polishing
---

# Writing Strategy Card

## Strategy Definition

- Strategy Level: section / evidence placement / final audit
- Rhetorical Job: turn a long multi-question manuscript into a traceable argument rather than a sequence of formulas and output screenshots.
- Reader Problem Solved: distinguish what is optimized, what is only compared, which numerical result supports each conclusion, and whether all constraints hold.
- Output Created: a claim-evidence map, constrained baseline labels, a format checklist and a final residual scan.

## Trigger And Input Evidence

- Trigger: the paper includes forecast accuracy, multiobjective solutions, infeasible reference states, scenario boundaries, figures and code appendices.
- Required Input Evidence: executable result tables, feasibility audit, figure source paths, official format/AI requirements and code manifest.
- Required Previous Section Or Model Result: accepted per-question result packets.
- Active Contest Or Paper Constraints: no unsupported gain claim; appendices cannot substitute for body explanation; infeasible baseline cannot be presented as a same-constraint competitor.

## Reusable Move Sequence

```text
state the decision object and hard constraints
-> give a compact result/audit table
-> interpret the main observed change and its mechanism
-> state the comparison boundary or limitation
-> point to downstream decision or next question
```

The sequence forces a result paragraph to explain why a number matters and where it does not apply. It prevents both formula narration and percentage-only claims.

## Applicable And Unsuitable Conditions

| Applicable conditions | Unsuitable conditions | Required localization |
|---|---|---|
| optimization, scheduling, simulation or scenario paper with runnable outputs | section has no result yet, or only gives theoretical proof | replace “improved” with the actual metric, comparator, mechanism and scope |

## Evidence And Maturity

- Source Cases: one project review case.
- Evidence Count: 1
- Positive Language Evidence Count: 0
- Source Eligibility Audit Status: not_run; project case is not positive excellent-paper language evidence.
- Structure-Only Or Negative Cases: long manuscript audit exposed residual text, mismatched indicators, incomplete code appendix and AI-disclosure mismatch.
- Maturity: candidate
- Pressure Test Status: not_run
- Human Approval: pending
- Conflicting Evidence: the project has a comprehensive long draft but does not yet have a reproducibly rebuildable asset bundle.

## Blind-Imitation Risk

- What must not be copied: exact long-paper prose, numerical reductions, or the project’s page structure.
- Common misuse: adding a table or flowchart without stating the claim it proves; treating a non-feasible attachment state as a direct benchmark; presenting code listing as reproducibility.
- Evidence or logic that must be rebuilt: every result table, comparison baseline, figure interpretation and official format rule.

## Validation Record

| Test case | Section type | Expected gain | Observed gain | Failure or boundary | Decision |
|---|---|---|---|---|---|
| HuaShuCup 2026 C reconstruction audit | multi-question optimization paper | expose unsupported or inconsistent claims before final layout | detected stale WAPE, baseline boundary, AI disclosure and raw-TeX-as-Word issues | source assets missing, so full rebuild not yet possible | candidate only |
