# Training-Informed Competition Use

## Purpose

Use this reference when classification, clustering, recognition, anomaly detection, or feature analysis assigns objects to groups used later in the solution.

## Competition Checkpoints

| Checkpoint | Required Question |
|---|---|
| Label situation | Are labels official, derived, weak, missing, or only implicit? |
| Feature validity | Do features preserve the real data structure, units, and constraints? |
| Model choice | Is the task supervised classification, unsupervised clustering, recognition, anomaly detection, or feature screening? |
| Baseline | What simple interpretable baseline will complex methods be compared against? |
| Downstream use | How will classes or clusters affect later prediction, optimization, evaluation, or conclusions? |
| Sensitivity | Are labels stable under feature choices, preprocessing, thresholds, or random seeds? |

## Training Lessons

- CUMCM 2022 C training shows that compositional data can create artificial correlations if raw proportions and row-sum constraints are ignored.
- Unknown-sample identification is not complete unless the classification result is interpretable and tied to a later conclusion or decision.
- Moderate innovation can be feature construction, CLR/log-ratio preprocessing, sensitivity analysis, or classification-to-decision coupling.

## Do Not Generalize

- Do not promote a single paper's threshold, feature subset, or cluster count as a default.
- Do not treat cluster labels as meaningful unless their interpretation is justified.
- Do not use supervised metrics when labels do not exist.
