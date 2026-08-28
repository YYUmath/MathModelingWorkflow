# Nature Figure 2026-08-28 Localization for Mathematical Modeling Papers

## Source and status

- Upstream: `Yuan1z0825/nature-skills`, commit `bd4e415c1dcaf6df4ca701f8f8492a97e4b49921` (2026-08-28).
- Local immutable source snapshot: `99_external/skill_sources/nature-skills-upstream-2026-08-28/`.
- Source license: Apache-2.0; retain the upstream snapshot and attribution.
- Integration level: active **support-layer rules** for `visualization-designer`, not a replacement of the competition figure workflow.

## What is adopted

1. **Figure contract before drawing.** State the conclusion to be supported, its evidence chain, expected reader action, necessary data, panel roles, paper position, export needs, and review risks before coding.
2. **Role-differentiated multi-panel design.** A multi-panel figure should answer one paper-level reader question. Panels may respectively establish phenomenon, compare candidates, test robustness, or delimit applicability; they must not merely repeat metrics in different decorations.
3. **Rendered-object QA.** For final multi-panel figures, inspect the exported PDF at paper width. Audit comparable panel alignment, clipped or overlapping text, readable embedded text, and panel-level evidence hierarchy. Save the audit output or a documented manual review record with the figure source.
4. **Post-revision recheck.** Changing data geometry, axes, labels, legends, annotations, font, panel dimensions, or layout invalidates the previous rendered QA; re-export and recheck.
5. **Evidence first, aesthetics second.** Typography, palette, direct labels, and panel balance are used only to make a supported conclusion easier to inspect. They cannot compensate for missing data, a weak comparison, or a decorative plot.

## Competition localization rules

1. `visualization-designer` remains the entry point and final gate. Each included figure must map to a reproducible script/data source, a claim-evidence map, and a paragraph that explains the observation, its modeling implication, and boundary.
2. Use one canonical final design for Word, LaTeX, PDF, submission, and teammate transfer. If paper-width readability fails, revise the final design itself; do not create a separate WeChat or teammate version.
3. The upstream Python/R backend preference mechanism is optional. Existing project code, data, and verified plotting environment decide the backend; do not introduce a new backend or install dependencies merely for a QA convenience.
4. The upstream automated PDF auditors are valuable but are not presumed available. If their required runtime is absent, report the missing dependency and its quality impact before installation. Manual visual inspection remains mandatory but must not be misreported as an automated pass.
5. Do not use the upstream OpenRouter/AI graphical-abstract route as a source of quantitative evidence. A draft schematic may only clarify an already verified mechanism, must carry provenance and human scientific review, and cannot fabricate a mechanism, data relation, or result.
6. Do not import Nature journal display budgets, dark image plates, biological image-integrity conventions, or wide supplementary-figure conventions as contest requirements. Apply them only when they genuinely improve a mathematical-modeling figure without reducing clarity or reproducibility.

## Required final-figure record

For a final figure, record at least:

| Item | Required record |
|---|---|
| Claim | Exact supported conclusion and applicability boundary |
| Evidence | Data, model output, comparison, or robustness check used |
| Design | Panel role, scale/unit, label/legend strategy, actual paper width |
| Reproducibility | Source script, input data/version, seed and output paths when applicable |
| QA | Rendered PDF inspection; alignment/collision/text audit result or documented dependency limitation |
| Delivery | Canonical PDF/SVG/PNG exports with unchanged analytical content |

## Do not adopt by default

- Upstream demo assets or third-party visual examples as competition-paper materials.
- AI-generated graphical abstracts as proof of a mechanism or result.
- A universal `Python or R` blocking question when the project already has a validated backend.
- Journal-specific production rules as if they were CUMCM/APMCM format rules.
