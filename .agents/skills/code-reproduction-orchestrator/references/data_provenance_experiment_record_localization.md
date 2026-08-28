# Data, Statistical, and Experiment-Record Localization

## Upstream capabilities borrowed

- `nature-data`: inventory each dataset, access condition, source, and availability boundary before drafting a sharing statement or artifact package.
- `nature-experiment-log`: structured run records with raw-material linkage, missing-field disclosure, and anomaly preservation.
- `nature-statistics`: explicit analysis unit, replication/observation unit, model or test definition, uncertainty, and result-reporting completeness.

## Project run record

For every formal or decision-making run, preserve:

| Field | Record |
|---|---|
| Run identity | Question, baseline version, script/commit/hash where available, date |
| Data provenance | Source, file/version/hash, permitted use, preprocessing inputs |
| Analysis unit | Object, time window, sample/group, or simulated scenario treated as one observation |
| Configuration | Parameters, seed, solver/test/model version, stopping rule |
| Outputs | Tables, figures, result files, key metrics and their units |
| Checks | Constraint/feasibility, numerical/range, comparison, uncertainty or sensitivity checks |
| Exceptions | Failed runs, missing data, dependency issue, manual intervention, rollback trigger |

## Guardrails

1. Do not imply a public repository, DOI, data license, or data-access route that has not been verified.
2. Do not call repeated model runs, spatial cells, time records, or technical duplicates independent observations without defining the analysis unit.
3. Preserve failed or superseded runs. A current-best decision must remain reconstructible from its candidate comparison.
4. The project artifact manifest is authoritative. The upstream log format is a support pattern, not a parallel source of truth.
