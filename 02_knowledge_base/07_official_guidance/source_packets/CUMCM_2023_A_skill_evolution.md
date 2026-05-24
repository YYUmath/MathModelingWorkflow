# CUMCM 2023 A Skill Evolution Recommendation

## 1. New Knowledge Summary

| Source | New insight | Current storage | Suggested action |
|---|---|---|---|
| Official guidance | Mechanism evaluator should precede optimization in physical design problems | case study; cards; candidate pipeline | consider adding to modeling schema references after more mechanism-plus-optimization cases |
| Official guidance | Shadow/blocking and truncation require separate modeling granularity | guidance note; model cards | keep as mechanism/validation references |
| Official guidance | Coarse-to-fine structured search and orthogonal design can use problem structure | model-module card; candidate pipeline | consider optimization reference update after repeated evidence |
| Official guidance | Blind intelligent algorithms are discouraged when variables, fitness, and structure are unclear | pitfall card | candidate misuse warning for `modeling-idea-analyzer` and `optimization-modeling-expert` |
| A0165 + official templates | Result workbooks and rated-output thresholds require independent audit | validation card; reproduction note | candidate checklist update after repeated template-output cases |

## 2. Skill Reference Update Candidates

| Target Skill | Reference file | Proposed addition | Reason | Evidence count | Priority |
|---|---|---|---|---|---|
| `modeling-idea-analyzer` | `references/modeling_schema_library.md` | Add "physical evaluator before optimizer" schema | 2023A strongly separates mechanism evaluator from solver choice | 1 | medium-high |
| `mechanism-modeling-expert` | `references/` candidate | Add optical/geometric component-chain pattern | Mechanism decomposition is central to the official guidance | 1 | medium |
| `optimization-modeling-expert` | `references/` candidate | Add structured search before black-box heuristic warning | Official guidance explicitly warns against blind intelligent algorithms | 1 | medium-high |
| `model-feasibility-tester` | `checklists/` candidate | Add rated-threshold and template audit gate | Official result files and 60 MW constraint are hard acceptance conditions | 1 | medium-high |
| `model-interface-auditor` | `references/` candidate | Add coordinate-transform and evaluator-to-optimizer interface pattern | Prevents disconnected optimization from physical evaluator | 1 | medium |
| `visualization-designer` | `references/` candidate | Add component-efficiency table plus layout/audit pairing | Mechanism problems need figures tied to validation | 1 | low-medium |

## 3. SKILL.md Update Candidates

| Target Skill | Proposed change | Reason | Evidence count | Risk | Priority |
|---|---|---|---|---|---|
| none | none | The user asked to train first and optimize Skills after all batch units | 1 | overfitting from one heliostat case | none |

## 4. Pipeline Update Candidates

| Pipeline file | Proposed change | evidence_count | maturity | source_cases | should_update_after_more_cases |
|---|---|---|---|---|---|
| `02_knowledge_base/03_pipeline_patterns/optical_efficiency_structured_search_pipeline.md` | create candidate pipeline | 1 | candidate | CUMCM_2023_A | yes |

## 5. New Skill Candidates

| Proposed Skill | Scope | Reason | Evidence count | Priority |
|---|---|---|---|---|
| none | none | Existing mechanism, optimization, interface, validation, and code workflow skills can absorb the pattern | 1 | none |

## 6. Do-Not-Update List

- Do not add heliostat-specific formulas to `SKILL.md`.
- Do not treat ternary search as a default optimization method.
- Do not treat Monte Carlo height adjustment as a general proof of optimality.
- Do not ban all intelligent algorithms universally; preserve the official warning as a misuse condition.
- Do not update core Skill instructions from a single source case.

## 7. Required Human Approval

If the user later approves support-layer updates after more batch units, likely files are:

- `.agents/skills/modeling-idea-analyzer/references/modeling_schema_library.md`
- `.agents/skills/optimization-modeling-expert/references/structured_search_vs_heuristic_misuse.md`
- `.agents/skills/mechanism-modeling-expert/references/geometric_optical_efficiency_chain.md`
- `.agents/skills/model-interface-auditor/references/coordinate_transform_evaluator_interface.md`
- `.agents/skills/model-feasibility-tester/checklists/rated_threshold_template_audit.md`
- `.agents/skills/visualization-designer/references/component_efficiency_layout_audit_reporting.md`

## 8. Update Log Entry Draft

```text
### 2026-05-18-cumcm-2023-a-training

- Source cases: CUMCM_2023_A official problem statement and attachments, A0165 official excellent paper, official Wu Mengda A题讲评.
- Added: case study, official guidance note, knowledge cards, modeling-idea report, reproduction note, presentation note, and candidate optical-efficiency structured-search pipeline.
- Skill action: no direct Skill modification; defer support-layer optimization until more batch units are trained.
- Reason: one source case is not enough to change core Skill instructions, and A0165's search route has artifact-verification limitations.
```
