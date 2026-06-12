---
card_id: CUMCM_2022_B_bearing_angle_to_position_interface
source_case: CUMCM_2022_B_case_study
source_paper: B030 official excellent paper
evidence_source: official problem statement; CUMCM_2022_B_official_guidance_note; B030 OCR pages 5-16
knowledge_type: model_interface
task_tags: [geometric_modeling, passive_localization, information_constraint]
model_tags: [bearing_only_geometry, sine_theorem, circle_intersection]
data_tags: [angle_observation, transmitter_geometry, uav_id]
domain_tags: [uav_formation, passive_localization]
recommended_views: [model_interface_audit, geometry_modeling]
pipeline_position: bearing_observation_to_position
input_type: local direction-angle observations plus known transmitter positions or resolved transmitter identity
output_type: receiver position estimate or candidate position set
transferability: high
risk_of_blind_imitation: high
---

# Bearing Angle to Position Interface

## 1. Source Position

- Source paper: B030 official excellent paper.
- Source case: `02_knowledge_base/01_case_studies/CUMCM_2022_B_case_study.md`.
- Evidence source: official B-problem statement, official B-problem guidance, and B030 OCR.
- Corresponding subproblem: Q1(1) and Q1(2).
- Pipeline position: observed bearing-angle relations feed passive localization.

## 2. Core Reusable Experience

In bearing-only passive localization, the model interface must be stated as:

```text
receiver-local angle observations
+ known transmitter geometry or resolved transmitter identity
-> receiver position or ambiguity set
```

The interface is valid only when the receiver is allowed to observe those angles and the transmitting UAVs are not simultaneously treated as receivers.

## 3. Applicable Conditions

- A receiver observes angles between lines to pairs of transmitters.
- At least part of the transmitter geometry is known or can be inferred.
- The formation has exploitable geometric structure such as a circle, equal spacing, or symmetric sectors.
- The solution needs a traceable bridge from sensed angles to position.

## 4. Unsuitable Conditions

- The model uses actual receiver coordinates as if they were observed.
- The route relies on distance measurements when only angles are allowed.
- Different receivers' angle observations are pooled without an allowed communication mechanism.
- Transmitter identity is unknown but ambiguity is ignored.

## 5. Input

- Receiver's local direction-angle observations.
- Known transmitter IDs and positions, or an ambiguity-resolution result for unknown IDs.
- Formation geometry assumptions.

## 6. Output

- Receiver coordinate estimate.
- Candidate coordinate set when ambiguity remains.
- Error or feasibility indicator when validation is performed.

## 7. Method or Model Framework

Possible geometric routes include:

```text
angle observation
-> circle or triangle relation
-> bearing-only equation
-> position solution
-> ambiguity check
```

Official guidance explicitly presents both polar circle-intersection and sine-theorem routes; B030 mainly follows a sine-theorem and case-classification route.

## 8. Strengths

This interface prevents decorative modeling: later adjustment or optimization steps must consume a position or candidate set generated from allowed angle information.

## 9. Reusable Parts

- The explicit input/output contract.
- The requirement to separate known transmitter geometry from unknown transmitter identity.
- The use of geometric invariants before numerical iteration.

## 10. Non-Reusable Parts

- B030's exact six formula cases without image verification.
- B030's reported simulation tables.
- B030's appendix code.

## 11. Transferability

High. The interface applies to bearing-only localization, anonymous-beacon geometry, and formation-sensing problems.

## 12. Risk of Blind Imitation

High. The same-looking formula can become invalid if it quietly uses forbidden coordinate, distance, or shared receiver information.

## 13. Recommended Views

- model interface audit
- geometric modeling
- information-constraint audit

## 14. Suitable Previous and Next Modules

Previous modules:

- problem reading and information-availability audit;
- formation geometry analysis;
- transmitter identity resolution.

Next modules:

- iterative adjustment scheme;
- feasibility simulation;
- conclusion support table.

## 15. Reproduction Suggestions

Create a small synthetic circular formation and verify that angle observations generated from known points recover the receiver position. Then perturb angles and check whether ambiguity or instability appears.

## 16. Risks

- Mathematical risk: symmetric cases can produce multiple candidate positions.
- Data risk: angle units and orientation conventions can be mixed.
- Evidence risk: OCR formulas may be misread.
- Writing risk: claiming "localization completed" without stating available observations.
