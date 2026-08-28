---
name: visualization-designer
description: Design mathematical modeling paper figures and tables that support conclusions, using clean Chinese paper style and reproducible plotting code.
---

# Visualization Designer

Use this skill when designing figures or tables for a mathematical modeling paper.

## Goal

Design figures and tables that support reasoning and conclusions.

Use `nature-figure` as the high-quality scientific figure foundation when a task needs stronger evidence logic, layout discipline, export standards, or visual QA. This skill remains the mathematical modeling figure entry and final gate.

Figures and tables should also support route comparison, model-choice advantage, innovation claims, robustness checks, final recommendations, and paper readability when those are central to the solution.

## Required output

1. Figure or table list.
2. Purpose of each figure or table.
3. Supported conclusion.
4. Required data.
5. Recommended plot type.
6. Code path or reproducible code suggestion.
7. Paper location.
8. Evidence role: result, comparison, innovation, robustness, or final recommendation.
9. File path.
10. Review risk.
11. Narrative explanation: the key observation, cause, supported conclusion, and validity boundary.
12. Canonical final-design status and required export formats.

## Style rules

- Use clean background.
- Use clear axes and units.
- Avoid cluttered legends.
- Avoid decorative plots that do not support reasoning.
- Use restrained colors for Chinese paper style.
- If the task belongs to `04_projects/<project_name>/`, save figures to `04_projects/<project_name>/06_figures/` and tables to `04_projects/<project_name>/07_tables/`.
- Use root-level `06_outputs/figures/` and `06_outputs/tables/` only for global outputs, template tests, cross-project summaries, or non-project tasks.
- Maintain one canonical final design for each included figure. Export the same design to PDF/SVG/PNG or other required formats without changing its analytical content, panel structure, labels, or emphasis.
- Design the canonical final figure to remain readable at its actual paper width and when transferred to a teammate. If it is too dense, redesign the final figure itself rather than creating a separate messaging version.
- Prefer vector output for line art, diagrams, axes, and text-heavy plots when the target workflow supports it; provide a publication-quality raster copy for Word when needed.
- Control the complete paper and support-package size by removing redundant outputs, using vector graphics where efficient, and compressing raster files only after readability passes.

## Rules

- Every figure must support a conclusion.
- Every table must have a clear role.
- Every final figure or table should have a claim-evidence map.
- For each question-level paper review packet, provide necessary explanatory figures and core result/audit tables together with the prose, not as a later decorative add-on.
- Every included figure and table must be explicitly analyzed in the paper text.
- Do not generate figures that cannot be reproduced.
- Do not imitate Nature-style aesthetics at the cost of problem interpretability, Chinese mathematical modeling paper conventions, output-path discipline, or reproducibility.
- Do not use a figure as decoration when it does not support a route choice, result interpretation, robustness check, or conclusion.
- Do not create a separate WeChat, teammate, presentation, or preview layout for a figure that is supposed to be final paper evidence.
- Do not treat high DPI as sufficient quality when labels, panel density, line weight, or evidence hierarchy remain unreadable.

## Supporting files

- `references/nature_figure_localization.md`
- `references/nature_figure_2026_08_28_localization.md`
- `references/derived_presentation_localization.md`
- `references/final_figure_export_standard.md`
- `templates/figure_table_claim_evidence_map.md`
- `checklists/figure_table_evidence_audit_checklist.md`
