---
name: skill-evolution-manager
description: Evaluate whether newly extracted knowledge from official-source training samples, official guidance, excellent papers, or modeling projects should update Knowledge Cards, Pipeline Patterns, Skill references, templates, checklists, scripts, SKILL.md, or create new Skills, using conservative evidence-based evolution.
---

# Skill Evolution Manager

Use this skill after an official-source training sample, official post-contest guidance note, excellent paper, Knowledge Card set, or modeling project reveals reusable lessons.

## Goal

Decide whether newly extracted knowledge should update the Skill system.

Do not modify Skills automatically unless the user explicitly approves the update.

## Conservative evidence rule

New experience from the first source case should usually enter:

1. Knowledge Cards.
2. Skill references.
3. Pipeline Patterns with maturity = candidate.

Do not update SKILL.md or create a new Skill only because one paper or one official guidance note used a method.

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

## Default policy by evidence count

### One source case

Prefer:

- Knowledge Cards.
- references update.
- candidate Pipeline Pattern.

Avoid:

- SKILL.md update.
- new Skill creation.

### Multiple consistent source cases

Consider:

- model_selection_rules update.
- misuse_warnings update.
- validation_and_metrics update.
- template or checklist update.

### Stable repeated pattern

Consider:

- SKILL.md update.
- new Skill candidate.
- stable Pipeline Pattern.

## Required output

### 1. New knowledge summary

| Source | New insight | Current storage | Suggested action |
|---|---|---|---|

### 2. Skill reference update candidates

| Target Skill | Reference file | Proposed addition | Reason | Evidence count | Priority |
|---|---|---|---|---|---|

### 3. SKILL.md update candidates

| Target Skill | Proposed change | Reason | Evidence count | Risk | Priority |
|---|---|---|---|---|---|

### 4. Pipeline update candidates

| Pipeline file | Proposed change | evidence_count | maturity | source_cases | should_update_after_more_cases |
|---|---|---|---|---|---|

### 5. New Skill candidates

| Proposed Skill | Scope | Reason | Evidence count | Priority |
|---|---|---|---|---|

### 6. Do-not-update list

List insights that should remain only as Knowledge Cards and explain why.

### 7. Required human approval

List exact files that would be modified if the user approves.

### 8. Update log entry draft

Draft an entry for:

02_knowledge_base/00_indices/skill_update_log.md

## Rules

- Do not blindly add every new method from a paper to a Skill.
- Do not make SKILL.md too long.
- Prefer references for detailed knowledge.
- Prefer templates for repeated output structures.
- Prefer checklists for repeated review criteria.
- Prefer scripts for repeatable mechanical operations.
- Always ask for explicit user approval before modifying Skills.
- Every Skill update must be traceable to source cases, knowledge cards, and human approval.
