# CUMCM_2022_B Source Packet

## 1. Metadata

- Unit ID: `CUMCM_2022_B`
- Contest profile: `CUMCM`
- Workflow mode: `official_source_training`
- Contest: CUMCM / 高教社杯全国大学生数学建模竞赛
- Year: 2022
- Problem: B
- Problem title: 无人机遂行编队飞行中的纯方位无源定位
- Source status: official problem statement extracted; B030 paper and official B-problem guidance OCRed
- Created: 2026-05-25
- Last updated: 2026-05-25

## 2. Official Source Inventory

| Source type | Status | URL or local path | Access date | Notes |
|---|---|---|---|---|
| Official problem page | verified and cached | `https://dxs.moe.gov.cn/zx/a/hd_sxjm_sthb/220811/1792383.shtml`; `00_raw_papers/CUMCM_2022_B/problem_page.html` | 2026-05-25 | Official China University Student Online problem release page. |
| Official problem archive | downloaded and extracted | `https://univs-news-1256833609.file.myqcloud.com/48gDPNKqf63is/48cK7N%21Fs3X0s.rar`; `00_raw_papers/CUMCM_2022_B/2022_cumcm_problems.rar`; `00_raw_papers/CUMCM_2022_B/problem_archive/` | 2026-05-25 | Archive contains A/B/C/D/E problems and `format2022.doc`; B source is `B题.pdf`. |
| Official B problem statement | extracted | `00_raw_papers/CUMCM_2022_B/problem_archive/B题.pdf`; `00_raw_papers/CUMCM_2022_B/CUMCM_2022_B_problem_statement.txt` | 2026-05-25 | PDF text extracted in `paddleocr-local`; 2 pages, readable. |
| Official B attachments | not required or not found | `00_raw_papers/CUMCM_2022_B/problem_archive/` | 2026-05-25 | The official archive provides `B题.pdf`; no B-specific data attachment or result template was found. |
| Official excellent paper index | verified and cached | `https://dxs.moe.gov.cn/zx/hd/sxjm/sxjmlw/2022qgdxssxjmjslwzs/2022gjsbqgdxssxjmjslwzs.shtml`; `00_raw_papers/CUMCM_2022_B/excellent_paper_index.html` | 2026-05-25 | Official index lists B030 as a B-problem display paper. |
| Official excellent paper | official page verified; images downloaded and OCRed | `https://dxs.moe.gov.cn/zx/a/hd_sxjm_sxjmlw_2022qgdxssxjmjslwzs/221106/1820289.shtml`; `00_raw_papers/CUMCM_2022_B/B030_official_paper_images/`; `00_raw_papers/CUMCM_2022_B/B030_official_paper_ocr.txt` | 2026-05-25 | B030 selected according to the existing training queue; 42 official image pages OCRed with `paddleocr-local`. |
| Official post-contest guidance index | verified and cached | `https://dxs.moe.gov.cn/zx/hd/sxjm/sxjmstjp/2022sxjmstjp/2022gjsbqgdxssxjmjsstjp.shtml`; `00_raw_papers/CUMCM_2022_B/guidance_index.html` | 2026-05-25 | Official 2022 judging/commentary index. |
| Official B-problem guidance | official page verified; images downloaded and OCRed | `https://dxs.moe.gov.cn/zx/a/hd_sxjm_sxjmstjp_2022sxjmstjp/230404/1834980.shtml`; `00_raw_papers/CUMCM_2022_B/official_guidance_B_images/`; `00_raw_papers/CUMCM_2022_B/official_guidance_B_ocr.txt` | 2026-05-25 | Official CUMCM2022B lecture by Qiao Chen, Xi'an Jiaotong University; 52 image pages OCRed with `paddleocr-local`. |

## 3. Input Completeness Check

| Item | Status | Confidence | Notes |
|---|---|---|---|
| Official problem statement readable | complete | high | Official B-problem PDF text extracted cleanly. |
| Official attachments available | not applicable | medium-high | No B-specific attachment or result template was found in the official archive. |
| Official result templates exist | not applicable | medium-high | B problem asks for models and adjustment schemes, not submitted workbook templates. |
| Excellent paper text extractable | complete via OCR | medium-high | B030 is image-based; OCR is readable, but formulas, tables, and appendix code require caution. |
| Paper result files available | not verified | low | Official display page provides paper images; no separate submitted result files were found. |
| Code or supplementary materials exist | OCR appendix snippets only | low-medium | Appendix code is visible through OCR pages 27-42 but should not be treated as directly runnable source. |
| Official guidance available | complete via OCR | medium-high | B-problem guidance OCR is readable; dense formulas still require image checks when used. |

## 4. Training Outputs

| Output | Path | Status |
|---|---|---|
| Case study | `02_knowledge_base/01_case_studies/CUMCM_2022_B_case_study.md` | complete |
| Official guidance note | `02_knowledge_base/07_official_guidance/CUMCM_2022_B_official_guidance_note.md` | complete |
| Knowledge cards | `02_knowledge_base/02_knowledge_cards/` | complete: 5 cards |
| Modeling idea report | `02_knowledge_base/07_official_guidance/source_packets/CUMCM_2022_B_modeling_idea_report.md` | complete |
| Candidate pipeline | `02_knowledge_base/03_pipeline_patterns/bearing_only_formation_localization_adjustment_pipeline.md` | complete: candidate |
| Code reproduction report | `02_knowledge_base/07_official_guidance/source_packets/CUMCM_2022_B_reproduction_note.md` | complete |
| Presentation/writing pattern note | `02_knowledge_base/07_official_guidance/source_packets/CUMCM_2022_B_presentation_note.md` | complete |
| Skill evolution recommendation | `02_knowledge_base/07_official_guidance/source_packets/CUMCM_2022_B_skill_evolution.md` | complete |

## 5. Evidence Boundary

- What is official: problem statement, official problem archive, B030 official display page, and official B-problem guidance page.
- What is from the excellent paper author: B030's six-case sine-theorem localization model, enumeration and simulation choices, three-step circular adjustment scheme, cone-formation decomposition route, reported simulation accuracy, and appendix code.
- What is from official guidance: bearing-only reading constraints, two official localization model options, the conclusion that one additional unknown transmitter is sufficient in Q1(2), the standard-angle dynamic adjustment route for Q1(3), the six-sector/equilateral-triangle route for Q2, and common submission mistakes.
- What is inferred by this repository: reusable bearing-angle-to-position interface, formation-adjustment task chain, geometry ambiguity warning, candidate full-problem pipeline, and Skill evolution recommendation.
- What cannot be verified yet: B030's submitted support files, exact code fidelity, formula OCR correctness, and numerical reproduction of simulation tables.
- What should not update Skills yet: all 2022_B insights should remain case-level, card-level, reference-level, or candidate-pipeline-level until repeated evidence and human approval justify broader updates.

## 6. Routing Decision

Proceed to `case-study-analyzer`.

Required caution:

1. compare B030 against the official B-problem statement;
2. separate B030 author choices from official B-problem guidance;
3. do not treat OCR appendix code as runnable code;
4. do not claim support-material consistency without actual submitted files;
5. keep the full-problem pipeline as `candidate`;
6. preserve the official constraint that only local bearing-angle information is usable, receiver angle information is not shared, and transmitters cannot simultaneously receive.
