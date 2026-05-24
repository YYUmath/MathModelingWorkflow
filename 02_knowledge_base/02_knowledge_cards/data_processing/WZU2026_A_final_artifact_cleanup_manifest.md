---
card_id: WZU2026_A_final_artifact_cleanup_manifest
source_case: 04_projects/WZU2026_A_EV_Battery/09_audit/project_cleanup_manifest_2026-05-13.md
source_paper: project:WZU2026_A_EV_Battery
evidence_source: 04_projects/WZU2026_A_EV_Battery/09_audit/project_cleanup_manifest_2026-05-13.md; 04_projects/WZU2026_A_EV_Battery/09_audit/final_optimized_validity_audit.md
knowledge_type: code_workflow
task_tags: artifact_manifest; project_cleanup; reproducibility; finalization
model_tags: code_reproduction; result_traceability
data_tags: final_tables; final_figures; audit_reports; generated_cache
domain_tags: EV_battery; policy_compliance; competition_project
recommended_views: validation_view; writing_view
pipeline_position: post_project_review
input_type: project_artifacts; git_status; final_paper_outputs
output_type: cleanup_manifest; retained_artifact_set
transferability: high
risk_of_blind_imitation: medium
---

# Knowledge Card: Final Artifact Cleanup Manifest

## 1. Source position

- Source paper: project `WZU2026_A_EV_Battery`
- Source case: `04_projects/WZU2026_A_EV_Battery/09_audit/project_cleanup_manifest_2026-05-13.md`
- Evidence source: final cleanup manifest and final validity audit
- Corresponding subproblem: whole-project finalization
- Pipeline position: after final paper/export/audit, before knowledge distillation

## 2. Core reusable experience

Before extracting reusable knowledge from a competition project, first reduce the working directory to a final evidence package. Keep final code, final paper, compact result tables, final figures, source notes, AI usage records, and audits. Remove caches, preview pages, old route outputs, draft documents, and oversized candidate grids that can be regenerated.

## 3. Applicable conditions

- The project has already reached a final route and final paper/export stage.
- Multiple versions of scripts, tables, figures, and paper drafts coexist.
- Large generated CSV files make the repository heavy but are not directly used by the final paper.

## 4. Unsuitable conditions

- During active modeling before the final route is stable.
- When the only copy of a result is an intermediate file and the generating script is missing.
- When official raw data or official result templates are mixed with generated files.

## 5. Input

- `git status` and project file inventory.
- Final paper and final figure/table references.
- Final code entrypoints and their input file dependencies.
- Audit reports and source notes.

## 6. Output

- A cleanup manifest.
- A retained artifact set.
- A deletion list for temporary, duplicated, obsolete, or oversized files.

## 7. Method or model framework

Use a four-class decision rule:

1. Keep final evidence.
2. Keep scripts and compact inputs needed to reproduce final evidence.
3. Delete generated intermediates that are reproducible from retained scripts.
4. Delete obsolete versions whose lessons are already summarized in audit reports or knowledge cards.

## 8. Strengths

- Reduces repository size.
- Makes later review and knowledge extraction less noisy.
- Forces explicit code-output-paper traceability.

## 9. Reusable parts

- Cleanup manifest structure.
- Retained/deleted artifact classes.
- Dependency check before deleting large tables.

## 10. Non-reusable parts

- Exact file names from the WZU EV battery project.
- The specific retained table list, which depends on final scripts.

## 11. Transferability

High. Most competition projects accumulate temporary previews, draft documents, large generated tables, and obsolete route outputs.

## 12. Risk of blind imitation

Medium. Blind deletion can break reproducibility if retained scripts still depend on deleted tables.

## 13. Recommended views

- `validation_view`
- `writing_view`

## 14. Suitable previous and next modules

### Previous modules

- `code-reproduction-orchestrator`
- `model-validity-auditor`

### Next modules

- `knowledge-card-builder`
- `skill-evolution-manager`

## 15. Reproduction suggestions

After cleanup, run a static dependency check for final scripts and, when feasible, rerun final export or visualization scripts.

## 16. Risks

- Mathematical risk: deleting route outputs before their conclusions are audited.
- Data risk: deleting final script input tables.
- Evidence risk: losing paper figure/table provenance.
- Writing risk: final paper refers to a figure or table no longer retained.
