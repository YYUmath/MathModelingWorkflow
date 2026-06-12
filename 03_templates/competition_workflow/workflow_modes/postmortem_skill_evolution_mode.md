# Postmortem Skill Evolution Mode

## 1. Purpose

Use this mode after an official-source training unit, mock judging run, or completed competition project to decide what should become reusable knowledge.

## 2. Entry Conditions

| Required item | Status |
|---|---|
| Completed project or training unit |  |
| Artifact manifest |  |
| Audit or judging report |  |
| Known failures and fixes |  |
| Human approval for any Skill update |  |

## 3. Skill Route

```text
artifact inventory
-> model-validity-auditor when conclusions or model fit need review
-> code-reproduction-orchestrator when reproducibility lessons exist
-> skill-evolution-manager
```

## 4. Decision Levels

| Level | Meaning |
|---|---|
| Knowledge card only | One reusable unit with limited generality. |
| Pipeline pattern candidate | Full-problem chain appears reusable but needs more evidence. |
| Skill reference update | Detailed guidance should support an existing Skill. |
| Skill template update | Repeated output structure should be standardized. |
| Skill checklist update | Repeated review criterion should be standardized. |
| Skill script update | Repeatable mechanical operation should be automated. |
| SKILL.md update | Core reasoning order or major rule changes. Requires strong repeated evidence. |
| New Skill candidate | Major distinct workflow with repeated evidence. |

## 5. Conflict Avoidance

Do not modify Skills automatically. Record proposed changes and exact target files, then request explicit human approval.
