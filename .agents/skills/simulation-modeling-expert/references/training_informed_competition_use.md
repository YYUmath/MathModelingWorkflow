# Training-Informed Competition Use

## Purpose

Use this reference when simulation is used for uncertainty propagation, scenario comparison, robustness testing, individual behavior, queues, spatial-temporal evolution, or stochastic decisions.

## Competition Checkpoints

| Checkpoint | Required Question |
|---|---|
| Simulation role | Does simulation answer a question, test robustness, or support a decision? |
| Entities/states | What objects, states, events, or scenarios are simulated? |
| Random assumptions | Which distributions, transition rules, or perturbations are justified? |
| Baseline comparison | What deterministic or simpler scenario will simulation be compared against? |
| Output metrics | Which metrics support the paper conclusion? |
| Reproducibility | Are seeds, repetitions, parameters, and output summaries recorded? |

## Training Lessons

- CUMCM uncertainty and decision tasks show simulation is most useful when it changes a decision or validates robustness.
- WZU project review shows scenario outputs should map to figures, tables, and final claims.
- A moderate innovation can be a better scenario design or perturbation analysis, not necessarily an agent-based or Monte Carlo-heavy model.

## Do Not Generalize

- Do not simulate when an analytical model or direct calculation is clearer.
- Do not present random outputs without uncertainty summaries.
- Do not use simulation as a decorative appendix.
