# CUMCM 2022 B Skill Evolution Recommendation

## 1. New Knowledge Summary

| Source | New insight | Current storage | Suggested action |
|---|---|---|---|
| Official guidance | Bearing-only problems require strict information-use checks: no distance/coordinate input, no receiver information sharing, no simultaneous transmit/receive. | guidance note; pitfall card | keep as card/reference evidence |
| Official guidance and B030 | Unknown transmitter identity must be resolved before localization. | model-interface card; pitfall card | keep as card/reference evidence |
| B030 case study | Localization primitive can feed transmitter sufficiency, circular adjustment, and formation extension. | task-chain card; candidate pipeline | keep as candidate pipeline evidence |
| Official guidance | General formations should be handled through structural invariants such as six-sector circles or equilateral triangles. | modeling idea report; candidate pipeline | keep as reference/candidate evidence |
| B030 and guidance | Adjustment schemes need convergence, residual, and information-constraint validation. | validation card | consider future checklist after repeated cases |

## 2. Skill Reference Update Candidates

| Target Skill | Reference file | Proposed addition | Reason | Evidence count | Priority |
|---|---|---|---|---|---|
| `model-interface-auditor` | future reference candidate | information-availability audit for bearing-only/distributed sensing models | Official guidance explicitly flags invalid information use. | 1 | medium |
| `task-graph-classifier` | future reference candidate | primitive -> ambiguity -> scheme -> extension task chain | B030 and official guidance show a reusable decomposition. | 1 | medium |
| `model-feasibility-tester` | future checklist candidate | residual and convergence tests for formation adjustment | Needed before accepting adjustment schemes. | 1 | medium |
| `visualization-designer` | future reference candidate | initial/adjusted/ideal overlay plus signal-role table | Useful for bearing-only geometry papers. | 1 | low-medium |

## 3. SKILL.md Update Candidates

| Target Skill | Proposed change | Reason | Evidence count | Risk | Priority |
|---|---|---|---|---|---|
| none | none | One source case is not enough for SKILL.md changes. | 1 | overgeneralization | none |

## 4. Pipeline Update Candidates

| Pipeline file | Proposed change | evidence_count | maturity | source_cases | should_update_after_more_cases |
|---|---|---:|---|---|---|
| `bearing_only_formation_localization_adjustment_pipeline.md` | create as candidate | 1 | candidate | `CUMCM_2022_B_case_study` | yes |

## 5. New Skill Candidates

| Proposed Skill | Scope | Reason | Evidence count | Priority |
|---|---|---|---|---|
| none | none | Existing geometry/model-interface/feasibility Skills can cover this case. | 1 | none |

## 6. Do-not-update List

Do not update Skills based on:

1. B030's exact six localization formula cases;
2. B030's FY02/FY05/FY08 reference choice;
3. B030's radius-98 final circle choice;
4. B030's simulation sample count or reported accuracy;
5. OCR appendix code;
6. the FY05-centered cone grouping as a universal Q2 strategy.

## 7. Required Human Approval

No Skill files should be modified from this case alone.

If the user later approves reference/checklist updates, likely candidates would be:

- `.agents/skills/model-interface-auditor/references/`
- `.agents/skills/model-feasibility-tester/checklists/`
- `.agents/skills/visualization-designer/references/`
- `.agents/skills/task-graph-classifier/references/`

## 8. Update Log Entry Draft

```text
### Update ID: 2026-05-25-cumcm-2022-b-training

- Date: 2026-05-25
- Source case: CUMCM_2022_B_case_study
- Action: Added case study, official guidance note, 5 knowledge cards, 1 candidate pipeline, modeling idea report, reproduction note, and presentation note.
- Skill impact: No SKILL.md changes. Keep all new insights at card/reference/candidate-pipeline level until repeated evidence exists and the user approves Skill updates.
```
