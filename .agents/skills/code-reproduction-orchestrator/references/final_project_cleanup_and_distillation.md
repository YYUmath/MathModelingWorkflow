# Final Project Cleanup and Distillation Reference

Use this reference after a modeling project has produced final code, figures, tables, paper drafts, and audit reports, especially before extracting Knowledge Cards or updating Skills.

## Goal

Convert a competition project from a noisy working directory into a reproducible final evidence package.

## Cleanup Order

1. Identify final paper, final code entrypoints, final figures, compact result tables, source references, AI usage records, and final audit reports.
2. Check whether retained scripts still have their required input tables and figure paths.
3. Delete generated caches, Word lock files, preview pages, OCR page caches, old paper drafts, obsolete export scripts, and superseded route outputs.
4. Delete oversized candidate-enumeration tables only when they can be regenerated from retained scripts or are not needed by final evidence.
5. Write a cleanup manifest in the project audit directory before or during deletion.
6. Re-scan the project after cleanup and compare retained artifacts with the final paper's figure, table, and conclusion claims.

## Keep By Default

- Raw problem statements, official attachments, standards, and cited source notes.
- Final route notes, model formula documents, and final validity audit.
- Runnable solver scripts and final export/visualization scripts.
- Compact tables used directly in the final paper or final visualization scripts.
- Final figures and figures directly referenced by the final paper.
- AI usage disclosure and source access reports.

## Delete By Default

- `__pycache__`, temporary previews, Word lock files, and one-off conversion trials.
- Large full-grid candidate CSV files when compact recommendations, Pareto summaries, or final tables already exist.
- Earlier route outputs whose lessons are captured in audit reports or knowledge cards.
- OCR page images and page-level text caches after their conclusions have been summarized and source confidence has been recorded.

## Required Manifest Fields

- Project path and cleanup date.
- Retained file count and retained size.
- Deleted tracked file count and approximate deleted size.
- Retained core artifacts.
- Deleted categories.
- Full deleted tracked file list when feasible.
- Residual reproducibility risks.

## Misuse Warnings

- Do not delete raw data, official problem files, official templates, source references, or AI disclosure records.
- Do not delete a table merely because it is large if a retained final script still reads it.
- Do not keep every intermediate output for traceability; keep the script, compact summary, and audit record instead.
- Do not claim the cleaned project is reproducible until final scripts and required inputs are checked together.
