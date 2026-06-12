# Bathymetry Swath Partition Line Design Pipeline

| Field | Value |
|---|---|
| pattern_id | `bathymetry_swath_partition_line_design_pipeline` |
| source_case | `02_knowledge_base/01_case_studies/CUMCM_2023_B_case_study.md` |
| source_material | CUMCM 2023 B official problem, B477 official excellent paper, official guidance |
| maturity | validated_reference |
| evidence_count | 1 |
| validation_evidence | `06_outputs/mock_judging_2023b_2024bc_second_pass.md` |
| transferability | medium-high |
| risk_of_blind_imitation | medium-high |

## Applicable Problem Features

- Coverage width depends on local depth, slope, direction, or a similar geometric state.
- The final decision is a set of lines, paths, scan strips, inspection tracks, or swaths.
- The objective combines coverage completeness, route length, and overlap/redundancy.
- The terrain or field is represented by a grid, surface, contour map, or sampled measurements.

## Pipeline

```text
problem geometry and units
-> define swath width and overlap consistently
-> derive 2D/3D coverage formulas
-> choose and justify route direction on simple geometry
-> partition complex surface by contour or slope behavior
-> fit local planes or local low-complexity surfaces
-> generate measuring lines in each subregion
-> audit actual leakage and excessive overlap on grid/interpolated data
-> report route length, leakage ratio, and over-threshold overlap length
```

## Stage Mapping

| Stage | Input | Output | Audit focus |
|---|---|---|---|
| Geometry definition | opening angle, depth, slope, line direction | swath width and overlap formula | no inconsistent overlap definition |
| Simple route design | plane slope and area boundary | parallel line coordinates and spacing | direction proof and boundary coverage |
| Surface partition | depth grid and contours | subregions with similar contour direction | no overlarge mixed-terrain region |
| Local fitting | subregion grid points | local plane coefficients and normal direction | fitting error and line-direction justification |
| Route audit | line coordinates and depth grid/interpolator | total length, leakage, over-20% overlap | actual-data check, not only fitted-plane check |

## Blind-Imitation Risks

- Treating "use heuristic search" as the reusable pattern. The reusable pattern is geometry-to-route-to-audit.
- Planning curved or nonparallel lines without redefining overlap rate.
- Using a fitted plane to generate lines but never checking actual overlap on the original grid.
- Reporting only route plots without coordinates and metric tables.

## Maturity Note

This pattern is a validated reference, not a stable pipeline.

Validation evidence:

1. one official-source case study: `CUMCM_2023_B_case_study`;
2. one second-pass mock-judging review: `06_outputs/mock_judging_2023b_2024bc_second_pass.md`.

This supports using the pattern as a reviewed route reference with caveats. It does not support promotion to `reusable_template`, `stable_pipeline`, or `SKILL.md` rule until a runnable swath-formula, route-coordinate, overlap/leakage-audit, and template-export workflow exists.
