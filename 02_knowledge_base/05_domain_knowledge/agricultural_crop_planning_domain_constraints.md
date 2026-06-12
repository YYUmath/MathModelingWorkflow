# Agricultural Crop-Planning Domain Constraints

- Created: 2026-05-26
- Source case: `CUMCM_2024_C_case_study`
- Evidence: CUMCM 2024 C official problem, official guidance, crop-planning cards, one-year LP/template-audit skeleton.
- Status: domain reference seed, not a Skill rule.

## 1. Domain Essence

Crop-planning problems combine land capacity, crop-season compatibility, rotation constraints, demand or expected sales, cost, price, surplus handling, and required result templates.

## 2. Core Constraint Families

| Constraint family | Meaning | Audit need |
|---|---|---|
| land capacity | plot area and crop allocation cannot exceed available land | area violation count |
| season compatibility | crop can only be planted in allowed seasons or greenhouse types | crop-season feasibility table |
| no-replanting | same crop or incompatible crop cannot repeat in forbidden intervals | rotation audit |
| bean rotation | legumes or specified crop classes must appear within a cycle | cycle coverage audit |
| production-sales relation | production may be below, equal to, or above expected sales | revenue variable audit |
| official template | result workbook must match required sheet/cell structure | template completion audit |

## 3. Modeling Implications

1. Keep production, normal sales, surplus, waste, and discounted sales as explicit variables.
2. Treat template generation as part of the model output, not a cosmetic export.
3. Audit hard constraints before writing profit conclusions.
4. Add uncertainty or correlation only after deterministic feasibility is closed.

## 4. Non-Transferable Parts

1. Specific CUMCM 2024 C crop names and land data.
2. Exact discount ratio unless stated by the target problem.
3. C038's algorithm choices and numerical results.

## 5. Reusable Checks

| Check | Purpose |
|---|---|
| toy revenue audit | tests production below/equal/above expected sales |
| full horizon rotation audit | catches hidden infeasibility |
| template export audit | ensures official artifacts are complete |
| uncertainty layer separation | avoids mixing Q1 deterministic and Q2/Q3 risk assumptions |
