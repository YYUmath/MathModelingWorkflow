# Nature Polishing Localization for Chinese Mathematical Modeling Papers

## Position

`nature-polishing` is a writing-quality foundation, not a replacement for `chinese-paper-writer`.

Use it to absorb:

1. argument structure
2. paragraph logic
3. reader-oriented flow
4. hedging and limitation expression
5. academic clarity

`chinese-paper-writer` remains responsible for:

1. Chinese mathematical modeling paper structure
2. model-result-conclusion traceability
3. formula, variable, data, figure, and table explanation
4. competition-style concise expression
5. unsupported-claim removal
6. abstract-after-main-body discipline

## Call pattern

1. Start from the modeling claim and its evidence.
2. Use `chinese-paper-writer` to define the section role, required formulas, results, figures, and conclusions.
3. Use `nature-polishing` when paragraph logic, academic tone, hedging, or English scientific expression needs strengthening.
4. Return to `chinese-paper-writer` for Chinese competition-style filtering.

## Competition-style filter

Reject a Nature-style suggestion when it:

- invents novelty, mechanism, performance, data, references, or causal claims
- makes the text sound more like a journal article than a mathematical modeling solution
- weakens the connection among problem requirement, model, result, and conclusion
- hides limitations or uncertainty
- disrupts the required competition paper structure
- turns the abstract into a promotional summary instead of a whole-paper distillation

## Training update rule

When official excellent-paper or official guidance training reveals reusable writing lessons, store them first in:

- `chinese-paper-writer/references/`
- `chinese-paper-writer/templates/`
- `chinese-paper-writer/checklists/`

Only promote repeated, stable lessons into `chinese-paper-writer/SKILL.md`.
