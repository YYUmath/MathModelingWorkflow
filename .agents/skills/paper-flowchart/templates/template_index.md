# Paper Flowchart Template Index

This directory contains draft and audit templates. There is intentionally no default formal total-flow template.

Use them only after the paper-specific node-edge outline is complete. Rewrite every label from the current paper.

Read `references/figure_role_and_layout_prototypes.md` before choosing any template. These files are starting assets or diagnostic panels, not layout decisions.

| File | Purpose |
|---|---|
| `question-block-panel-flow.drawio` | Deprecated as a formal layout. Use only for modeling-density diagnosis; do not let it replace the paper narrative. |
| `question-block-total-flow.drawio` | Deprecated as a formal layout. Use only for early diagnosis or a route draft. |
| `local-geometry-formula-panel.drawio` | Preferred local panel for geometry, coverage, coordinate, or formula-derivation questions. |
| `local-model-interface-panel.drawio` | Preferred local panel for forecast/evaluation/feature outputs feeding optimization or decision models. |
| `local-algorithm-panel.drawio` | Preferred local panel for iterative algorithms, dynamic programming, Bayesian updates, simulations, or uncertainty propagation. |
| `local-geometry-formula-flow.drawio` | Older quick local flow template for geometry/formula details. |
| `local-model-interface-flow.drawio` | Older quick local flow template for model-interface details. |
| `local-algorithm-detail-flow.drawio` | Older quick local flow template for algorithm details. |
| `final-flow-outline-template.md` | Outline template for question targets, models, solution methods, outputs, and cross-question links. |

The actual final flowchart must be drawn from the evidence-backed logic graph, selected figure role, selected topology, and selected layout prototype in `final-flow-outline.md`.

Use local templates only after a trigger is identified in the outline. Do not create local diagrams as decoration.

For a final-paper flowchart, do not start from a reusable total template. Use panel templates only to audit or supplement mathematical detail. The older flow templates are intentionally low-density and must not be treated as final-grade assets.

## Layout Prototypes

Layout prototypes are defined in `references/figure_role_and_layout_prototypes.md`:

- `linear-model-workflow`
- `branch-merge-evidence`
- `baseline-with-extensions`
- `model-interface-system`
- `scenario-comparison-matrix`
- `algorithm-loop`
- `mixed-paper-synopsis`

These prototypes describe topology and composition only. They do not prescribe node content, question count, color, or model type.

Before delivering any draw.io source, run `../scripts/audit_drawio_layout.py` from the skill directory or the equivalent repository-relative command. A file with reported edge crossings, edge overlaps, or edges through nodes is not layout-ready.
