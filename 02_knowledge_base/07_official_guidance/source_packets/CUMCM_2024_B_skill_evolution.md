# CUMCM 2024 B Skill Evolution Recommendation

## 1. New Knowledge Summary

| Source | New insight | Current storage | Suggested action |
|---|---|---|---|
| Official guidance | Sampling plans should connect sample size, defect-count threshold, confidence/risk, and OC/DQL/AQL logic | guidance note; cards | keep as validation/model-module cards; consider checklist after repeated sampling cases |
| Official guidance + B159 | Production decision models require explicit indicator definitions before strategy ranking | case study; cards | add to writing and model-validity candidate checklist after more cases |
| Official guidance + B159 | Disassembly creates a quality-state interface; uninspected recycled parts must be inspected | model-interface card | consider model-interface reference update after more cases |
| B159 | Q3 can move from enumeration to state-decision DP when the production graph grows | model-module card; candidate pipeline | keep as candidate pipeline |
| Official guidance + B159 | Q4 should propagate sampled defect-rate uncertainty into Q2/Q3 instead of treating estimates as fixed truth | validation card | consider validation checklist update after repeated cases |

## 2. Skill Reference Update Candidates

| Target Skill | Reference file | Proposed addition | Reason | Evidence count | Priority |
|---|---|---|---|---|---|
| `modeling-idea-analyzer` | `references/modeling_schema_library.md` | Add "sampling-estimation to expected-profit production decision" schema | Strong full-problem chain in this official case | 1 | medium |
| `model-interface-auditor` | `references/` candidate | Add quality-state interface pattern for disassembly/reuse | Prevents invalid reuse of uncertain components | 1 | medium |
| `model-validity-auditor` | `checklists/` candidate | Add sampled-parameter uncertainty check | Q4 shows estimates should not be treated as exact truth | 1 | medium |
| `chinese-paper-writer` | `references/` candidate | Add decision-basis-and-indicator reporting pattern | Official guidance stresses decision basis and indicator results | 1 | low-medium |
| `pipeline-pattern-matcher` | `references/` candidate | Add candidate pipeline class for sampling -> decision -> uncertainty rerun | Reusable full-problem chain | 1 | medium |

## 3. SKILL.md Update Candidates

| Target Skill | Proposed change | Reason | Evidence count | Risk | Priority |
|---|---|---|---|---|---|
| none | none | The user requested continuing batch training first and optimizing Skills after all units | 1 | overfitting from one case | none |

## 4. Pipeline Update Candidates

| Pipeline file | Proposed change | evidence_count | maturity | source_cases | should_update_after_more_cases |
|---|---|---|---|---|---|
| `02_knowledge_base/03_pipeline_patterns/sampling_estimation_expected_profit_decision_pipeline.md` | create candidate pipeline | 1 | candidate | CUMCM_2024_B | yes |

## 5. New Skill Candidates

| Proposed Skill | Scope | Reason | Evidence count | Priority |
|---|---|---|---|---|
| none | none | Existing modeling, interface, validation, and writing skills can absorb the pattern | 1 | none |

## 6. Do-Not-Update List

- Do not update `SKILL.md` from this single B题 source case.
- Do not promote B159's Bayesian Q4 route as the default official route.
- Do not promote B159's sample-size decision function as the default sampling model.
- Do not add a new production-quality-control skill until repeated official cases show a distinct workflow need.

## 7. Required Human Approval

If the user later approves a skill support update after more batch cases, likely files are:

- `.agents/skills/modeling-idea-analyzer/references/modeling_schema_library.md`
- `.agents/skills/model-interface-auditor/references/quality_state_reuse_interface.md`
- `.agents/skills/model-validity-auditor/checklists/sampled_parameter_uncertainty_checklist.md`
- `.agents/skills/chinese-paper-writer/references/competition_decision_result_reporting.md`
- `.agents/skills/pipeline-pattern-matcher/references/sampling_decision_uncertainty_pipeline.md`

## 8. Update Log Entry Draft

```text
### 2026-05-17-cumcm-2024-b-training

- Source cases: CUMCM_2024_B official problem statement, B159 official excellent paper, official B题讲评.
- Added: case study, official guidance note, knowledge cards, and candidate pipeline for sampling-estimation -> expected-profit production decision -> uncertainty propagation.
- Skill action: no direct Skill modification; defer support-layer optimization until more batch units are trained.
- Reason: one source case is not enough to change core Skill instructions.
```
