# Q2 Key Results

- Training population: 80 pin-fin structures from an 84-row attachment; 4 no-pin-fin structures are external baselines.
- Current-best unified surrogate: cubic polynomial response surface with ridge penalty.
- Strict internal parameter-level holdout NRMSE:
  - thermal resistance: 0.0673;
  - pressure drop: 0.0368;
  - temperature nonuniformity: 0.0695.
- Low-width RBF variants are competitive for thermal resistance and pressure drop, so their difference is passed to Q3 as model uncertainty rather than ignored.
- The surrogate may be used only inside the attachment support domain. Odd pin-row counts remain cross-level interpolation and require risk labeling or extra high-fidelity validation.
