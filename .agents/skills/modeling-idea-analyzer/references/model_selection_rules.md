# Model Selection Rules

Use these rules when turning schemas into candidate modeling ideas.

## Selection Order

1. Official deliverables.
2. Data availability and data quality.
3. Real-world mechanism and constraints.
4. Required output form.
5. Interpretability and paper-writing clarity.
6. Runtime and implementation risk.
7. Visualization and result presentation value.

## Fit Tests

Before selecting a model, answer:

| Question | If no |
|---|---|
| Does the model output directly answer a required deliverable? | Do not use it as a main model. |
| Are the required inputs available or defensibly assumed? | Use a simpler route or mark as high risk. |
| Can the model's assumptions be stated clearly? | Avoid formal-looking but opaque methods. |
| Can a minimal feasibility experiment be run quickly? | Treat as exploratory only. |
| Will the result feed later stages? | Risk of decorative model stacking. |
| Can the paper explain the model in limited space? | Prefer a more transparent method. |

## Route Types

### Conservative Route

- Uses stable, interpretable models.
- Has clear data needs.
- Minimizes implementation risk.
- Best for limited time or uncertain data.

### Moderate Innovation Route

- Adds one meaningful improvement, such as uncertainty, robustness, or hybrid structure.
- Keeps interfaces clear.
- Best when data and time are enough for validation.

### High-Risk High-Reward Route

- Uses advanced or novel models.
- Must include fallback plan and feasibility gate.
- Should not become the main route until tested.
