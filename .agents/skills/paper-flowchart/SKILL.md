---
name: paper-flowchart
description: Use when creating, revising, or auditing draw.io / diagrams.net flowcharts for CUMCM-style mathematical modeling papers, especially when the figure must faithfully condense the final paper's models, results, conclusions, and cross-question logic.
---

# Paper Flowchart

## Core Principle

A final-paper flowchart is a visual synopsis of the paper's **actual mathematical logic**. Decide the figure's reading role, build the manuscript logic graph, and only then choose a layout prototype.

Paper section order is not automatically a dependency chain. Problem-number containers, narrative-role tables, and reusable layouts are optional aids, not the formal figure's required grammar.

## Non-Negotiable Rules

1. Use the final or near-final paper as the source of truth.
2. Every formal node and edge must map to actual paper evidence.
3. Extract the real dependency graph before drawing: branch, merge, reuse, comparison, recomputation, hierarchy, loop, or justified linear progression.
4. Do not draw an arrow merely because one question appears before another.
5. Do not introduce methods, validations, conclusions, or dependencies absent from the paper.
6. Use short paper-specific mathematical labels. Avoid repeated meta-labels such as `本节任务`, `建模论证`, `结果证据`, and `本节结论` in the formal figure.
7. Include a small number of high-signal results that determine the paper's conclusions.
8. Use draw.io / diagrams.net as the formal source format.
9. A flowchart with obvious edge overlap, line crossing, or edges running through nodes is not a usable bottom draft.
10. Do not use one visual grammar for whole-paper synopsis, question structure, model interface, and algorithm-loop figures.
11. Visual hierarchy must reflect mathematical hierarchy; equally weighted boxes are not a finished layout.

## Required Workflow

1. Locate the final or near-final paper. If only an early route exists, label the result as a route draft.
2. Build the manuscript-evidence map in `templates/final-flow-outline-template.md`.
3. Extract logic atoms: inputs, analyses, formulas, models, constraints, solvers, results, comparisons, validations, and conclusions.
4. Build an evidence-backed directed logic graph. Reject unsupported edges.
5. Read `references/figure_role_and_layout_prototypes.md`; decide whether each needed figure is a whole-paper synopsis, question structure, model-interface system, algorithm loop, or a non-flow alternative.
6. Read `references/manuscript_logic_topology_rules.md`; choose the topology that matches the graph.
7. Use problem-number or section containers only when they improve orientation without hiding the real topology.
8. Read `references/paper_synopsis_flowchart_rules.md` to select and compress paper-specific content.
9. Read `references/total_local_flowchart_rules.md` and split formula-heavy, algorithmic, geometric, model-interface, or state-transition details into local diagrams when needed.
10. Read `references/visual_hierarchy_and_paper_width_rules.md`; assign visual levels and plan the paper-width reading path.
11. Read `references/excellent_paper_presentation_rules.md`; remove poster-like content and plan how the figure will coexist with surrounding paper text.
12. Create the node-edge and layout outline before editing draw.io.
13. Draw a paper-specific figure from a matching layout prototype. There is no default formal total-flow template.
14. Read `references/layout_overlap_audit_rules.md` and run the draw.io layout audit script on every delivered draw.io source.
15. Run `checklists/final_flowchart_audit.md` and produce an audit or comparison report.

## Conditional References

- Read `references/excellent_paper_flowchart_rules.md` when comparing with official excellent papers.
- Read `references/question_block_flowchart_rules.md` when the body is organized by question number.
- Read `references/template_quality_rules.md` when a draft looks generic, linear, text-heavy, or template-driven.
- Read `references/figure_role_and_layout_prototypes.md` whenever the requested figure type or layout is unclear.
- Read `references/visual_hierarchy_and_paper_width_rules.md` before visual refinement or formal delivery.
- Read `references/excellent_paper_presentation_rules.md` when a figure looks like a poster, dashboard, or presentation slide.
- Read `references/layout_overlap_audit_rules.md` before delivering or revising any draw.io figure.

## Drawing Rules

- Let graph structure carry meaning: parallel inputs, convergence, extension, recomputation, comparison, and loops must be visible.
- Make the core model evolution or decisive conclusion the first-glance reading path.
- Preserve the paper's terminology, model names, result names, and conclusion meaning.
- Prefer concise labels such as `Beta共轭先验更新`, `16种策略期望利润比较`, or `相关性约束加入CVaR模型`.
- Label cross-model and cross-question edges with the transferred variable or mathematical relation.
- Use color, border, size, and whitespace to distinguish core model evolution, supporting relations, solution methods, and evidence.
- Keep the total figure readable at paper width; move hidden calculations to local diagrams.
- Route edges through whitespace. If cross-module edges overlap or pass through nodes, add waypoints, move modules, or split the diagram.
- Do not create a unified conclusion or evaluation block unless the paper actually contains that synthesis.
- Keep internal uncertainty notes in the outline or report, not the formal figure.
- Use a numbered step list or parameter table instead of a flowchart when no meaningful branch, merge, transfer, or loop exists.

## Output Package

Deliver:

- `final-flow-outline.md`;
- a paper-specific total `*.drawio`;
- local-detail `*.drawio` files when triggered;
- an audit or comparison report;
- layout-audit result for each delivered draw.io source;
- export files only when an actual export command or GUI export was run.
