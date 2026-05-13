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

### Update ID: 2026-05-05-CUMCM-2025-A-paper-A-event-window-skill-support

- Date: 2026-05-05
- Source paper or project: `00_raw_papers/CUMCM/2025_A/excellent_papers/paper_A.pdf`
- Related case study: `02_knowledge_base/01_case_studies/CUMCM_2025_A_paper_A_case_study.md`
- Related knowledge cards:
  - `02_knowledge_base/02_knowledge_cards/problem_decomposition/CUMCM_2025_A_progressive_resource_expansion.md`
  - `02_knowledge_base/02_knowledge_cards/model_modules/CUMCM_2025_A_geometric_visibility_smoke_sphere.md`
  - `02_knowledge_base/02_knowledge_cards/model_interfaces/CUMCM_2025_A_kinematics_to_bool_interval_interface.md`
  - `02_knowledge_base/02_knowledge_cards/data_processing/CUMCM_2025_A_result_template_field_mapping.md`
  - `02_knowledge_base/02_knowledge_cards/validation/CUMCM_2025_A_discretization_sensitivity_validation.md`
  - `02_knowledge_base/02_knowledge_cards/visualization/CUMCM_2025_A_strategy_result_tables_as_visual_evidence.md`
  - `02_knowledge_base/02_knowledge_cards/writing/CUMCM_2025_A_mechanism_to_optimization_narrative.md`
  - `02_knowledge_base/02_knowledge_cards/pitfalls/CUMCM_2025_A_decomposition_and_artifact_verification_risk.md`
- Related pipeline pattern: `02_knowledge_base/03_pipeline_patterns/mechanism_event_window_resource_expansion_pipeline.md`
- Target Skill:
  - `pipeline-pattern-matcher`
  - `model-interface-auditor`
  - `model-validity-auditor`
  - `model-feasibility-tester`
  - `visualization-designer`
  - `chinese-paper-writer`
- Changed files:
  - `.agents/skills/pipeline-pattern-matcher/references/event_window_resource_expansion.md`
  - `.agents/skills/pipeline-pattern-matcher/templates/event_window_pipeline_template.md`
  - `.agents/skills/model-interface-auditor/references/boolean_event_interval_interfaces.md`
  - `.agents/skills/model-interface-auditor/checklists/event_window_interface_checklist.md`
  - `.agents/skills/model-interface-auditor/templates/event_window_interface_audit_template.md`
  - `.agents/skills/model-validity-auditor/checklists/decomposition_and_deliverable_traceability_checklist.md`
  - `.agents/skills/model-feasibility-tester/references/discretization_sensitivity_for_event_windows.md`
  - `.agents/skills/model-feasibility-tester/checklists/discretization_boundary_checklist.md`
  - `.agents/skills/visualization-designer/references/optimization_strategy_result_tables.md`
  - `.agents/skills/visualization-designer/templates/strategy_result_table_template.md`
  - `.agents/skills/chinese-paper-writer/references/mechanism_to_optimization_narrative.md`
  - `.agents/skills/chinese-paper-writer/templates/mechanism_optimization_section_template.md`
  - `02_knowledge_base/00_indices/skill_update_log.md`
- Update type:
  - references update
  - templates update
  - checklists update
- Reason: The CUMCM 2025 A paper analysis produced a reusable event-window resource expansion chain: shared mechanism model, boolean event judgment, interval objective, progressive resource optimization, decomposition, and deliverable traceability. The knowledge is broadly useful but too detailed for any `SKILL.md`, so it was stored in references, templates, and checklists.
- Risk: Do not apply this pattern to unrelated multi-question problems without a shared state mechanism and event-window interface. Decomposition routes must still be audited against the original global objective.
- Human approval: User explicitly approved the listed files in chat on 2026-05-05.
- Git commit: not committed


## 2026-05-07 OCR Evidence Update

- Human approval: user requested full-paper OCR, confidence improvement, pattern/skill update, and new knowledge cards.
- OCR engine: existing `paddleocr-local` environment via bridge scripts.
- Generated candidate cards: `02_knowledge_base/02_knowledge_cards/ocr_candidate_cards_20260507/`
- Generated candidate pipeline patterns: `02_knowledge_base/03_pipeline_patterns/ocr_candidates_20260507/`
- Skill reference/checklist updates:
  - `.agents/skills/code-reproduction-orchestrator/references/ocr_reproduction_workflow.md`
  - `.agents/skills/knowledge-card-builder/checklists/ocr_candidate_card_checklist.md`
  - `.agents/skills/pipeline-pattern-matcher/references/ocr_pipeline_candidate_rules.md`
- Conservative boundary: no SKILL.md changed; OCR-only materials remain R1/candidate until runnable reproduction.
