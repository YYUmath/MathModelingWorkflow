---
name: visualization-designer
description: Design mathematical modeling paper figures and tables that support conclusions, using clean Chinese paper style and reproducible plotting code.
---

# Visualization Designer

Use this skill when designing figures or tables for a mathematical modeling paper.

## Goal

Design figures and tables that support reasoning and conclusions.

Use `nature-figure` as the high-quality scientific figure foundation when a task needs stronger evidence logic, layout discipline, export standards, or visual QA. This skill remains the mathematical modeling figure entry and final gate.

## Required output

1. Figure or table list.
2. Purpose of each figure or table.
3. Supported conclusion.
4. Required data.
5. Recommended plot type.
6. File path.
7. Reproducible code suggestion.

## Style rules

- Use clean background.
- Use clear axes and units.
- Avoid cluttered legends.
- Avoid decorative plots that do not support reasoning.
- Use restrained colors for Chinese paper style.
- If the task belongs to `04_projects/<project_name>/`, save figures to `04_projects/<project_name>/06_figures/` and tables to `04_projects/<project_name>/07_tables/`.
- Use root-level `06_outputs/figures/` and `06_outputs/tables/` only for global outputs, template tests, cross-project summaries, or non-project tasks.

## Rules

- Every figure must support a conclusion.
- Every table must have a clear role.
- Do not generate figures that cannot be reproduced.
- Do not imitate Nature-style aesthetics at the cost of problem interpretability, Chinese mathematical modeling paper conventions, output-path discipline, or reproducibility.

## Supporting files

- `references/nature_figure_localization.md`
