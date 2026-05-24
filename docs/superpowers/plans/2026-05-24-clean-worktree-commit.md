# Clean Worktree Commit Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Clean generated intermediate artifacts, restore a deliberate Git staging boundary, and create a clean local commit for the current MathModelingWorkflow repository state.

**Architecture:** Use an isolated cleanup branch, clear the inherited Git index, add focused ignore rules, remove only confirmed untracked fallback/test outputs, then stage explicit repository paths. The final commit preserves reusable skills, knowledge-base outputs, official guidance packets, external skill snapshots, final WZU distillation artifacts, and tracked deletions already recorded by the WZU cleanup manifest.

**Tech Stack:** Git, PowerShell, ripgrep, Markdown, repository-local `.gitignore`.

---

### Task 1: Branch and Index Boundary

**Files:**
- Modify: Git branch pointer and Git index only

- [ ] Confirm the current branch with `git branch --show-current`.
- [ ] Create and switch to `codex/clean-worktree-commit` with `git switch -c codex/clean-worktree-commit`.
- [ ] Clear inherited staging with `git restore --staged .`.
- [ ] Verify the index is clean with `git diff --cached --quiet`.

### Task 2: Ignore Repeatable Generated Artifacts

**Files:**
- Modify: `.gitignore`

- [ ] Add ignore rules for project preview folders, OCR page dumps, page text caches, Word fallback files, and abstract test files.
- [ ] Keep final paper examples, audit markdown, scripts, and source notes trackable.

### Task 3: Remove Confirmed Untracked Garbage

**Files:**
- Delete: `04_projects/WZU2026_A_EV_Battery/08_paper/*_word_fallback.doc`
- Delete: `04_projects/WZU2026_A_EV_Battery/08_paper/research_paper_writing_abstract_*_test.*`

- [ ] Resolve each target path and confirm it starts with `D:\MathModelingWorkflow`.
- [ ] Delete only the listed fallback/test files.
- [ ] Do not delete raw data, problem statements, final paper files, final code, final figures, or final audit notes.

### Task 4: Verify WZU Cleanup Scope

**Files:**
- Read: `04_projects/WZU2026_A_EV_Battery/09_audit/project_cleanup_manifest_2026-05-13.md`
- Read: `04_projects/WZU2026_A_EV_Battery/09_audit/final_submission_experience_distillation_2026-05-16.md`

- [ ] Confirm the cleanup manifest records deleted tracked files as temporary, duplicated, obsolete, or oversized intermediate artifacts.
- [ ] Confirm retained final code exists in `04_projects/WZU2026_A_EV_Battery/05_code`.
- [ ] Confirm retained final paper files exist in `04_projects/WZU2026_A_EV_Battery/08_paper`.
- [ ] Confirm retained final figures exist in `04_projects/WZU2026_A_EV_Battery/06_figures`.

### Task 5: Stage Explicit Paths

**Files:**
- Stage: `.gitignore`
- Stage: `AGENTS.md`
- Stage: `.agents/skills`
- Stage: `02_knowledge_base`
- Stage: `03_templates/official_source_training_packet_template.md`
- Stage: `04_projects/WZU2026_A_EV_Battery`
- Stage: `05_scripts`
- Stage: `99_external/skill_sources`
- Stage: `docs/superpowers/plans/2026-05-24-clean-worktree-commit.md`

- [ ] Run `git add --` with the explicit paths listed above.
- [ ] Do not run `git add .`.
- [ ] Verify no raw data, processed data, secrets, or environment files are staged.

### Task 6: Verify and Commit

**Files:**
- Commit: all explicitly staged files from Task 5

- [ ] Run `rg "ocr_candidate_cards_20260507|ocr_candidates_20260507|CUMCM_2025_A_paper_A_case_study|mechanism_event_window_resource_expansion_pipeline|event_window_resource_expansion" .agents 02_knowledge_base AGENTS.md`.
- [ ] Confirm active indexes no longer reference deleted CUMCM_2025_A or OCR candidate files.
- [ ] Run `git diff --cached --check`.
- [ ] Commit with `git commit -m "chore: clean workflow artifacts and update knowledge base"`.
- [ ] Verify with `git status --short` and `git log -1 --oneline`.
