# CUMCM 2023 C Skill Evolution Recommendation

## 1. New Knowledge Summary

| Source | New insight | Current storage | Suggested action |
|---|---|---|---|
| official guidance | Replenishment and pricing should be solved as coupled decisions | case study; cards; candidate pipeline | keep as knowledge cards and pipeline evidence |
| official guidance | Q3 must distinguish category decisions from item selection under diversity/service constraints | case study; cards | add to future optimization/model-interface references after more retail cases |
| official guidance | Q4 data suggestions must state how new data improves models and consider feasibility/economy | writing card | consider checklist update after repeated evidence |
| C228 | LSTM/PSO/NSGA-II can be author choices, but need baselines and interface audit | pitfall card | keep as misuse warning, not SKILL.md update yet |

## 2. Skill Reference Update Candidates

| Target Skill | Reference file | Proposed addition | Reason | Evidence count | Priority |
|---|---|---|---|---|---|
| `modeling-idea-analyzer` | `references/model_selection_rules.md` | For decision problems, define demand-decision interfaces before choosing forecast/optimizer models | Prevent algorithm-first route selection | 1 | medium |
| `model-interface-auditor` | `references/interface_failure_patterns.md` | Add price-demand-replenishment-loss interface as an audit pattern | Useful beyond 2023C retail cases | 1 | medium |
| `optimization-modeling-expert` | `references/optimization_route_patterns.md` | Add item-selection plus continuous replenishment/pricing as mixed decision pattern | Q3 has binary and continuous variables | 1 | medium |
| `chinese-paper-writer` | `checklists/abstract_logic_checklist.md` | Abstract should distill data-panel to decision-chain logic, not list four subproblems mechanically | Supports user's abstract-skill goals | 1 | medium |

## 3. SKILL.md Update Candidates

| Target Skill | Proposed change | Reason | Evidence count | Risk | Priority |
|---|---|---|---|---|---|
| none | none | One official retail case is not enough to change core skill instructions | 1 | overfitting | low |

## 4. Pipeline Update Candidates

| Pipeline file | Proposed change | evidence_count | maturity | source_cases | should_update_after_more_cases |
|---|---|---:|---|---|---|
| `perishable_retail_demand_pricing_replenishment_pipeline.md` | create candidate pipeline | 1 | candidate | `CUMCM_2023_C_case_study.md` | yes |

## 5. New Skill Candidates

| Proposed Skill | Scope | Reason | Evidence count | Priority |
|---|---|---|---:|---|
| none | none | Existing prediction, optimization, interface, validity, and writing skills cover the workflow | 1 | low |

## 6. Do-Not-Update List

- Do not add LSTM as a preferred forecast model.
- Do not add PSO/NSGA-II as default optimization methods.
- Do not add C228's exact data-cleaning thresholds.
- Do not add specific Q2/Q3 numerical decisions.

## 7. Required Human Approval

No Skill file should be modified now. If the user later approves after more cases, likely files would be:

- `.agents/skills/modeling-idea-analyzer/references/model_selection_rules.md`
- `.agents/skills/model-interface-auditor/references/interface_failure_patterns.md`
- `.agents/skills/optimization-modeling-expert/references/optimization_route_patterns.md`
- `.agents/skills/chinese-paper-writer/checklists/abstract_logic_checklist.md`

## 8. Update Log Entry Draft

No `skill_update_log.md` entry is required because no Skill file is changed. A future approved entry could state:

```text
2026-05-18: Proposed retail decision-chain reference updates from CUMCM_2023_C official-source training; no Skill files modified.
```
