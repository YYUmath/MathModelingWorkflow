# Skill Routing Matrix Template

Use this matrix to translate `contest_profile + workflow_mode` into a Skill route.

## 1. Routing Matrix

| Contest profile | Workflow mode | Primary route | Required outputs | Notes |
|---|---|---|---|---|
| CUMCM | official_source_training | `case-study-analyzer -> knowledge-card-builder -> pipeline-pattern-matcher -> skill-evolution-manager` | case study, cards, candidate pipeline, evolution recommendation | Add `code-reproduction-orchestrator` only when code/result artifacts exist or are claimed. |
| CUMCM | mock_judging | `code-reproduction-orchestrator -> model-interface-auditor -> model-validity-auditor -> visualization-designer -> chinese-paper-writer -> paper-flowchart` | judging report, evidence table, revision priorities, flowchart-paper synchronization audit when a final flowchart exists | Use CUMCM paper style. Audit the flowchart only after the paper route is stable enough to compare. |
| CUMCM | live_competition | `problem-understanding-researcher -> task-graph-classifier -> domain-knowledge-analyst -> professional-domain-modeling-expert when needed -> modeling-idea-analyzer -> pipeline-pattern-matcher -> modeling experts -> model-interface-auditor -> model-feasibility-tester -> code-reproduction-orchestrator -> visualization-designer -> chinese-paper-writer -> paper-flowchart -> official format compliance -> model-validity-auditor` | stage checkpoints, reproducible project artifacts, final paper, editable final flowchart, flowchart audit, format audit | Follow live competition compliance and stage gates. Create the final flowchart only after the main paper is mostly complete. |
| CUMCM | postmortem_skill_evolution | `model-validity-auditor -> skill-evolution-manager` | update candidates and log draft | Do not modify Skills without approval. |
| MCM_ICM | official_source_training | `case-study-analyzer -> knowledge-card-builder -> skill-evolution-manager` | case study, cards, writing/presentation lessons | Keep contest differences explicit. |
| MCM_ICM | mock_judging | `code-reproduction-orchestrator -> model-validity-auditor -> research-paper-writing` | judging report, English paper issues | Add citation and executive-summary checks. |
| MCM_ICM | live_competition | `task-graph-classifier -> domain-knowledge-analyst -> modeling-idea-analyzer -> pipeline-pattern-matcher -> modeling experts -> research-paper-writing` | report, code, evidence, references | Use English report structure. |

## 2. Selection Rules

1. Do not call every Skill by default.
2. Use the contest profile to decide writing, figure, source, and compliance rules.
3. Use the workflow mode to decide whether the task is training, judging, live competition, or evolution.
4. Use `modeling-idea-analyzer` before `pipeline-pattern-matcher` for actual new problem solving.
5. Use `skill-evolution-manager` only after there is reusable evidence to evaluate.
6. For CUMCM live competition, use `paper-flowchart` after the main paper is mostly complete and before the final audit; do not substitute the Stage 5 route diagram for the final paper flowchart.
7. Use `problem-understanding-researcher` before the task graph, and insert `professional-domain-modeling-expert` before modeling ideas when professional mechanisms materially affect route choice.
8. Complete the active-contest official format audit after the final flowchart and before the final validity audit.

## 3. Required Routing Output

Before work begins, record:

```text
contest_profile:
workflow_mode:
selected_skills:
skipped_skills:
reason_for_skips:
required_outputs:
prior_training_reuse_decision:
```
