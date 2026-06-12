---
card_id: CUMCM_2022_B_bearing_only_geometry_ambiguity_warning
source_case: CUMCM_2022_B_case_study
source_paper: B030 official excellent paper and official B guidance
evidence_source: CUMCM_2022_B_official_guidance_note; B030 OCR pages 12-16 and 17-23
knowledge_type: pitfall
task_tags: [passive_localization, ambiguity_resolution, model_audit]
model_tags: [bearing_only_geometry, symmetry_ambiguity]
data_tags: [angle_observation, uav_id, coordinate_table]
domain_tags: [uav_formation, passive_localization]
recommended_views: [model_validity_audit, model_interface_audit]
pipeline_position: audit_gate_before_localization_and_adjustment
input_type: proposed localization or adjustment route
output_type: misuse warnings and correction requirements
transferability: high
risk_of_blind_imitation: high
---

# Bearing-Only Geometry Ambiguity Warning

## 1. Source Position

- Source paper: B030 official excellent paper.
- Source case: `02_knowledge_base/01_case_studies/CUMCM_2022_B_case_study.md`.
- Evidence source: official B-problem guidance and B030 OCR.
- Corresponding subproblem: Q1(2), Q1(3), and Q2.
- Pipeline position: validity gate before localization and adjustment claims.

## 2. Core Reusable Experience

Bearing-only formation problems are vulnerable to attractive but invalid shortcuts. The official guidance specifically warns against using unavailable information, sharing receiver observations, and ignoring the transmitter/receiver role separation.

## 3. Applicable Conditions

Use this warning when:

- the problem says only angle or bearing information is available;
- transmitter identities may be unknown;
- UAVs or sensors have local-only observations;
- a solution adjusts positions from a given coordinate table.

## 4. Unsuitable Conditions

This warning is less relevant when full coordinates, distances, and communication links are explicitly available.

## 5. Input

- Proposed model or paper route.
- Stated observations and assumptions.
- Official information constraints.

## 6. Output

- List of invalid information uses.
- Required ambiguity-resolution step.
- Revised interface requirement.

## 7. Typical Failure Modes

| Failure mode | Why it is risky | Correction |
|---|---|---|
| Directly using receiver coordinates to adjust position | Coordinates may be given only to generate or verify angle information. | Convert coordinates into allowed angle observations or use them only for validation. |
| Treating an unknown transmitter as known | Symmetric formations can produce multiple candidate transmitters. | Add identity or ambiguity resolution before localization. |
| Sharing receiver angle observations globally | Official guidance says receiver observations are not shared. | Keep each update receiver-local unless communication is explicitly allowed. |
| Letting transmitters also receive in the same round | Official guidance says transmitting UAVs cannot simultaneously receive. | Define separate transmitter and receiver sets per round. |
| Reporting final coordinates without update rules | A coordinate table alone is not a model. | Provide signal selection, observed angles, update formula, and stopping criterion. |

## 8. Strengths

This pitfall card is a compact audit gate for any future bearing-only or passive-sensing formation problem.

## 9. Reusable Parts

- Information-availability checklist.
- Ambiguity-before-localization principle.
- Signal-role separation rule.

## 10. Non-Reusable Parts

- Specific B030 simulated examples.
- Official lecture diagrams as a universal proof.
- The specific 2022B formation numbers.

## 11. Transferability

High. Similar risks appear in passive localization, anonymous sensing, distributed robotics, and formation-control contest problems.

## 12. Risk of Blind Imitation

High. A model can look mathematical while violating the original information structure.

## 13. Recommended Views

- model validity audit
- model interface audit
- live competition route review

## 14. Suitable Previous and Next Modules

Previous modules:

- task graph classifier;
- domain or information-flow analysis.

Next modules:

- localization model design;
- adjustment scheme design;
- final validity audit.

## 15. Reproduction Suggestions

For every adjustment round, write:

```text
transmitters:
receivers:
available observations for each receiver:
state variable updated:
forbidden information not used:
```

If this table cannot be filled, the route is not ready.

## 16. Risks

- This audit may reject visually simple coordinate methods that seem efficient.
- In writing, the distinction between "used for validation" and "used by the UAV" must be explicit.
