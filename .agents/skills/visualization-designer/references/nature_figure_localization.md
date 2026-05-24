# Nature Figure Localization for Mathematical Modeling

## Position

`nature-figure` is a quality foundation, not a replacement for `visualization-designer`.

Use it to absorb:

1. evidence-first figure planning
2. panel-to-claim mapping
3. layout discipline
4. export and visual QA standards
5. readable scientific styling

`visualization-designer` remains responsible for:

1. whether the figure or table supports a mathematical modeling conclusion
2. whether the visual form fits a Chinese mathematical modeling paper
3. whether required data and reproducible code exist
4. whether outputs follow project paths
5. whether the visual explanation can be written clearly in the paper

## Call pattern

1. Start with the conclusion the figure/table must support.
2. Use `visualization-designer` to define purpose, data, conclusion, output path, and reproducible code.
3. Use `nature-figure` when higher visual quality, multi-panel organization, export QA, or journal-grade polish is needed.
4. Return to `visualization-designer` for final competition-style filtering.

## Competition-style filter

Reject a Nature-style suggestion when it:

- makes the figure decorative rather than evidential
- hides axis meaning, units, parameter meaning, or model output
- requires unreproducible manual editing
- uses styling that distracts from the mathematical modeling conclusion
- does not fit project output-path rules
- makes the paper look like a journal manuscript at the expense of competition readability

## Training update rule

When official excellent-paper training reveals reusable figure or table lessons, store them first in:

- `visualization-designer/references/`
- `visualization-designer/templates/`
- `visualization-designer/checklists/`

Only promote repeated, stable lessons into `visualization-designer/SKILL.md`.
