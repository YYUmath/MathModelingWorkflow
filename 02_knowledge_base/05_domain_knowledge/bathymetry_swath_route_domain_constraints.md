# Bathymetry Swath Route Domain Constraints

- Created: 2026-05-26
- Source case: `CUMCM_2023_B_case_study`
- Evidence: bathymetry swath pipeline, route-overlap cards, official guidance note.
- Status: domain reference seed, not a Skill rule.

## 1. Domain Essence

Bathymetry swath problems connect seafloor geometry, sonar coverage width, overlap rate, route planning, and leakage/overlap audit.

## 2. Core Variables

| Variable | Meaning | Modeling risk |
|---|---|---|
| depth | local bathymetry at a route point or grid cell | fitted surface may hide local errors |
| slope | local terrain angle or gradient | route spacing depends on local geometry |
| swath width | measurable coverage width | changes with depth and slope |
| overlap rate | overlap between adjacent lines | must be defined before route optimization |
| route coordinates | planned survey line positions | route must be auditable on original or interpolated terrain |

## 3. Modeling Implications

1. Define overlap formula and coordinate system before route optimization.
2. Pair route design with actual overlap/leakage audit.
3. Avoid using only a fitted surrogate when official data or original grid can be audited.
4. Treat nonparallel or curved routes as higher-risk unless their audit is stronger than the baseline.

## 4. Non-Transferable Parts

1. B477 numerical route length.
2. Modified moth-flame algorithm settings.
3. Random-forest preprocessing choices.

## 5. Reusable Checks

| Check | Purpose |
|---|---|
| coordinate contract | prevents route equations from detaching from terrain data |
| overlap/leakage audit | verifies the route instead of trusting optimization output |
| baseline comparison | tests whether complex routes improve on parallel or partitioned lines |
| original-data audit | prevents surrogate-only validation |
