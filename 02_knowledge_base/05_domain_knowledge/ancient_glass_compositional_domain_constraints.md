# Ancient Glass Compositional Domain Constraints

- Created: 2026-05-26
- Source case: `CUMCM_2022_C_case_study`
- Evidence: official attachment baseline, compositional preprocessing card, classification/sensitivity validation card.
- Status: domain reference seed, not a Skill rule.

## 1. Domain Essence

Ancient glass composition data are constrained by chemical proportions, weathering effects, category labels, and small-sample uncertainty.

## 2. Data Constraints

| Constraint | Meaning | Audit need |
|---|---|---|
| compositional closure | oxide percentages should be interpreted as parts of a whole | row-sum and missing-value audit |
| weathering | composition may shift after weathering | weathering-state separation or restoration rationale |
| small sample | classifier metrics are unstable | cross-validation and sensitivity checks |
| unknown samples | prediction must use identical preprocessing | preprocessing contract |
| feature selection | selected oxides affect distance and boundary | perturbation or alternative-feature comparison |

## 3. Modeling Implications

1. Do not use raw correlations without composition-aware justification.
2. Apply the same preprocessing to known and unknown samples.
3. Treat perfect classification metrics with skepticism.
4. Report near-boundary or unstable unknown labels.

## 4. Non-Transferable Parts

1. C155 exact decision-tree thresholds.
2. C155 exact unknown labels unless reproduced.
3. Grey relational analysis as a default association method.

## 5. Reusable Checks

| Check | Purpose |
|---|---|
| row-sum validity | checks whether percentages are usable |
| preprocessing identity | prevents train/test/unknown mismatch |
| model comparison | reduces overclaiming from one classifier |
| perturbation sensitivity | shows whether labels are stable |
