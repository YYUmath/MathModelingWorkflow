# EV Battery Policy-Capacity Domain Constraints

- Created: 2026-05-26
- Source case: `04_projects/WZU2026_A_EV_Battery`
- Evidence: final optimized route, optimized formula version, final validity audit, final submission distillation.
- Status: domain reference seed, not a Skill rule.

## 1. Domain Essence

EV battery capacity decisions connect policy compliance, vehicle mass, energy consumption, range demand, cost, and technology-package assumptions.

The key domain separation is:

```text
regulatory certification energy consumption != user-scenario energy consumption
```

## 2. Core Variables

| Variable group | Meaning | Evidence boundary |
|---|---|---|
| policy threshold | GB or official standard energy-consumption limit | must cite the standard or source note |
| capacity | battery capacity decision or scenario value | may be optimized or scenario-based |
| vehicle mass | curb mass after battery and lightweighting coupling | depends on assumptions |
| energy consumption | certification or scenario energy consumption | cannot mix the two口径 |
| technology package | lightweighting or battery technology option | often scenario, not factual product data |

## 3. Modeling Implications

1. Separate policy compliance model from scenario performance model.
2. Mark missing engineering parameters as scenario parameters.
3. Use intervals and Pareto fronts when objectives conflict or parameters are incomplete.
4. Recommendations must cite both model outputs and source evidence.

## 4. Non-Transferable Parts

1. WZU2026 EV capacity values.
2. Specific GB clause calculations unless the target problem uses the same standard.
3. Technology-package names and cost assumptions.

## 5. Reusable Checks

| Check | Purpose |
|---|---|
| policy vs scenario separation | prevents regulatory claims from using scenario outputs |
| parameter status table | prevents scenario assumptions from becoming facts |
| Pareto and interval evidence | prevents fake single optimum |
| recommendation evidence chain | prevents policy advice unsupported by model output |
