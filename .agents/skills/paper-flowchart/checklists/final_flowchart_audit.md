# Final Flowchart Audit Checklist

Use before final review, export, or delivery.

## Source And Evidence

- [ ] The final or near-final paper is the source of truth.
- [ ] Every formal node maps to a paper section, formula, model, table, figure, result, algorithm, or conclusion.
- [ ] Every formal edge maps to actual data transfer, model reuse, constraint extension, comparison, recomputation, validation, or conclusion support.
- [ ] Unsupported or uncertain content appears only in the outline/report.
- [ ] No method, validation, conclusion, or dependency absent from the paper appears in the formal figure.

## Logic Graph And Topology

- [ ] The evidence-backed directed logic graph was built before layout selection.
- [ ] The reading task and figure role were selected before choosing a layout.
- [ ] A whole-paper synopsis, question structure, model-interface system, algorithm loop, and non-flow alternative were not treated as interchangeable.
- [ ] Section or question order was not treated as dependency without evidence.
- [ ] The selected topology matches the paper: linear, branch-and-merge, parallel comparison, feedback/recomputation, hierarchy, algorithm loop, or mixed.
- [ ] The selected layout prototype matches the actual topology rather than the question count or model type.
- [ ] Real branches, merges, comparisons, feedback paths, and loops are visible.
- [ ] Independent questions remain parallel instead of being connected by false arrows.
- [ ] Question or section containers orient the reader without hiding cross-container relations.

## Content Compression

- [ ] Labels use concise paper-specific mathematical language.
- [ ] Formal nodes do not repeatedly use `本节任务`, `建模论证`, `结果证据`, or `本节结论`.
- [ ] Generic nodes such as `建立模型`, `分析结果`, and `得出结论` have been replaced.
- [ ] One or two decisive results are visible when they materially support conclusions.
- [ ] The figure does not invent a unified conclusion or evaluation block absent from the paper.
- [ ] Internal audit roles remain in the outline rather than becoming a fixed formal-node pattern.

## Total And Local Diagrams

- [ ] The total chart shows the whole-paper mathematical logic at paper width.
- [ ] Later-question extensions are shown as extensions of the base model instead of duplicated full panels when appropriate.
- [ ] Formula-heavy, geometric, algorithmic, state-transition, or uncertainty details are moved to local diagrams when needed.
- [ ] Complex model-to-model transfers are moved to or supported by a model-interface diagram when needed.
- [ ] Local diagrams explain hidden calculations or interfaces instead of repeating the total chart.
- [ ] Acronym-only nodes are expanded by role, input, or output in the total or local diagram.
- [ ] A simple sequence or parameter specification uses a step list or table when that is clearer than a flowchart.

## Excellent-Paper Comparison

- [ ] The comparison uses an excellent paper that actually contains the relevant figure type.
- [ ] Borrowed topology or layout ideas match the current paper's logic.
- [ ] The comparison distinguishes content fidelity from visual-layout similarity.
- [ ] Claims such as `版式合规` are supported by direct image comparison, not OCR keywords alone.

## Readability

- [ ] The main mathematical route is visible without reading every sentence.
- [ ] The first-glance path is identifiable within three seconds.
- [ ] L1 core-model or decisive-conclusion nodes are visually stronger than supporting nodes.
- [ ] L2 model-changing relations are grouped near the L1 node they modify.
- [ ] L3 implementation nodes and L4 annotations do not compete with the main route.
- [ ] Each panel or subsystem has one visual center.
- [ ] Nodes are short enough to scan.
- [ ] Parallel lanes, convergence, feedback, and loops carry real meaning.
- [ ] Colors and containers indicate structure rather than decoration.
- [ ] Problem-number containers are less prominent than the mathematical argument.
- [ ] Cross-question and cross-model edges name the transferred variable or mathematical relation.
- [ ] Large decorative arrows or background shapes do not replace explicit relations.
- [ ] L1 and L2 labels remain readable at the intended paper width.
- [ ] The figure cannot fit an unrelated paper after changing only labels.

## Paper-Native Presentation

- [ ] The figure performs one clear explanatory role in the surrounding paper.
- [ ] The external caption can name the figure without requiring a large internal title.
- [ ] The figure does not repeat the abstract, final conclusion, or nearby prose.
- [ ] Common-data banners, KPI-style result cards, and final-conclusion banners are removed unless structurally necessary.
- [ ] Numerical results remain in prose, tables, or result figures unless essential to understanding the flow.
- [ ] Colors remain restrained and readable in grayscale.
- [ ] The rendered figure can coexist with surrounding paragraphs without dominating the page.

## Layout Geometry

- [ ] `scripts/audit_drawio_layout.py` was run on every delivered draw.io file.
- [ ] No edge-edge crossing remains.
- [ ] No edge segment overlaps another edge segment.
- [ ] No edge passes through an unrelated non-container node.
- [ ] No diagonal segment remains in an orthogonal flowchart.
- [ ] No long cross-module edge uses excessive doglegs or visual backtracking.
- [ ] Long cross-module edges have explicit waypoints or enough whitespace.
- [ ] If the mechanical audit still reports findings, the figure is labeled as not layout-ready.

## Output Integrity

- [ ] The draw.io source path and outline path are recorded.
- [ ] The selected figure role, layout prototype, first-glance path, and visual levels are recorded.
- [ ] The audit or comparison report records remaining weaknesses.
- [ ] The layout-audit command and result are recorded.
- [ ] SVG/PDF export is claimed only after an actual export command or GUI export.
