# CUMCM 2023 B Official Guidance Note

Source: official post-contest lecture page, "2023全国大学生数学建模竞赛B题讲评：多波束测线问题", 北京工业大学 薛毅, accessed 2026-05-18.

## Official Guidance Summary

1. Problem 1 is a two-dimensional slope-geometry model. The coverage width should be derived with trigonometric geometry, and the overlap rate on a sloped seabed must be defined consistently for adjacent swaths.
2. Problem 2 extends Problem 1 to a three-dimensional plane. Two angles matter: one angle controls depth change along the route, and another controls coverage width. The lecture notes that point-normal geometry is the simplest way to derive these relations.
3. Problem 3 should justify the measuring-line direction. A common route is parallel lines in the direction of contour lines, or perpendicular to the horizontal projection of the plane normal. Merely stating "34 lines / 68 nautical miles" without coordinates or computation is insufficient.
4. Problem 4 can be approached by approximating the bathymetric surface with local planes, then applying the Problem 3 method inside each subregion. A single plane for the whole region is too crude.
5. Subregion design should make contours as parallel as possible. If a subregion cannot satisfy this, its area should be made smaller to reduce approximation error.
6. Actual overlap rates should be checked on the real or interpolated bathymetry grid, not only on the fitted plane. The guidance explicitly emphasizes avoiding missed coverage.
7. Curved measuring lines are possible, but they require a clear overlap definition for two curved lines, a design principle, and a solvable model. They should not be introduced as decoration.
8. The lecture warns against unofficial online answers and stresses that there is no single "standard answer".

## Transferable Guidance

| Guidance point | Transferable rule | Target workflow area |
|---|---|---|
| Slope swath geometry | Derive coverage width and overlap from geometry before optimization. | `mechanism-modeling-expert`; `modeling-idea-analyzer` |
| 3D angle formulas | Keep depth-change angle and coverage-width angle separate. | `model-interface-auditor` |
| Line direction | Explain or prove why the chosen line direction is suitable. | `optimization-modeling-expert` |
| Partition-plane fitting | For complex surfaces, partition by contour behavior, fit local planes, then plan lines. | `pipeline-pattern-matcher`; `data_processing` |
| Actual overlap audit | Recalculate overlap, leakage, and over-20% segments on actual/interpolated data. | `model-validity-auditor`; `model-feasibility-tester` |
| Curved line caution | Curved routes require their own overlap definition and solvability proof. | `modeling-idea-analyzer`; `model-interface-auditor` |

## Do Not Overgeneralize

- Do not treat a black-box heuristic as the official preferred route. The official lecture emphasizes geometry, local plane fitting, direction reasoning, and actual overlap checking.
- Do not use a fixed north-south or east-west direction unless it is justified by the local plane normal or contour direction.
- Do not claim optimality if concrete measuring-line coordinates, spacing computation, and overlap/leakage checks are missing.
- Do not use paper body figures alone as artifact proof; submitted result files from B477 are not available.
