# CUMCM 2022 A Official Guidance Note

## 1. Source Metadata

| Item | Value |
|---|---|
| Contest | CUMCM / 高教社杯全国大学生数学建模竞赛 |
| Year | 2022 |
| Problem | A |
| Title | 波浪能最大输出功率设计 |
| Source type | Official post-contest guidance / problem commentary |
| Source organization | 中国大学生在线 / 全国大学生数学建模竞赛相关官方展示页 |
| Source URL | `https://dxs.moe.gov.cn/zx/a/hd_sxjm_sxjmstjp_2022sxjmstjp/230404/1834975.shtml` |
| Local OCR | `00_raw_papers/CUMCM_2022_A/official_guidance_A_ocr.txt` |
| Access date | 2026-05-24 |
| OCR pages | 12 |
| Confidence | medium-high for route and warnings; medium for exact formulas |

## 2. Officially Emphasized Problem Essence

The A problem is a mechanism-modeling and parameter-optimization task for a wave-energy device.

The central chain is:

```text
wave excitation and hydrodynamic forces
-> floater and oscillator dynamic equations
-> numerical or analytical solution of motion
-> PTO damping power expression
-> damping-parameter optimization
-> required workbook outputs and selected reported values
```

The modeling object is not merely curve fitting or black-box search. The solution should first establish physically meaningful motion equations, then optimize damping parameters based on the resulting power expression.

## 3. Transferable Official Guidance

| Topic | Official guidance extracted | Transferable lesson |
|---|---|---|
| Heave model | Define relative displacement variables for floater and oscillator, then establish the coupled heave motion equations. | For mechanism problems, start from variables, forces, and initial conditions before choosing algorithms. |
| Linear damping | Convert the second-order equations into first-order ODEs; for linear damping, theoretical analysis and even closed-form steady-state treatment are possible. | Do not default to heuristic optimization when an analytical or semi-analytical route exists. |
| Nonlinear damping | Modify the damping term using relative velocity and the power exponent. | Nonlinear parameter models should preserve the physical meaning of the original force law. |
| Average power | Define PTO average output power over a stable interval or period. | Optimization objective must be derived from model outputs, not asserted separately. |
| Heave-pitch model | The guidance presents both Newton-law and generalized-coordinate/Lagrange-style modeling routes. | Multi-degree-of-freedom dynamics need coordinate definitions, constraints, inertia terms, and coupling terms. |
| Result delivery | Required workbook outputs and specified paper-time values matter. | Artifact templates are part of the problem, not optional presentation details. |

## 4. Official Review Problems

The guidance explicitly lists common review issues:

1. incomplete models;
2. unclear calculation methods;
3. incomplete calculation results;
4. poor presentation of results;
5. missing result files or incorrect file format;
6. lack of result analysis;
7. lack of theoretical analysis;
8. no concrete optimization model;
9. many errors in the heave-pitch setting.

## 5. Implications for Case Study and Skills

Use this guidance to check whether an excellent paper:

1. establishes dynamic equations before optimization;
2. gives an explicit average-power objective;
3. handles linear and nonlinear damping separately;
4. treats heave and heave-pitch cases as different model structures;
5. provides required workbook outputs or at least reports the required values;
6. analyzes results rather than only listing numbers;
7. avoids using genetic algorithms or other search methods without a concrete objective and verification.

## 6. What Should Not Be Generalized

- Do not infer that a genetic algorithm is required; the guidance includes theoretical analysis and exact linear-damping ideas.
- Do not treat OCR formulas as exact without image checks.
- Do not treat any excellent paper's reported power values as official benchmarks unless reproduced or artifact-verified.
- Do not update Skill main instructions from this guidance alone; use it first as a source-specific reference and case-study evidence.
