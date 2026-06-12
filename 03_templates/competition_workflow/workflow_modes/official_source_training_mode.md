# Official Source Training Mode

## 1. Purpose

Use this mode to convert official mathematical modeling materials into reusable knowledge without copying papers or fabricating results.

## 2. Entry Conditions

| Required item | Status |
|---|---|
| Official problem statement located |  |
| Official excellent paper located |  |
| Attachments or result templates checked |  |
| Official guidance checked |  |
| Source URLs and access dates recorded |  |

If the official problem statement is unavailable, mark the unit as source-incomplete and reduce confidence.

## 3. Skill Route

```text
source inventory
-> case-study-analyzer
-> knowledge-card-builder
-> modeling-idea-analyzer when route extraction is useful
-> pipeline-pattern-matcher when a full-problem chain is reusable
-> code-reproduction-orchestrator when code/result artifacts exist
-> visualization/writing pattern extraction when genuinely reusable
-> skill-evolution-manager
```

## 4. Required Outputs

| Output | Path | Required? |
|---|---|---|
| Case study | `02_knowledge_base/01_case_studies/` | yes |
| Knowledge cards | `02_knowledge_base/02_knowledge_cards/` | yes |
| Candidate pipeline | `02_knowledge_base/03_pipeline_patterns/` | when reusable |
| Official guidance note | `02_knowledge_base/07_official_guidance/` | when available |
| Reproduction note | project or knowledge-base support path | when code/results exist or are claimed |
| Skill evolution recommendation | source packet or index note | yes |

## 5. Prior Training Reuse

Before using a previous training result, apply:

```text
03_templates/competition_workflow/routing/prior_training_usability_gate.md
```

Old results with OCR-only formulas, missing result files, or non-runnable appendix code may still support route understanding, but must not become stable Skill rules or numerical benchmarks.

## 6. Completion Gate

The unit is complete only when it clearly separates:

1. official problem requirements;
2. excellent paper author choices;
3. official guidance;
4. repository-extracted reusable knowledge;
5. unverifiable or case-specific parts.
