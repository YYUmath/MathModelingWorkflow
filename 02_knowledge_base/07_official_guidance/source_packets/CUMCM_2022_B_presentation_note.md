# CUMCM 2022 B Presentation Note

## 1. Source

- Source case: `CUMCM_2022_B_case_study`
- Source paper: B030 official excellent paper
- Source guidance: `CUMCM_2022_B_official_guidance_note.md`

## 2. Reusable Presentation Features

| Feature | Why useful | Caution |
|---|---|---|
| Abstract states the model chain | B030 links localization, transmitter-count reasoning, circular adjustment, and cone extension. | Do not repeat the paper's broad "works well" claims without reproducible evidence. |
| Problem analysis separates Q1(1), Q1(2), Q1(3), Q2 | This helps the reader see how the primitive model grows into a scheme. | Q1(2) should be described as ambiguity resolution, not just adding one UAV. |
| Diagrams support geometry cases | Bearing-only problems benefit from clear relative-position diagrams. | Diagrams must show available angles, not hidden coordinates. |
| Adjustment table reports final positions | Tables make scheme results auditable. | A final table needs signal-selection and residual evidence. |
| Model evaluation admits limitation | B030 notes the adjustment model has restrictive assumptions. | Limitations should be tied to information constraints and formation structure. |

## 3. Official Guidance Presentation Warnings

The official guidance flags several presentation-related weaknesses:

1. using distance or coordinate information instead of direction angles;
2. giving only special-number localization rather than a general model;
3. using only data/process/results for Q1(3), without a model or strategy;
4. sharing direction-angle information among UAVs;
5. letting transmitting UAVs receive signals in the same round;
6. assuming coordinates directly in Q2.

These warnings should become review checks for any future bearing-only formation paper.

## 4. Reusable Abstract Pattern

For bearing-only formation problems, a strong abstract can follow:

```text
information constraint
-> geometric localization primitive
-> ambiguity or identity resolution
-> adjustment-round strategy
-> extension to another formation
-> validation evidence and residuals
```

Avoid writing the abstract as a list of formulas or subproblem labels. The reader should see how the information-constrained model chain answers the original problem.

## 5. Recommended Figures and Tables

| Artifact | Purpose | Required evidence |
|---|---|---|
| angle-observation diagram | Show what each receiver actually observes. | transmitter/receiver roles and angle labels. |
| ambiguity-resolution diagram | Explain Q1(2) symmetry and identity selection. | candidate transmitter positions and distinguishing angle relation. |
| adjustment-round table | Make the scheme auditable. | transmitters, receivers, observations, update variable, stopping rule. |
| residual table | Support final formation quality. | radius/equal-spacing/angle residuals. |
| overlay figure | Compare initial, adjusted, and ideal formations. | generated from reproducible code. |

## 6. What Should Not Be Generalized

- Do not reuse B030's exact wording.
- Do not copy B030's exact final coordinates or simulation accuracy.
- Do not present FY02/FY05/FY08 as a universal reference set.
- Do not use a coordinate plot as proof that the adjustment obeys bearing-only constraints.
