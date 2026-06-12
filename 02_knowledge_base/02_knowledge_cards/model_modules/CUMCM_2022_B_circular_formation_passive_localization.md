---
card_id: CUMCM_2022_B_circular_formation_passive_localization
source_case: CUMCM_2022_B_case_study
source_paper: B030 official excellent paper
evidence_source: official problem statement; CUMCM_2022_B_official_guidance_note; B030 OCR pages 5-16
knowledge_type: model_module
task_tags: [geometric_modeling, passive_localization, circular_formation]
model_tags: [bearing_only_geometry, sine_theorem, circle_intersection, enumeration]
data_tags: [angle_observation, polar_coordinate, uav_number]
domain_tags: [uav_formation, passive_localization]
recommended_views: [mechanism_modeling, geometry_modeling]
pipeline_position: localization_primitive
input_type: circular formation geometry and bearing-angle observations
output_type: localized receiver position or feasibility result
transferability: medium-high
risk_of_blind_imitation: high
---

# Circular Formation Passive Localization Module

## 1. Source Position

- Source paper: B030 official excellent paper.
- Source case: `02_knowledge_base/01_case_studies/CUMCM_2022_B_case_study.md`.
- Evidence source: official B-problem statement, official B-problem guidance, B030 OCR.
- Corresponding subproblem: Q1(1).
- Pipeline position: base localization primitive used by later transmitter-count and adjustment tasks.

## 2. Core Reusable Experience

For a circular formation with a center UAV and known accurate transmitters, passive localization can be modeled through circle/triangle geometry. The model should first fix the coordinate convention and relative angular order, then solve for the receiver position from bearing-angle observations.

## 3. Applicable Conditions

- One transmitter is at the circle center or another stable reference point.
- Other transmitters have known IDs and accurate positions.
- The receiver has local angle observations to transmitter pairs.
- The formation geometry is known, usually a circle or regular polygon.

## 4. Unsuitable Conditions

- Transmitter positions are also deviated but treated as accurate.
- The receiver does not know enough identity or relative-order information.
- Angle observations are too noisy for unique localization and no ambiguity handling is provided.
- The problem is a dynamic control problem without a static geometric snapshot.

## 5. Input

- Transmitter IDs and polar or Cartesian coordinates.
- Receiver-local angle observations.
- Formation radius or relative spacing.
- Geometry convention for clockwise/counterclockwise angle order.

## 6. Output

- Receiver coordinate or candidate coordinate set.
- Optional localization error under synthetic validation.

## 7. Method or Model Framework

```text
define polar coordinate system
-> identify transmitter and receiver relative order
-> write circle-intersection or sine-theorem relation
-> solve candidate coordinates
-> filter by identity/order/geometry constraints
-> validate with generated or known geometry
```

## 8. Strengths

The module is interpretable and close to the official problem's geometric essence. It can be presented with diagrams and small validation examples.

## 9. Reusable Parts

- Coordinate-system setup.
- Relative-order case handling.
- Formula-to-position computation.
- Synthetic validation from known formation geometry.

## 10. Non-Reusable Parts

- B030's exact enumeration settings and step size.
- Paper-specific simulation sample count.
- OCR appendix code.
- Radius-98 adjustment target from Q1(3).

## 11. Transferability

Medium-high. The module transfers to circular or near-circular bearing-only localization tasks, but not automatically to arbitrary formations.

## 12. Risk of Blind Imitation

High. A circular localization formula can be visually persuasive while silently violating transmitter accuracy, identity, or angle-availability assumptions.

## 13. Recommended Views

- geometric modeling
- model feasibility testing
- model interface audit

## 14. Suitable Previous and Next Modules

Previous modules:

- task graph classifier;
- domain or geometry analysis;
- information-availability audit.

Next modules:

- unknown transmitter ambiguity resolution;
- adjustment-round design;
- visualization of geometry and residuals.

## 15. Reproduction Suggestions

Implement a clean synthetic test before using a paper formula:

1. generate a regular circular formation;
2. choose known transmitters and a receiver;
3. compute angle observations from coordinates;
4. recover the receiver position from the localization module;
5. perturb angle observations and report stability.

## 16. Risks

- Multiple intersections or symmetric solutions can occur.
- Angle wrapping and degree/radian conversion errors are common.
- A formula may work only for one angular order case.
- Validation against generated coordinates does not prove performance on real sensor noise.
