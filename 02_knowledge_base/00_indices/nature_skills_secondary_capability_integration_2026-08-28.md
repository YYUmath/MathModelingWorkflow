# Nature Skills Secondary Capability Integration (2026-08-28)

## Authorization and source

The user asked that the other verified Nature Skills also be considered for integration. Source remains the tracked latest snapshot at `99_external/skill_sources/nature-skills-upstream-2026-08-28/`, commit `bd4e415c1dcaf6df4ca701f8f8492a97e4b49921`.

## Decisions

| Upstream group | Primary decision | Workflow target | Concrete integration |
|---|---|---|---|
| Academic search, reader, paper card, citation, reference verification | Convert to project references/checklists | `problem-understanding-researcher`, `case-study-analyzer` | Source-role record, claim-to-source mapping, page/section locator, field-level citation check. |
| Data availability, statistics, experiment log | Convert to project references/checklists | `code-reproduction-orchestrator`, `model-feasibility-tester`, `model-validity-auditor` | Dataset/run provenance, analysis-unit declaration, uncertainty/comparison reporting, failed-run preservation. |
| Reviewer and response | Convert to project reference | `model-validity-auditor`, `chinese-paper-writer` | Evidence pointers, severity/action/acceptance test, issue tracker, package-consistency review. |
| Paper to PPT and image to PPT | Convert to optional presentation reference | `visualization-designer` | Evidence-led deck and rendered QA, without modifying canonical paper figures. |
| Downloader and literature pipeline | Keep external, eligible on demand | `problem-understanding-researcher` | No automatic download or scheduled monitor. Create an explicit automation only if the user asks. |
| Proposal writer and paper-to-patent | Keep external, non-default | None in competition workflow | Create a new task profile only for an explicitly requested proposal or patent deliverable. |
| Shared router assets | Keep as upstream support | Source snapshot | Do not duplicate or activate a generic `nature-shared` project trigger. |

## Exact project changes

- Added five localized support references and one pre-review issue/action template under the owning project Skills.
- Linked each reference from its owning `SKILL.md`.
- Extended the first-round routing record with this document and the associated audit/log entries.

## Unified call order

```text
official problem/source evidence
-> owning modeling Skill
-> applicable localized Nature support practice
-> reproducibility / validity / delivery check
-> human acceptance
```

The secondary skills are support capabilities, not a second modeling pipeline.
