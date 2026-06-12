# Training-Informed Competition Use

## Purpose

Use this reference when an evaluation model affects route choice, scheme selection, ranking, or final recommendations. Training samples show that evaluation is risky when indicators, weights, and score interpretation are treated as neutral defaults.

## Competition Checkpoints

| Checkpoint | Required Question |
|---|---|
| Evaluation need | What decision, ranking, diagnosis, or comparison needs an evaluation score? |
| Indicator meaning | Does each indicator have real-world meaning and a traceable data source? |
| Weight source | Are weights subjective, entropy-based, expert-based, regression-based, or scenario-based? |
| Alternative comparison | Why not use direct thresholding, Pareto comparison, clustering, or optimization instead? |
| Downstream use | Will the score feed a later optimization, grouping, recommendation, or paper conclusion? |
| Robustness | Does the ranking change under weight perturbation or indicator removal? |

## Training Lessons

- Official guidance and excellent-paper analysis repeatedly show that unsupported rankings are weak evidence.
- Evaluation models should support decisions, not replace domain reasoning.
- A moderate innovation can be an indicator correction, scenario-specific weighting, or sensitivity analysis, not necessarily a complex scoring method.

## Do Not Generalize

- Do not promote a paper's indicator set, weight values, or ranking thresholds as default choices.
- Do not claim causal meaning from evaluation scores.
