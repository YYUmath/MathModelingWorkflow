# Statistics and Pre-Review Localization

## Upstream capabilities borrowed

- `nature-statistics`: inspect the analysis unit, replication structure, comparison definition, uncertainty, effect magnitude, model assumptions, and figure-statistics alignment before interpreting a result.
- `nature-reviewer`: use evidence pointers, severity calibration, resolution tests, and separate major from minor concerns.
- `nature-response`: maintain an issue-to-action-to-artifact record when a human review requires revision, without claiming work that has not been done.

## Adapted audit additions

For each high-priority conclusion, check:

| Question | Required review |
|---|---|
| What is being compared? | Same data slice, constraints, metric, scenario definition, and baseline unless a difference is explicitly studied |
| What is one observation? | State the independent object or decision unit; do not inflate evidence with repeated measurements |
| What does the number mean? | Give unit, precision, uncertainty/sensitivity or applicable range, and decision interpretation |
| Is the claim proportional? | Distinguish association, ranking, prediction, optimization improvement, and causal mechanism |
| Can it be repaired? | Assign severity, exact evidence pointer, required action, and acceptance test |

## Guardrails

1. This is not a substitute for reanalysing raw data or for professional statistical consultation when the design is unclear.
2. Do not import Nature editorial novelty or broad-interest criteria as a competition scoring standard.
3. A simulated reviewer report is an internal issue-finding aid, not an independent jury, final ranking prediction, or substitute for human review.
4. A revision tracker may state only verified completed changes. Unresolved factual choices remain visible as `AUTHOR_INPUT_NEEDED` or an equivalent project action item.
