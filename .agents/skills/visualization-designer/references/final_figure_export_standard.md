# Canonical Final Figure Export Standard

Each paper figure has one canonical final design. A format export is not a new
design.

## Required principle

The panel layout, labels, annotations, scales, highlighted evidence, legend,
caption meaning, and supported conclusion must remain identical across exports.
Do not create a simplified teammate or messaging version.

## Export profiles

| Export | Preferred use | Requirements |
|---|---|---|
| PDF or SVG | LaTeX, line art, diagrams, text-heavy plots | embedded or available fonts, no clipping, editable/searchable text when practical |
| PNG | Word and raster-required workflows | rendered from the canonical design, sufficient dimensions at final paper width, readable labels, controlled file size |
| TIFF or contest-specific format | only when required | derived from the canonical design and checked after conversion |

## Readability gate

Review the actual final placement, not only a zoomed source image:

1. all text, ticks, legends, and annotations are readable at paper width;
2. important curves, intervals, and regions remain distinguishable;
3. line weight and marker size survive Word/PDF conversion;
4. multi-panel order and panel labels remain obvious;
5. the conclusion-relevant pattern is visible without verbal rescue;
6. transfer to a teammate does not require a different layout.

If the gate fails, revise the canonical figure by splitting panels, removing
nonessential detail, enlarging labels, using a more suitable chart, or moving
secondary evidence to an appendix. Increasing DPI alone is not a valid repair
for an overcrowded design.

## Size control

Control package size after readability passes. Prefer vector graphics for line
art, avoid duplicate raster copies, crop unused whitespace, and use lossless or
high-quality compression appropriate to the plot. Record the final file sizes
in the delivery manifest.
