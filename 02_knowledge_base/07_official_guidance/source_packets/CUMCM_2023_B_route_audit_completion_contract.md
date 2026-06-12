# CUMCM 2023 B Route Audit Completion Contract

- Created: 2026-05-26
- Source case: `02_knowledge_base/01_case_studies/CUMCM_2023_B_case_study.md`
- Related pipeline: `02_knowledge_base/03_pipeline_patterns/bathymetry_swath_partition_line_design_pipeline.md`
- Current maturity: `validated_reference`
- Target maturity after completion: `reusable_template_ready` candidate
- Boundary: this contract does not promote B477's algorithm or numerical route.

## 1. Completion Goal

Build a route-audit reproduction around geometry and official artifacts:

```text
official bathymetry workbook
-> coordinate/unit contract
-> swath-width formula test
-> route-coordinate generation
-> overlap/leakage audit on actual or interpolated grid
-> official result template export
-> artifact manifest
```

## 2. Required Inputs

| Input | Required status | Notes |
|---|---|---|
| official problem statement | readable | needed for unit and output requirements |
| `附件.xlsx` | readable | contains Q4 depth grid and coordinates |
| `result1.xlsx`, `result2.xlsx` | readable | official template schemas |
| B477 OCR paper | readable with limitations | used only for route-logic comparison |
| B477 submitted result files | unavailable | cannot verify body-template consistency |

## 3. Required Output Artifacts

| Artifact | Purpose |
|---|---|
| unit conversion table | nautical miles, meters, grid spacing, depth units |
| formula sanity test table | flat/symmetric or simple cases for swath width and overlap |
| route coordinate table | line endpoints or parametric coordinates |
| overlap/leakage audit report | leakage area ratio, overlap threshold length/area, unmeasured cells |
| raw/interpolated terrain comparison | shows whether route quality depends on surrogate fitting |
| template export report | confirms official `result1.xlsx` and `result2.xlsx` structure can be filled |
| artifact manifest | maps outputs to script and paper claim |

## 4. Minimum Command Contract

Future implementation should provide one reproducible entrypoint, for example:

```text
python run_all.py --case CUMCM_2023_B_swath_route_audit
```

The command should be allowed to use a conservative baseline route before any advanced optimizer. The baseline is important because the reusable lesson is route audit, not heuristic search.

## 5. Acceptance Checks

| Check | Pass condition |
|---|---|
| unit gate | every coordinate and depth unit is explicit |
| formula gate | simple-case swath computations match expected behavior |
| coordinate gate | Q3/Q4 plans output coordinates, not only plots |
| audit gate | overlap/leakage is computed on original or interpolated data |
| baseline gate | complex route is compared against a simple baseline |
| template gate | official workbook structure is not ignored |

## 6. Do Not Upgrade Yet

Even after this contract is completed, the route remains a template candidate until another geometry/coverage case confirms the same audit structure.

Forbidden:

1. modified moth-flame algorithm as default method;
2. B477 route length as reusable truth;
3. fitted-surface-only validation;
4. route plot without coordinate and audit tables.
