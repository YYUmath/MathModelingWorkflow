# Skill Update Log

This file records all updates to Codex Skills in this repository.

Each update should be traceable to:

1. Source paper or competition project.
2. Case study.
3. Knowledge cards.
4. Reason for updating.
5. Files changed.
6. Human approval.

## Record format

### Update ID:

- Date:
- Source paper or project:
- Related case study:
- Related knowledge cards:
- Target Skill:
- Changed files:
- Update type:
  - SKILL.md main instruction update
  - references update
  - templates update
  - checklists update
  - scripts update
  - new Skill creation
- Reason:
- Risk:
- Human approval:
- Git commit:

### Update ID: 2026-05-13-official-source-training-and-abstract-style

- Date: 2026-05-13
- Source paper or project: repository workflow redesign requested by user after moving training to online official sources
- Related case study: none
- Related knowledge cards: none
- Target Skill: `chinese-paper-writer`; `research-paper-writing`; repository-level `AGENTS.md`
- Changed files:
  - `AGENTS.md`
  - `.agents/skills/chinese-paper-writer/SKILL.md`
  - `.agents/skills/chinese-paper-writer/references/competition_abstract_writing.md`
  - `.agents/skills/chinese-paper-writer/templates/abstract_after_fullpaper.md`
  - `.agents/skills/chinese-paper-writer/checklists/abstract_competition_style_checklist.md`
  - `.agents/skills/research-paper-writing/SKILL.md`
  - `02_knowledge_base/07_official_guidance/README.md`
  - `02_knowledge_base/00_indices/skill_update_log.md`
- Update type:
  - SKILL.md main instruction update
  - references update
  - templates update
  - checklists update
- Reason: training inputs now include online official sources and official post-contest guidance, while abstract and presentation training must adapt `research-paper-writing`, `nature-polishing`, and `nature-figure` ideas to Chinese mathematical modeling competition style.
- Risk: official guidance must be verified as official; unofficial reposts or discussion posts must not be treated as training evidence.
- Human approval: user requested update in this thread.
- Git commit: pending

### Update ID: 2026-05-16-modeling-idea-analyzer-route-integration

- Date: 2026-05-16
- Source paper or project: user-provided external-project synthesis plan based on public mathematical-modeling and research-agent repositories
- Related case study: none
- Related knowledge cards: none
- Target Skill: `modeling-idea-analyzer`; `task-graph-classifier`; `pipeline-pattern-matcher`; repository-level `AGENTS.md`
- Changed files:
  - `AGENTS.md`
  - `.agents/skills/modeling-idea-analyzer/SKILL.md`
  - `.agents/skills/modeling-idea-analyzer/references/modeling_problem_taxonomy.md`
  - `.agents/skills/modeling-idea-analyzer/references/modeling_schema_library.md`
  - `.agents/skills/modeling-idea-analyzer/references/model_selection_rules.md`
  - `.agents/skills/modeling-idea-analyzer/references/model_misuse_warnings.md`
  - `.agents/skills/modeling-idea-analyzer/references/route_comparison_rules.md`
  - `.agents/skills/modeling-idea-analyzer/templates/modeling_idea_report_template.md`
  - `.agents/skills/modeling-idea-analyzer/templates/route_comparison_table.md`
  - `.agents/skills/modeling-idea-analyzer/checklists/modeling_idea_checklist.md`
  - `.agents/skills/modeling-idea-analyzer/checklists/model_route_risk_checklist.md`
  - `.agents/skills/task-graph-classifier/SKILL.md`
  - `.agents/skills/pipeline-pattern-matcher/SKILL.md`
  - `02_knowledge_base/00_indices/skill_update_log.md`
- Update type:
  - new Skill creation
  - SKILL.md main instruction update
  - references update
  - templates update
  - checklists update
- Reason: add a dedicated modeling-idea analysis layer between task decomposition/domain analysis and full pipeline matching, using external agent projects only as design references for schema retrieval, route comparison, verification gates, and risk filtering.
- Risk: public GitHub agent projects are not official competition evidence; their ideas must not override official source training, problem-specific reasoning, or feasibility testing.
- Human approval: user approved continuing route integration in this thread.
- Git commit: pending

### Update ID: 2026-05-16-workflow-logic-polish

- Date: 2026-05-16
- Source paper or project: repository workflow consistency review requested by user
- Related case study: none
- Related knowledge cards: none
- Target Skill: `case-study-analyzer`; `knowledge-card-builder`; `code-reproduction-orchestrator`; `skill-evolution-manager`; `task-graph-classifier`; `nature-figure`; repository-level `AGENTS.md`
- Changed files:
  - `AGENTS.md`
  - `.agents/skills/case-study-analyzer/SKILL.md`
  - `.agents/skills/knowledge-card-builder/SKILL.md`
  - `.agents/skills/code-reproduction-orchestrator/SKILL.md`
  - `.agents/skills/skill-evolution-manager/SKILL.md`
  - `.agents/skills/task-graph-classifier/SKILL.md`
  - `.agents/skills/nature-figure/SKILL.md`
  - `02_knowledge_base/00_indices/skill_update_log.md`
- Update type:
  - SKILL.md main instruction update
  - checklists update
- Reason: align legacy "excellent paper" wording with the official-source training system, make modeling-idea analysis a required competition completion artifact, clarify where presentation and writing patterns should be stored, and normalize `nature-figure` metadata parsing.
- Risk: wording changes should not weaken the requirement to analyze official excellent papers with original problem statements whenever available.
- Human approval: user approved small corrections in this thread.
- Git commit: pending

### Update ID: 2026-05-17-cumcm-2024-a-lightweight-skill-support-update

- Date: 2026-05-17
- Source paper or project: CUMCM 2024 A official problem statement, A163 official excellent paper display, and official post-contest guidance
- Related case study: `02_knowledge_base/01_case_studies/CUMCM_2024_A_case_study.md`
- Related knowledge cards:
  - `CUMCM_2024_A_sequential_path_constraint_chain`
  - `CUMCM_2024_A_spiral_position_velocity_iteration`
  - `CUMCM_2024_A_collision_detection_as_feasibility_gate`
  - `CUMCM_2024_A_path_segment_handoff_interface`
  - `CUMCM_2024_A_after_body_abstract_model_chain`
- Target Skill: `modeling-idea-analyzer`; `model-interface-auditor`; `model-validity-auditor`; `chinese-paper-writer`
- Changed files:
  - `.agents/skills/modeling-idea-analyzer/references/modeling_schema_library.md`
  - `.agents/skills/model-interface-auditor/references/state_generator_to_feasibility_gate_interface.md`
  - `.agents/skills/model-validity-auditor/checklists/required_result_artifact_consistency_checklist.md`
  - `.agents/skills/chinese-paper-writer/references/competition_abstract_writing.md`
  - `02_knowledge_base/07_official_guidance/source_packets/CUMCM_2024_A_skill_evolution.md`
  - `02_knowledge_base/00_indices/skill_update_log.md`
- Update type:
  - references update
  - checklists update
- Reason: store the reusable lessons from the first completed official-source training sample in support-layer files without changing any `SKILL.md` core behavior.
- Risk: evidence count is still one; do not promote the linked rigid-body path pattern, selected collision simplification, or two-arc turning path into stable skill rules until repeated official cases support them.
- Human approval: user approved this lightweight update in the thread.
- Git commit: pending

### Update ID: 2026-05-23-external-skill-integrator

- Date: 2026-05-23
- Source paper or project: user-approved repository skill architecture discussion about absorbing external skills
- Related case study: none
- Related knowledge cards: none
- Target Skill: `external-skill-integrator`
- Changed files:
  - `.agents/skills/external-skill-integrator/SKILL.md`
  - `.agents/skills/external-skill-integrator/references/integration_decision_rules.md`
  - `.agents/skills/external-skill-integrator/templates/external_skill_integration_matrix.md`
  - `.agents/skills/external-skill-integrator/checklists/external_skill_compatibility_checklist.md`
  - `02_knowledge_base/00_indices/skill_update_log.md`
- Update type:
  - new Skill creation
  - references update
  - templates update
  - checklists update
- Reason: create a reusable decision workflow for integrating external, plugin, GitHub, public-repo, and third-party skills into the mathematical modeling repository without default demotion. The new skill evaluates whether an external skill should become a project skill, be adopted with guardrails, merge into an existing skill, move to support layers, remain external, or be rejected.
- Risk: future users may over-adopt attractive external workflows. The compatibility checklist and decision rules require checking mathematical modeling order, evidence traceability, reproducibility, Git boundaries, and live competition compliance before integration.
- Human approval: user explicitly approved turning this principle into a reusable skill in this thread.
- Git commit: pending

### Update ID: 2026-05-23-github-collaboration-layer

- Date: 2026-05-23
- Source paper or project: integrated GitHub plugin skills from `C:\Users\ycy78\.codex\plugins\cache\openai-curated\github\6188456f\skills`
- Related case study: none
- Related knowledge cards: none
- Target Skill: `github-collaboration-orchestrator`; `github-pr-review-handler`; `github-ci-debugger`; `git-publish-orchestrator`
- Changed files:
  - `.agents/skills/github-collaboration-orchestrator/SKILL.md`
  - `.agents/skills/github-collaboration-orchestrator/references/project_github_routing_rules.md`
  - `.agents/skills/github-collaboration-orchestrator/checklists/github_context_resolution_checklist.md`
  - `.agents/skills/github-pr-review-handler/SKILL.md`
  - `.agents/skills/github-pr-review-handler/checklists/pr_review_comment_triage_checklist.md`
  - `.agents/skills/github-pr-review-handler/templates/pr_review_resolution_summary.md`
  - `.agents/skills/github-ci-debugger/SKILL.md`
  - `.agents/skills/github-ci-debugger/references/ci_failure_modeling_boundary.md`
  - `.agents/skills/github-ci-debugger/templates/ci_failure_report_template.md`
  - `.agents/skills/git-publish-orchestrator/SKILL.md`
  - `.agents/skills/git-publish-orchestrator/checklists/git_submission_boundary_checklist.md`
  - `.agents/skills/git-publish-orchestrator/templates/pr_publish_scope_template.md`
  - `02_knowledge_base/00_indices/skill_update_log.md`
- Update type:
  - new Skill creation
  - references update
  - templates update
  - checklists update
- Reason: absorb the external GitHub skills as a first-class engineering collaboration layer instead of demoting them by default. The project versions preserve repository/PR triage, PR review handling, CI debugging, and branch-to-PR publication workflows, while adding mathematical modeling routing, evidence traceability, live competition restrictions, and Git submission boundary rules.
- Risk: GitHub collaboration signals may be mistaken for modeling evidence or final validity. The new skills explicitly route mathematical, reproducibility, artifact, figure, and paper issues back to the relevant project modeling skills.
- Human approval: user approved the principle that external skills should be adopted when their core capability can become stable project capability.
- Git commit: pending

### Update ID: 2026-05-23-skill-framework-consistency-fix

- Date: 2026-05-23
- Source paper or project: repository skill framework audit requested by user
- Related case study: none
- Related knowledge cards: none
- Target Skill: repository-level `AGENTS.md`; `visualization-designer`; `model-feasibility-tester`; `ai-disclosure-recorder`; `code-reproduction-orchestrator`; `research-paper-writing`
- Changed files:
  - `AGENTS.md`
  - `.agents/skills/visualization-designer/SKILL.md`
  - `.agents/skills/model-feasibility-tester/SKILL.md`
  - `.agents/skills/ai-disclosure-recorder/SKILL.md`
  - `.agents/skills/code-reproduction-orchestrator/SKILL.md`
  - `.agents/skills/research-paper-writing/SKILL.md`
  - `02_knowledge_base/00_indices/skill_update_log.md`
- Update type:
  - SKILL.md boundary clarification
  - repository workflow clarification
- Reason: align the newly added GitHub collaboration layer and external-skill integration layer with the repository root workflow, fix project-first output path inconsistencies, clarify that `code-reproduction-orchestrator` future support files are candidates rather than existing references, and improve `research-paper-writing` trigger wording.
- Risk: these are framework consistency edits, not new modeling rules. Future work should still avoid expanding `SKILL.md` unless the core reasoning order or major scope changes.
- Human approval: user asked to continue with the framework fixes after the overall skill audit.
- Git commit: pending

### Update ID: 2026-05-23-nature-foundation-localization

- Date: 2026-05-23
- Source paper or project: user-approved framework decision to use `nature-figure` and `nature-polishing` as mature foundations while keeping mathematical modeling task gates
- Related case study: none
- Related knowledge cards: none
- Target Skill: repository-level `AGENTS.md`; `visualization-designer`; `chinese-paper-writer`
- Changed files:
  - `AGENTS.md`
  - `.agents/skills/visualization-designer/SKILL.md`
  - `.agents/skills/visualization-designer/references/nature_figure_localization.md`
  - `.agents/skills/chinese-paper-writer/SKILL.md`
  - `.agents/skills/chinese-paper-writer/references/nature_polishing_localization.md`
  - `02_knowledge_base/00_indices/skill_update_log.md`
- Update type:
  - SKILL.md boundary clarification
  - references update
  - repository workflow clarification
- Reason: formalize the "foundation plus local competition gate" pattern. `nature-figure` becomes the high-quality figure foundation for evidence logic, layout, export, and QA, filtered through `visualization-designer`; `nature-polishing` becomes the high-quality writing foundation for argument structure, paragraph logic, hedging, and academic expression, filtered through `chinese-paper-writer`.
- Risk: Nature-style quality may still be over-applied to competition papers. The new localization references require conclusion support, Chinese mathematical modeling conventions, reproducibility, project output paths, and no unsupported novelty or performance claims.
- Human approval: user approved this direction in the thread.
- Git commit: pending
