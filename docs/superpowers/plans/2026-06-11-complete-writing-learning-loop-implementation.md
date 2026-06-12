# Complete Writing Learning Loop Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build an evidence-based loop that learns reusable structure and language strategies from official excellent papers and applies them during Chinese mathematical-modeling paper drafting.

**Architecture:** Extend existing Skills rather than create a duplicate writing Skill. `case-study-analyzer` extracts writing anatomy, `knowledge-card-builder` deposits mature reusable strategies, and `chinese-paper-writer` retrieves strategies and controls section-level drafting and review. A small mechanical audit checks artifact completeness and maturity claims while leaving prose quality to evidence and human judgment.

**Tech Stack:** Markdown Skill files, Markdown knowledge-base records, Python standard library, PowerShell verification commands.

---

### Task 1: Add The Mechanical Completeness Gate

**Files:**
- Create: `.agents/skills/chinese-paper-writer/scripts/audit_writing_learning_artifact.py`
- Create: `.agents/skills/chinese-paper-writer/scripts/tests/incomplete_section_blueprint.md`
- Create: `.agents/skills/chinese-paper-writer/scripts/tests/complete_section_blueprint.md`
- Modify: `.agents/skills/chinese-paper-writer/scripts/README.md`

- [ ] Create an intentionally incomplete section blueprint fixture.
- [ ] Run the not-yet-created audit command and confirm failure.
- [ ] Implement an audit that checks required headings, required table fields, forbidden copy-oriented instructions, and stable-strategy evidence declarations.
- [ ] Create a complete fixture and confirm it passes.
- [ ] Confirm the incomplete fixture still fails.

### Task 2: Extend Excellent-Paper Case Study Analysis

**Files:**
- Modify: `.agents/skills/case-study-analyzer/SKILL.md`
- Modify: `.agents/skills/case-study-analyzer/templates/case_study_output_template.md`
- Modify: `.agents/skills/case-study-analyzer/checklists/case_study_review_checklist.md`
- Create: `.agents/skills/case-study-analyzer/references/excellent_paper_writing_anatomy.md`
- Create: `.agents/skills/case-study-analyzer/templates/writing_anatomy_section_template.md`

- [ ] Add writing-anatomy analysis to the required case-study output.
- [ ] Define paper, section, paragraph, sentence-group, and evidence-placement analysis levels.
- [ ] Add transferability, OCR confidence, and anti-copy boundaries.
- [ ] Add review checks for candidate writing strategies and failure expressions.

### Task 3: Add Writing Strategy Card Deposition

**Files:**
- Modify: `.agents/skills/knowledge-card-builder/SKILL.md`
- Create: `.agents/skills/knowledge-card-builder/references/writing_strategy_card_maturity.md`
- Create: `.agents/skills/knowledge-card-builder/templates/writing_strategy_card_template.md`
- Create: `.agents/skills/knowledge-card-builder/checklists/writing_strategy_card_checklist.md`

- [ ] Define the writing-strategy card schema.
- [ ] Define candidate, cross-case-supported, pressure-tested, and stable-reference maturity.
- [ ] Require source cases, evidence count, unsuitable conditions, and blind-imitation risks.
- [ ] Prevent copied wording and one-case stable promotion.

### Task 4: Add Writing-Time Retrieval And Drafting Controls

**Files:**
- Modify: `.agents/skills/chinese-paper-writer/SKILL.md`
- Create: `.agents/skills/chinese-paper-writer/references/competition_paper_structure_and_paragraph_moves.md`
- Create: `.agents/skills/chinese-paper-writer/references/competition_chinese_rhetorical_moves.md`
- Create: `.agents/skills/chinese-paper-writer/references/excellent_paper_strategy_retrieval_and_localization.md`
- Create: `.agents/skills/chinese-paper-writer/templates/section_writing_blueprint.md`
- Create: `.agents/skills/chinese-paper-writer/templates/paragraph_revision_packet.md`
- Create: `.agents/skills/chinese-paper-writer/templates/excellent_paper_comparative_review.md`
- Create: `.agents/skills/chinese-paper-writer/checklists/section_structure_language_review_checklist.md`

- [ ] Require a section blueprint before drafting major sections.
- [ ] Require paragraph-role drafting and reverse outlining.
- [ ] Add rhetorical moves for common competition-paper jobs.
- [ ] Add excellent-paper strategy retrieval and localization rules.
- [ ] Add comparative review without exact-wording imitation.

### Task 5: Seed The Cross-Type Strategy Registry And Pressure Test

**Files:**
- Create: `02_knowledge_base/06_general_presentation/excellent_paper_writing_strategy_registry.md`
- Create: `02_knowledge_base/06_general_presentation/complete_writing_learning_loop_pressure_test_2026-06-11.md`

- [ ] Register source-backed strategy candidates from the existing nine-paper corpus.
- [ ] Separate cross-case-supported patterns from task-type-specific candidates.
- [ ] Test the loop against mechanism, geometry, classification, optimization, route, decision, and uncertainty-heavy papers.
- [ ] Record patterns that must not be generalized.

### Task 6: Update Routing And Evolution Records

**Files:**
- Modify: `02_knowledge_base/04_views_by_task_type/writing_view.md`
- Modify: `02_knowledge_base/00_indices/skill_update_log.md`

- [ ] Add the full writing-learning loop to the writing view.
- [ ] Record exact Skill and support-file changes.
- [ ] Record evidence boundaries and human approval.

### Task 7: Verify The Loop

**Files:**
- Verify all files changed by Tasks 1-6.

- [ ] Run the complete fixture through the mechanical audit and expect pass.
- [ ] Run the incomplete fixture through the mechanical audit and expect fail.
- [ ] Audit the new section blueprint template and expect pass.
- [ ] Search for forbidden copy-oriented instructions and placeholders.
- [ ] Verify every new support file is referenced by its owning Skill.
- [ ] Run `git diff --check` on the changed paths.
