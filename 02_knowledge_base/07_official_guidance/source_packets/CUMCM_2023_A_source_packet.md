# CUMCM_2023_A Source Packet

## 1. Metadata

- Unit ID: `CUMCM_2023_A`
- Contest: CUMCM / HEP Cup National Undergraduate Mathematical Modeling Contest
- Year: 2023
- Problem: A
- Source status: official sources downloaded and OCR/text extracted
- Created: 2026-05-17
- Last updated: 2026-05-18

## 2. Official Source Inventory

| Source type | Status | URL or local path | Access date | Notes |
|---|---|---|---|---|
| Official problem page | verified | https://dxs.moe.gov.cn/zx/a/hd_sxjm_sthb/230523/1840580.shtml | 2026-05-17 | Official China University Student Online problem release page. |
| Official problem archive | downloaded and extracted | https://univs-news-1256833609.file.myqcloud.com/52Kw7CxOBXSKw/2%40Q%40dFHtlmYSo.rar; `00_raw_papers/CUMCM_2023_A/2023_cumcm_problems.rar` | 2026-05-17 | Contains A/B/C/D/E and format document. |
| Official A problem statement | extracted | `00_raw_papers/CUMCM_2023_A/problem_attachment_cn/A题.pdf`; `00_raw_papers/CUMCM_2023_A/CUMCM_2023_A_problem_statement.txt` | 2026-05-17 | PDF text extracted with `paddleocr-local` environment. |
| Official attachments | extracted | `00_raw_papers/CUMCM_2023_A/problem_attachment_cn/附件.xlsx` | 2026-05-17 | Given heliostat positions for Problem 1. |
| Official result templates | extracted | `00_raw_papers/CUMCM_2023_A/problem_attachment_cn/result2.xlsx`; `result3.xlsx` | 2026-05-17 | Required output templates for Problems 2 and 3. |
| Official excellent paper | official page verified; images downloaded and OCRed | https://dxs.moe.gov.cn/zx/a/hd_sxjm_sxjmlw_2023qgdxssxjmjslwzs_2023atlw/231104/1865112.shtml; `00_raw_papers/CUMCM_2023_A/A0165_official_paper_ocr.txt` | 2026-05-17 | A0165 official display paper; 45 image pages OCRed. |
| Official post-contest guidance | official page verified; images downloaded and OCRed | https://dxs.moe.gov.cn/zx/a/hd_sxjm_sxjmstjp_2023sxjmstjp/231128/1867695.shtml; `00_raw_papers/CUMCM_2023_A/official_guidance_wu_ocr.txt` | 2026-05-17 | Wu Mengda official A-problem lecture; 44 page images OCRed. |

## 3. Input Completeness Check

| Item | Status | Confidence | Notes |
|---|---|---|---|
| Official problem statement readable | yes | high | PDF text extracted. |
| Official attachment readable | present, not deeply parsed yet | medium-high | `附件.xlsx` exists; workbook schema audit is deferred. |
| Official result templates exist | yes | high | `result2.xlsx` and `result3.xlsx` are present. |
| Excellent paper text extractable | yes, via OCR | medium-high | 45 official page images OCRed; formulas and code have OCR noise. |
| Excellent paper result files available | no | low | Official display page provides images only. |
| Excellent paper appendix code available | OCR snippets only | low-medium | Not reliable as original runnable source. |
| Official guidance available | yes | medium-high | 44 official lecture pages OCRed. |

## 4. Training Outputs

| Output | Path | Status |
|---|---|---|
| Case study | `02_knowledge_base/01_case_studies/CUMCM_2023_A_case_study.md` | completed |
| Official guidance note | `02_knowledge_base/07_official_guidance/CUMCM_2023_A_official_guidance_note.md` | completed |
| Knowledge cards | `02_knowledge_base/02_knowledge_cards/` | completed |
| Modeling idea report | `02_knowledge_base/07_official_guidance/source_packets/CUMCM_2023_A_modeling_idea_report.md` | completed |
| Candidate pipeline | `02_knowledge_base/03_pipeline_patterns/optical_efficiency_structured_search_pipeline.md` | completed |
| Code reproduction report | `02_knowledge_base/07_official_guidance/source_packets/CUMCM_2023_A_reproduction_note.md` | completed |
| Presentation/writing note | `02_knowledge_base/07_official_guidance/source_packets/CUMCM_2023_A_presentation_note.md` | completed |
| Skill evolution recommendation | `02_knowledge_base/07_official_guidance/source_packets/CUMCM_2023_A_skill_evolution.md` | completed |

## 5. Evidence Boundary

- What is official: problem statement, attachment workbook, result templates, official A0165 display page, and official Wu Mengda lecture page.
- What is from A0165 author choices: mechanism-analysis framing, grid/ray simulation, ternary search, Monte Carlo height adjustment, and reported numerical values.
- What is from official guidance: optical-efficiency components, assumption granularity, multiple ways to compute shadow/blocking and truncation efficiency, coarse-to-fine structured search, orthogonal-design idea, and warning against blind intelligent algorithms.
- What is inferred by this repository: reusable pipeline/cards and skill-evolution recommendations.
- What cannot be verified: original submitted result2/result3 workbooks, exact formula/code fidelity from OCR, and whether A0165's reported numerical results satisfy all template constraints.
