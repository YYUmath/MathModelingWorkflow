# CUMCM 2023 B Skill Evolution Recommendation

## 1. New Knowledge Summary

| Source | New insight | Current storage | Suggested action |
|---|---|---|---|
| Official guidance | Complex bathymetry can be partitioned by contour behavior and approximated by local planes before route design. | case study, pipeline, cards | Skill reference candidate for `pipeline-pattern-matcher` and `optimization-modeling-expert` |
| Official guidance | Actual overlap and leakage must be checked on original/interpolated data, not only on the fitted planning model. | validation card | Checklist candidate for `model-validity-auditor` |
| Official guidance | Curved or nonparallel lines require a new overlap definition and solver plan. | pitfall card | Misuse-warning reference candidate |
| B477 paper | Heuristic search can be used after geometry and audit interfaces are clear, but should not replace them. | case study, pitfall card | Knowledge card only for now |

## 2. Skill Reference Update Candidates

| Target Skill | Reference file | Proposed addition | Reason | Evidence count | Priority |
|---|---|---|---|---|---|
| `modeling-idea-analyzer` | model misuse warnings | For route/path coverage problems, require overlap-definition and audit-interface checks before proposing curved/nonparallel lines. | official guidance explicitly discusses this risk | 1 | medium |
| `pipeline-pattern-matcher` | pipeline schema library | Add candidate schema: geometry coverage -> route planning -> actual coverage audit. | reusable full-problem chain | 1 | medium |
| `model-validity-auditor` | checklist | Add audit item for checking planned routes on original/interpolated terrain rather than fitted surrogate only. | official guidance | 1 | medium-high |

## 3. SKILL.md Update Candidates

No `SKILL.md` updates now. This is one source case; keep lessons in cards, references, and candidate pipeline.

## 4. Pipeline Update Candidates

| Pipeline file | Proposed change | evidence_count | maturity | source_cases | should_update_after_more_cases |
|---|---|---|---|---|---|
| `bathymetry_swath_partition_line_design_pipeline.md` | create as candidate | 1 | candidate | CUMCM_2023_B | yes |

## 5. New Skill Candidates

No new Skill candidate now. The topic belongs under existing mechanism, optimization, validation, and pipeline skills.

## 6. Do-Not-Update List

- Do not add modified moth-flame algorithm as a default modeling method.
- Do not generalize B477's random-forest preprocessing as a standard route.
- Do not store B477's numerical route length as reusable truth.

## 7. Required Human Approval

If later approved after more cases, likely files:

- `.agents/skills/modeling-idea-analyzer/references/model_misuse_warnings.md`
- `.agents/skills/pipeline-pattern-matcher/references/modeling_pipeline_schema_library.md`
- `.agents/skills/model-validity-auditor/checklists/model_route_risk_checklist.md`

## 8. Update Log Entry Draft

`2026-05-18 | CUMCM_2023_B | recommendation only | route/path coverage problems need explicit overlap definitions, contour/local-plane partitioning, and actual-data overlap audits; no Skill files modified.`
