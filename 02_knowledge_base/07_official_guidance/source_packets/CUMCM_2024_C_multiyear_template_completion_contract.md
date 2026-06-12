# CUMCM 2024 C Multi-Year Template Completion Contract

- Created: 2026-05-26
- Source case: `02_knowledge_base/01_case_studies/CUMCM_2024_C_case_study.md`
- Related pipeline: `02_knowledge_base/03_pipeline_patterns/multi_year_crop_planning_uncertainty_pipeline.md`
- Current maturity: `validated_reference`
- Target maturity after completion: `reusable_template_ready` candidate
- Boundary: this contract does not reproduce C038's DEGA route.

## 1. Completion Goal

Extend the one-year LP/template-audit skeleton into a complete auditable workflow:

```text
official workbooks
-> normalized land/crop/statistics tables
-> deterministic 2024-2030 model
-> no-replanting and bean-rotation audit
-> waste and discount surplus templates
-> uncertainty and correlation/substitution extensions
-> official workbook exports and artifact manifest
```

## 2. Required Inputs

| Input | Required status | Notes |
|---|---|---|
| official problem statement | readable | source of task requirements |
| `附件1.xlsx`, `附件2.xlsx` | readable | land, crop, sales, price, cost, yield information |
| `result1_1.xlsx`, `result1_2.xlsx`, `result2.xlsx` | readable | output artifact schemas |
| C038 OCR paper | readable with limitations | route comparison only |
| C038 submitted workbooks/code | unavailable | no exact reproduction claim |

## 3. Required Output Artifacts

| Artifact | Purpose |
|---|---|
| normalized data dictionary | records land, crop, season, year, yield, cost, price, expected sales |
| deterministic multi-year solution tables | covers 2024-2030 and both surplus policies |
| rotation audit | no continuous same-crop planting by plot/season/year |
| bean-rotation audit | required bean coverage windows |
| production-sales reconciliation | production, normal sales, surplus, waste/discount revenue |
| Q2 uncertainty scenario table | parameter changes and resulting decisions |
| Q3 correlation/substitution table | relation assumptions and effects |
| official workbook export report | confirms required sheets/cells are filled |
| artifact manifest | maps generated outputs to code and paper claims |

## 4. Minimum Command Contract

Future implementation should provide one entrypoint, for example:

```text
python run_all.py --case CUMCM_2024_C_crop_multiyear_template
```

If implemented as separate scripts, `run_all.py` or an equivalent manifest must list the exact execution order and intermediate files.

## 5. Acceptance Checks

| Check | Pass condition |
|---|---|
| land capacity | no land-year-season area exceeds available area |
| suitability | all positive planting choices are crop-land-season feasible |
| no replanting | forbidden consecutive planting is counted and equals zero |
| bean rotation | each required cycle satisfies the bean constraint |
| revenue reconciliation | production, normal sales, surplus, waste/discount revenue balance |
| template coverage | required official workbook cells are filled or explicitly marked not required |
| uncertainty separation | Q2/Q3 assumptions are not mixed into Q1 deterministic results |

## 6. Do Not Upgrade Yet

Even after completion, this is not automatically a stable pipeline. It needs comparison with at least one more official template-output optimization problem or one full project reproduction.

Forbidden:

1. DEGA/GA as default crop-planning solver;
2. CVaR as mandatory risk method;
3. correlation heatmaps without model integration;
4. official-template export treated as optional decoration.
