# CUMCM 2024 C Official Guidance Note

## 1. Source Verification

| Field | Value |
|---|---|
| guidance_id | `CUMCM_2024_C_official_guidance` |
| official guidance URLs | https://dxs.moe.gov.cn/zx/a/hd_sxjm_sxjmstjp_2024sxjmstjp/241127/1980958.shtml; https://dxs.moe.gov.cn/zx/a/hd_sxjm_sxjmstjp_2024sxjmstjp/241128/1981058.shtml |
| local OCR | `00_raw_papers/CUMCM_2024_C/official_guidance_han_ocr.txt`; `00_raw_papers/CUMCM_2024_C/official_guidance_tan_ocr.txt` |
| access date | 2026-05-17 |
| confidence | medium-high |

## 2. Main Official Lessons

### Problem Framing

The problem is a typical resource-allocation optimization problem. The core is not crop background description alone, but converting crop-land-season rules into decision variables, objective functions, and constraints.

The three questions form a progressive chain:

```text
deterministic parameters
-> uncertain independent parameters and risk
-> uncertain correlated parameters and crop relationships
```

### Deterministic Model

Han's lecture splits the deterministic problem into:

- grain crops on dry land, terraces, and slopes,
- vegetables and fungi on irrigated land and greenhouses.

It emphasizes area constraints, crop-type land restrictions, no continuous replanting, bean rotation, dispersed-planting/management constraints, and the two overproduction treatments.

### Uncertainty And Risk

The official guidance treats uncertainty in expected sales, yield, cost, and price as model inputs, and then evaluates risk. It suggests that the optimal plan under uncertainty should balance high income and low planting risk.

### Correlation And Crop Relationships

The official guidance introduces relations among expected sales, price, and cost, and crop-to-crop association matrices for substitutability or complementarity. It treats these as additional model relations to be added to the Problem 2 structure.

### Solver And Algorithm Guidance

Tan's lecture is particularly important for skill training:

- The instance can be modeled as mathematical programming, with decision variables as crop area by land/season/year.
- The objective and constraints can largely be converted into linear form.
- Heuristics and metaheuristics may be used, but cannot be applied blindly.
- If using a heuristic, the paper must describe implementation details and verify feasibility and approximate quality.
- Result checking is essential: land-type feasibility, area limits, no replanting, bean rotation, result-template consistency, and consistency among text, algorithm, and code.

## 3. Difference From C038 Excellent Paper

| Topic | Official guidance | C038 paper | Training boundary |
|---|---|---|---|
| Core solver | mathematical programming / MILP / solver-aware formulation is emphasized | DEGA heuristic is the main solver | DEGA is an author choice; future skills should not force heuristic first. |
| Soft management constraints | quantify and test management convenience such as crop count and minimum area | included as constraints such as area lower bound and dispersion | reusable, but exact thresholds are case-specific. |
| Uncertainty | model uncertainty and risk explicitly | CVaR objective and DEGA under uncertainty | CVaR is useful but not the only official route. |
| Correlation | add sales-price-cost and crop association relations to the base model | Spearman correlation and related constraints | correlation analysis should feed constraints, not just decorative heatmaps. |
| Verification | feasibility and result checks are emphasized | paper reports heatmaps/profit curves and appendix code | submitted result templates are not independently verified. |

## 4. Reusable Official Guidance

1. Convert land-crop-season-year decisions into explicit variables.
2. Separate hard constraints from soft management preferences.
3. Linearize min/max and crop-continuity rules when using mathematical programming.
4. Preserve the interface among production amount, normal sales amount, expected sales amount, and surplus amount.
5. Check official result templates as formal artifacts, not just paper tables.
6. Treat heuristics as acceptable only with detailed implementation and feasibility/approximation verification.

## 5. Do-Not-Generalize Notes

- Do not treat DEGA as the default solution method for all crop-planning problems.
- Do not treat correlation heatmaps as sufficient evidence unless they change model constraints or simulation logic.
- Do not report profit alone; feasibility and template compliance are equally important.
