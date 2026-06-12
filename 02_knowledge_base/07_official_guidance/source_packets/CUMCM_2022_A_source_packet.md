# CUMCM_2022_A Source Packet

## 1. Metadata

- Unit ID: `CUMCM_2022_A`
- Contest profile: `CUMCM`
- Workflow mode: `official_source_training`
- Contest: CUMCM / 高教社杯全国大学生数学建模竞赛
- Year: 2022
- Problem: A
- Problem title: 波浪能最大输出功率设计
- Source status: official sources downloaded; problem statement extracted; A001 paper and official A-problem guidance OCRed
- Created: 2026-05-24
- Last updated: 2026-05-24

## 2. Official Source Inventory

| Source type | Status | URL or local path | Access date | Notes |
|---|---|---|---|---|
| Official problem page | verified and cached | `https://dxs.moe.gov.cn/zx/a/hd_sxjm_sthb/220811/1792383.shtml`; `00_raw_papers/CUMCM_2022_A/problem_page.html` | 2026-05-24 | Official China University Student Online problem release page. |
| Official problem archive | downloaded and extracted | `https://univs-news-1256833609.file.myqcloud.com/48gDPNKqf63is/48cK7N%21Fs3X0s.rar`; `00_raw_papers/CUMCM_2022_A/2022_cumcm_problems.rar`; `00_raw_papers/CUMCM_2022_A/problem_archive/` | 2026-05-24 | Archive contains A/B/C/D/E problems and `format2022.doc`. |
| Official A problem statement | extracted | `00_raw_papers/CUMCM_2022_A/problem_attachment_cn/A题.pdf`; `00_raw_papers/CUMCM_2022_A/CUMCM_2022_A_problem_statement.txt` | 2026-05-24 | PDF text extracted in `paddleocr-local` environment; 3 pages, readable. |
| Official A attachments | downloaded and extracted | `00_raw_papers/CUMCM_2022_A/problem_attachment_cn/附件1.gif`; `附件2.gif`; `附件3.xlsx`; `附件4.xlsx` | 2026-05-24 | Attachment files exist; workbook schema audit is pending because `paddleocr-local` does not include `openpyxl`. |
| Official result templates | downloaded and extracted | `00_raw_papers/CUMCM_2022_A/problem_attachment_cn/result1-1.xlsx`; `result1-2.xlsx`; `result3.xlsx` | 2026-05-24 | Required output templates for Problems 1 and 3 exist. |
| Official excellent paper index | verified and cached | `https://dxs.moe.gov.cn/zx/hd/sxjm/sxjmlw/2022qgdxssxjmjslwzs/2022gjsbqgdxssxjmjslwzs.shtml`; `00_raw_papers/CUMCM_2022_A/excellent_paper_index.html` | 2026-05-24 | Official index lists A001, A022, A171, and other A-problem papers. |
| Official excellent paper | official page verified; images downloaded and OCRed | `https://dxs.moe.gov.cn/zx/a/hd_sxjm_sxjmlw_2022qgdxssxjmjslwzs/221106/1820295.shtml`; `00_raw_papers/CUMCM_2022_A/A001_official_paper_images/`; `00_raw_papers/CUMCM_2022_A/A001_official_paper_ocr.txt` | 2026-05-24 | A001 selected according to the existing training queue; 37 official image pages OCRed with `paddleocr-local`. |
| Official post-contest guidance index | verified and cached | `https://dxs.moe.gov.cn/zx/hd/sxjm/sxjmstjp/2022sxjmstjp/2022gjsbqgdxssxjmjsstjp.shtml`; `00_raw_papers/CUMCM_2022_A/guidance_index.html` | 2026-05-24 | Official 2022 judging/commentary index. |
| Official A-problem guidance | official page verified; images downloaded and OCRed | `https://dxs.moe.gov.cn/zx/a/hd_sxjm_sxjmstjp_2022sxjmstjp/230404/1834975.shtml`; `00_raw_papers/CUMCM_2022_A/official_guidance_A_images/`; `00_raw_papers/CUMCM_2022_A/official_guidance_A_ocr.txt` | 2026-05-24 | Official guidance by Cai Zhijie, Fudan University; 12 image pages OCRed with `paddleocr-local`. |

## 3. Input Completeness Check

| Item | Status | Confidence | Notes |
|---|---|---|---|
| Official problem statement readable | complete | high | Official A-problem PDF text extracted cleanly. |
| Official attachments available | complete | high for existence, medium for schema | GIF and xlsx attachments exist; workbook schema audit remains pending. |
| Official result templates exist | complete | high for existence, medium for schema | `result1-1.xlsx`, `result1-2.xlsx`, and `result3.xlsx` exist. |
| Excellent paper text extractable | complete via OCR | medium-high | A001 is image-based; OCR is readable, but formulas, tables, and appendix code require caution. |
| Paper result files available | not verified | low | Official display page provides paper images; no separate submitted result files were found. |
| Paper appendix code available | OCR snippets only | low-medium | Appendix code is visible through OCR but should not be treated as directly runnable source. |
| Official guidance available | complete via OCR | medium-high | A-problem guidance OCR is readable; exact formulas still require image checks when used. |

## 4. Training Outputs

| Output | Path | Status |
|---|---|---|
| Case study | `02_knowledge_base/01_case_studies/CUMCM_2022_A_case_study.md` | complete |
| Official guidance note | `02_knowledge_base/07_official_guidance/CUMCM_2022_A_official_guidance_note.md` | complete |
| Knowledge cards | `02_knowledge_base/02_knowledge_cards/` | complete: 5 cards |
| Modeling idea report | `02_knowledge_base/07_official_guidance/source_packets/CUMCM_2022_A_modeling_idea_report.md` | complete |
| Candidate pipeline | `02_knowledge_base/03_pipeline_patterns/wave_energy_dynamic_response_power_optimization_pipeline.md` | complete: candidate |
| Code reproduction report | `02_knowledge_base/07_official_guidance/source_packets/CUMCM_2022_A_reproduction_note.md` | complete |
| Presentation/writing pattern note | `02_knowledge_base/07_official_guidance/source_packets/CUMCM_2022_A_presentation_note.md` | complete |
| Skill evolution recommendation | `02_knowledge_base/07_official_guidance/source_packets/CUMCM_2022_A_skill_evolution.md` | complete |

## 5. Evidence Boundary

- What is official: problem statement, official attachment archive, A001 official display page, and official A-problem guidance page.
- What is from the excellent paper author: A001 modeling choices, reported numerical values, appendix code, genetic algorithm search route, model tests, and paper narrative.
- What is from official guidance: wave-energy problem interpretation, recommended modeling focus, theoretical linear-damping analysis, and judging/commentary issues.
- What is inferred by this repository: reusable dynamic-response-to-power interface, result-template output contract, heuristic-search warning, validation card, candidate mechanism-to-optimization pipeline, and Skill evolution recommendation.
- What cannot be verified yet: A001 submitted `result*.xlsx` files, exact appendix-code fidelity, formula/table OCR correctness, and workbook schema details.
- What should not update Skills yet: all 2022_A insights must remain case-level, card-level, reference-level, or candidate-pipeline-level until repeated evidence and human approval justify broader updates.

## 6. Routing Decision

Proceed to `case-study-analyzer`.

Required caution:

1. compare A001 against the official A-problem statement;
2. separate A001 author choices from official A-problem guidance;
3. do not treat OCR appendix code as runnable code;
4. do not claim submitted workbook consistency without actual result files;
5. keep any full-problem pipeline as `candidate` unless supported by repeated cases.
