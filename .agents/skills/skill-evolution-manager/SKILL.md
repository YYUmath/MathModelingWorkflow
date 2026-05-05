---
name: skill-evolution-manager
description: Evaluate whether newly extracted knowledge from excellent papers or modeling projects should update any Codex Skill, including modeling experts, visualization, writing, feasibility testing, auditing, templates, references, checklists, scripts, or new Skill creation.
---

# Skill Evolution Manager

Use this skill after an excellent paper has been analyzed, after knowledge cards have been created, or after a modeling project reveals reusable lessons.

## Goal

Decide whether newly extracted knowledge should update the Skill system.

Do not modify Skills automatically unless the user explicitly approves the update.

## Skill update targets

A reusable insight may update:

1. `SKILL.md`
2. `references/`
3. `templates/`
4. `checklists/`
5. `scripts/`
6. pipeline patterns
7. knowledge cards
8. a new Skill

## Decision levels

Classify each insight into one of the following levels:

1. Knowledge card only.
2. Pipeline pattern update.
3. Skill reference update.
4. Skill template update.
5. Skill checklist update.
6. Skill script update.
7. SKILL.md main instruction update.
8. New Skill candidate.

## Keep as knowledge card only when

- The insight is highly domain-specific.
- It depends heavily on one paper's data or assumptions.
- It is not generally useful across future problems.
- It is not yet supported by enough evidence.
- It is mostly a one-time example.

## Update references when

- A model, method, validation approach, figure type, writing pattern, or warning should be remembered for future use.
- The knowledge is reusable but too detailed for `SKILL.md`.
- The knowledge improves selection rules, misuse warnings, or implementation guidance.

## Update templates when

- The output format should change.
- A repeated report, card, figure plan, audit report, or paper section structure becomes useful.

## Update checklists when

- A new recurring failure mode is discovered.
- A new review criterion should be checked every time.
- A competition requirement introduces a new compliance check.

## Update scripts when

- A repeated operation can be automated reliably.
- A validation, plotting, formatting, or checking task is better handled by code.
- The script improves reproducibility.

## Update SKILL.md only when

- The required reasoning order should change.
- The required output should change.
- A new core rule is broadly useful.
- The current Skill would make poor choices without this rule.
- The trigger condition or scope of the Skill changes.

## Create a new Skill candidate when

- The insight belongs to a major workflow not covered by current Skills.
- It requires a distinct reasoning process.
- Adding it to an existing Skill would make that Skill too broad or unfocused.

## Required output

### 1. New knowledge summary

| Source | New insight | Current storage | Suggested action |
|---|---|---|---|

### 2. Skill update plan

| Target Skill | Target file type | Proposed change | Reason | Priority |
|---|---|---|---|---|

### 3. Do-not-update list

List insights that should remain only as knowledge cards and explain why.

### 4. New Skill candidates

| Proposed Skill | Scope | Reason | Priority |
|---|---|---|---|

### 5. Required human approval

List the exact files that would be modified if the user approves.

### 6. Update log entry draft

Draft an entry for:

`02_knowledge_base/00_indices/skill_update_log.md`

## Rules

- Do not blindly add every new method from a paper to a Skill.
- Do not make `SKILL.md` too long.
- Prefer `references/` for detailed knowledge.
- Prefer `templates/` for repeated output structures.
- Prefer `checklists/` for repeated review criteria.
- Prefer `scripts/` for repeatable mechanical operations.
- Always ask for explicit user approval before modifying Skills.
- Every Skill update must be traceable to a source paper, case study, knowledge card, or project.
