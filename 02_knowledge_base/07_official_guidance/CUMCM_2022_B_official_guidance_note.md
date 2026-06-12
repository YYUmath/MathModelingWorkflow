# CUMCM 2022 B Official Guidance Note

## 1. Source Metadata

| Field | Value |
|---|---|
| Source title | 2022 全国大学生数学建模竞赛 B 题讲评：无人机遂行编队飞行中的纯方位无源定位 |
| Source organization | China University Student Online / CUMCM official release channel |
| Lecturer | Qiao Chen, Xi'an Jiaotong University |
| URL | `https://dxs.moe.gov.cn/zx/a/hd_sxjm_sxjmstjp_2022sxjmstjp/230404/1834980.shtml` |
| Local OCR | `00_raw_papers/CUMCM_2022_B/official_guidance_B_ocr.txt` |
| Access date | 2026-05-25 |
| Source type | official post-contest guidance / judging commentary |
| Confidence | medium-high; formulas and diagram labels are OCR-noisy but section-level guidance is readable |

## 2. Official Problem Reading Constraints

The guidance makes three constraints especially important:

1. Models must use direction-angle information only.
2. UAVs cannot share the direction-angle information received by different receivers.
3. A UAV transmitting a signal cannot receive signals at the same time.

These constraints are a final gate for any proposed adjustment strategy. A route that computes from the given coordinates directly, shares angle observations globally, or lets transmitting UAVs receive in the same adjustment round should be treated as invalid or at least problem-misaligned.

## 3. Official Modeling Ideas

| Subproblem | Official guidance | Transferable lesson |
|---|---|---|
| Q1(1) known accurate transmitters | With FY00 and two known accurate circle UAVs transmitting, the receiver can be accurately localized. The lecture presents both a polar circle-intersection model and a sine-theorem model. | For bearing-only geometry, derive a position interface from angle observations before using simulation or iteration. |
| Q1(2) unknown additional transmitter | Besides FY00 and FY01, one additional unknown-numbered transmitter can be sufficient. The key is using angle relations to identify the transmitter ambiguity and then reuse the Q1(1) localization model. | The problem is not just "how many signals"; it is an ambiguity-resolution problem under symmetry. |
| Q1(3) circular formation adjustment | The guidance gives a dynamic adjustment route based on standard angle information; FY00 plus two circle UAVs can support iterative updates until the nine circle UAVs are evenly distributed on a circle. | Adjustment strategies must be expressed as angle-information-driven updates, not direct coordinate correction from the table. |
| Q2 cone or general formation | The guidance uses the cone formation's geometric structure, especially six-sector circles and ideal equilateral triangles, to design iterative adjustment. | General formations should be reduced through their own geometric invariants, not mechanically copied from the circular case. |

## 4. Judging and Common Mistakes

| Issue | Official guidance signal | Risk for training |
|---|---|---|
| Using distance or coordinate information directly | Q1(1) commentary says some teams built models from distance information or only special-number cases. | Any solution must show how coordinates are used only to generate or verify bearing-angle relationships, not as forbidden adjustment input. |
| Misreading Q1(2) | The commentary says correct understanding of "transmitter position has no deviation" is key, and directly applying Q1 without resolving unknown transmitter identity can lead to wrong results. | Knowledge cards should preserve the identity/ambiguity layer before localization. |
| Q1(3) without a model | Some submissions used only the given data, process, and result, with no model or strategy. | Adjustment plans need explicit update rules and signal selection contracts. |
| Sharing receiver information | The commentary flags sharing direction-angle information among UAVs as a violation. | Model-interface audits must include information-availability checks, not only numeric input/output checks. |
| Q2 direct coordinate assumption | Some teams assumed coordinates or ignored non-sharing constraints in cone-formation modeling. | General-formation extensions require a fresh domain/geometric analysis. |

## 5. Official Guidance vs B030 Paper

| Point | Official guidance | B030 paper | Alignment |
|---|---|---|---|
| Q1(1) localization | Circle-intersection and sine-theorem routes are both acceptable. | Uses sine theorem and case classification, with enumeration over relative positions. | broadly aligned |
| Q1(2) minimum extra transmitter | One additional transmitter is sufficient; its number need not be known in advance if ambiguity is resolved from angles. | Claims one additional transmitter is sufficient, but assumes the receiver knows its own number and uses simulation to validate. | aligned with an author-specific assumption |
| Q1(3) adjustment | Standard-angle dynamic adjustment; FY00 plus two circle UAVs can support circular adjustment. | Uses FY02/FY05/FY08 as reference, adjusts angle then radius, and outputs a radius near 98 m. | partially aligned; B030's reference-circle choice is author-specific |
| Q2 cone formation | Use six-sector/equilateral-triangle structure and iterative adjustment. | Converts cone formation into circular groups around FY05 and handles FY11/FY15 separately. | partially aligned; B030 grouping is one possible route |

## 6. Reusable Lessons

1. In bearing-only problems, the first reusable interface is not "coordinate in, coordinate out"; it is "available angle observations plus known transmitter geometry -> receiver position or ambiguity set".
2. If transmitter identity is unknown, solve the symmetry/ambiguity problem before applying a localization formula.
3. For adjustment schemes, each round needs a signal-selection contract: who transmits, who receives, what angle observation each receiver may use, and what state variable is updated.
4. General-formation extensions should use structural invariants such as equal spacing, equilateral triangles, or circular subgroups.
5. Official reading constraints should be added to model-interface audits for this family of problems.

## 7. What Should Not Be Generalized

1. Do not generalize B030's radius-98 target circle as a universal solution; the official problem only requires final uniform distribution on some circle.
2. Do not generalize "FY02/FY05/FY08 must be references"; it is a case choice based on the initial table.
3. Do not treat B030's simulation accuracy claims as reproduced evidence.
4. Do not update `SKILL.md` from this single case.
