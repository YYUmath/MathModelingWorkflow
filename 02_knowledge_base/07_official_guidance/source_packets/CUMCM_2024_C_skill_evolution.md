# CUMCM 2024 C Skill Evolution Recommendation

## 1. New Knowledge Summary

| Source | New insight | Current storage | Suggested action |
|---|---|---|---|
| Official problem and templates | Result workbooks are formal artifacts and must be audited, not treated as secondary tables | case study; reproduction note; cards | keep as validation and code-reproduction cards; consider checklist after repeated template-output cases |
| Official guidance | Crop planning should be framed as mathematical programming with explicit variables, objectives, and constraints | guidance note; model-module card; candidate pipeline | add to modeling schema references after more optimization cases |
| Official guidance | Hard agronomic constraints and soft management preferences should be separated | guidance note; cards | consider `model-validity-auditor` checklist update after batch comparison |
| Official guidance | Heuristics are acceptable only with feasibility and approximate-quality evidence | guidance note; validation card | consider feasibility-test checklist update after repeated heuristic cases |
| C038 paper | CVaR and correlation analysis can extend a deterministic planting model | case study; model-module cards | keep as optional route, not a default method |

## 2. Skill Reference Update Candidates

| Target Skill | Reference file | Proposed addition | Reason | Evidence count | Priority |
|---|---|---|---|---|---|
| `modeling-idea-analyzer` | `references/modeling_schema_library.md` | Add "multi-year crop planning with workbook-to-template optimization" schema | Official C题 provides a complete progressive optimization chain | 1 | medium |
| `pipeline-pattern-matcher` | `references/` candidate | Add crop-planning uncertainty pipeline as candidate class | Full-problem chain is reusable but currently single evidence case | 1 | medium |
| `model-feasibility-tester` | `checklists/` candidate | Add official-template and hard-constraint audit gate | Official templates and guidance make artifact checking essential | 1 | medium-high |
| `model-interface-auditor` | `references/` candidate | Add production-normal-sales-surplus interface pattern | Prevents invalid profit calculations | 1 | medium-high |
| `code-reproduction-orchestrator` | `references/` candidate | Add workbook-to-result-template reproduction pattern | Several contest problems require external result files | 1 | medium |
| `visualization-designer` | `references/` candidate | Add strategy heatmap plus feasibility table pairing | Heatmaps need audit evidence to avoid decorative use | 1 | low-medium |

## 3. SKILL.md Update Candidates

| Target Skill | Proposed change | Reason | Evidence count | Risk | Priority |
|---|---|---|---|---|---|
| none | none | The current batch policy says Skills should be optimized after all planned units are trained | 1 | overfitting from one crop-planning case | none |

## 4. Pipeline Update Candidates

| Pipeline file | Proposed change | evidence_count | maturity | source_cases | should_update_after_more_cases |
|---|---|---|---|---|---|
| `02_knowledge_base/03_pipeline_patterns/multi_year_crop_planning_uncertainty_pipeline.md` | create candidate pipeline | 1 | candidate | CUMCM_2024_C | yes |

## 5. New Skill Candidates

| Proposed Skill | Scope | Reason | Evidence count | Priority |
|---|---|---|---|---|
| none | none | Existing optimization, interface, validation, visualization, and code workflow skills can absorb the knowledge | 1 | none |

## 6. Do-Not-Update List

- Do not make DEGA or GA the default route for crop-planning problems.
- Do not promote CVaR as mandatory; it is one risk-model option.
- Do not promote correlation heatmaps as sufficient evidence without model integration.
- Do not update `SKILL.md` from this single C题 source case.

## 7. Required Human Approval

If the user later approves support-layer updates after more batch units, likely files are:

- `.agents/skills/modeling-idea-analyzer/references/modeling_schema_library.md`
- `.agents/skills/model-interface-auditor/references/production_sales_surplus_interface.md`
- `.agents/skills/model-feasibility-tester/checklists/official_template_feasibility_checklist.md`
- `.agents/skills/code-reproduction-orchestrator/references/workbook_to_template_reproduction.md`
- `.agents/skills/visualization-designer/references/strategy_heatmap_with_audit_table.md`

## 8. Update Log Entry Draft

```text
### 2026-05-17-cumcm-2024-c-training

- Source cases: CUMCM_2024_C official problem statement and attachments, C038 official excellent paper, two official C题讲评 lectures.
- Added: case study, official guidance note, source packet, knowledge cards, modeling-idea report, reproduction note, presentation note, and candidate crop-planning pipeline.
- Skill action: no direct Skill modification; defer support-layer optimization until more batch units are trained.
- Reason: one source case is not enough to change core Skill instructions, and C038's DEGA route is an author choice rather than an official default.
```
