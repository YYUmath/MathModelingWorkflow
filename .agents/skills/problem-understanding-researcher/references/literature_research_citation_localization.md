# Literature Research and Citation Localization

## Upstream capabilities borrowed

Use the 2026-08-28 Nature Skills snapshot as a reference for:

- `nature-academic-search`: de-duplicated, multi-source literature search and clear source-tier routing;
- `nature-reader`: source-map-first reading, figure/table/equation-aware extraction, and low-confidence marking;
- `nature-paper-card`: claim-evidence inventory and explicit source-boundary labels;
- `nature-citation` and `nature-ref-verifier`: claim-to-reference matching and field-level bibliographic verification.

## Competition research contract

For each external fact used in a route or paper, record:

| Field | Required content |
|---|---|
| Claim needed | The exact domain fact, definition, parameter meaning, standard, or contextual claim |
| Source role | Official rule, standard, primary literature, institutional report, public dataset, or background reference |
| Verification | Direct source page/record checked; bibliographic fields checked when cited |
| Modeling effect | Which variable, constraint, assumption, range check, or interpretation it supports |
| Boundary | What the source does not establish for the current problem |

## Guardrails

1. During a live contest, follow the live-competition search boundary in `SKILL.md`; no answer posts, current-year solution discussions, copied code, or informal solution sources.
2. Use search to understand the domain, data definition, standard, or constraint. Do not treat literature as proof of this problem's model result.
3. Verify a reference from its DOI, publisher, official organization, or reliable primary record before including it. Do not infer a citation from a search-result title.
4. Where full text is unavailable, label the source `metadata-only` or `abstract-only`; do not attribute methods, figures, values, or conclusions not inspected.
5. Prefer concise, directly relevant sources. A long reference list does not improve a competition paper unless every entry has a traceable role.
