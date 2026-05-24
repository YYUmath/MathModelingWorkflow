# CUMCM_2024_B Source Packet

## 1. Metadata

- Unit ID: `CUMCM_2024_B`
- Contest: CUMCM / 高教社杯全国大学生数学建模竞赛
- Year: 2024
- Problem: B
- Source status: official sources downloaded and OCR/text extracted
- Created: 2026-05-17
- Last updated: 2026-05-17

## 2. Official Source Inventory

| Source type | Status | URL or local path | Access date | Notes |
|---|---|---|---|---|
| Official problem statement | official page verified; local PDF copied and text extracted | https://dxs.moe.gov.cn/zx/a/hd_sxjm_sthb/240605/1887443.shtml; `00_raw_papers/CUMCM_2024_B/CUMCM_2024_B_problem_statement.pdf`; `00_raw_papers/CUMCM_2024_B/CUMCM_2024_B_problem_statement.txt` | 2026-05-17 | B题 PDF was copied from the official 2024 Chinese attachment archive and extracted with PyMuPDF. |
| Attachments/data/result templates | inspected | `00_raw_papers/CUMCM_2024_B/CUMCM_2024_B_problem_statement.pdf` | 2026-05-17 | The official B problem statement provides tables in the PDF. No separate xlsx/csv/txt output template was found for B in the available official attachment archive. |
| Official excellent paper | official page verified; images downloaded and OCRed | https://dxs.moe.gov.cn/zx/a/hd_sxjm_sxjmlw_2024qgdxssxjmjslwzs_2024btlw/241104/1977943.shtml; `00_raw_papers/CUMCM_2024_B/B159_official_paper_ocr.txt` | 2026-05-17 | B159 official display paper; 37 image pages OCRed. |
| Official post-contest guidance | official page verified; images downloaded and OCRed | https://dxs.moe.gov.cn/zx/a/hd_sxjm_sxjmstjp_2024sxjmstjp/241127/1980968.shtml; `00_raw_papers/CUMCM_2024_B/official_guidance_ocr.txt` | 2026-05-17 | Official B题讲评 by 薛毅 / 北京工业大学; 72 image pages OCRed. |

## 3. Input Completeness Check

| Item | Status | Confidence | Notes |
|---|---|---|---|
| Official problem statement readable | yes | high | `CUMCM_2024_B_problem_statement.txt` extracted from the official PDF. |
| Paper text extractable | yes, via OCR | medium-high | B159 page images are OCR-readable; formulas and appendix code have OCR noise. |
| Attachments available | problem PDF only in inspected official archive | medium-high | No separate required data/result file was found for B in the inspected archive. |
| Result templates required | not found in official B materials | medium-high | Problem asks for decision schemes and indicator results, but no external result template is mentioned in the extracted statement. |
| Paper result files/code available | appendix code snippets only | low-medium | B159 lists R/Python code in appendix, but no separate runnable code files or submitted result artifacts were downloaded. |
| Official guidance available | yes | medium-high | Official guidance OCR is readable; formulas/tables have some OCR noise. |

## 4. Training Outputs

| Output | Path | Status |
|---|---|---|
| Case study | `02_knowledge_base/01_case_studies/CUMCM_2024_B_case_study.md` | completed |
| Knowledge cards | `02_knowledge_base/02_knowledge_cards/` | completed |
| Modeling idea report | `02_knowledge_base/07_official_guidance/source_packets/CUMCM_2024_B_modeling_idea_report.md` | completed |
| Candidate pipeline | `02_knowledge_base/03_pipeline_patterns/sampling_estimation_expected_profit_decision_pipeline.md` | completed |
| Code reproduction report | `02_knowledge_base/07_official_guidance/source_packets/CUMCM_2024_B_reproduction_note.md` | completed |
| Presentation/writing pattern note | `02_knowledge_base/07_official_guidance/source_packets/CUMCM_2024_B_presentation_note.md` | completed |
| Skill evolution recommendation | `02_knowledge_base/07_official_guidance/source_packets/CUMCM_2024_B_skill_evolution.md` | completed |

## 5. Evidence Boundary

- What is official: official problem PDF/text, B159 official paper display page, and official B题讲评 page listed above.
- What is from the excellent paper author: hypothesis-test sample-size decision function, expected-profit formulas, dynamic programming implementation, Bayesian posterior treatment, and reported numerical profits.
- What is from official guidance: DQL/AQL/OC-curve framing for Q1, expected-cost/profit decision framing for Q2, simplified multi-stage production analysis for Q3, interval/worst-case treatment for Q4, and competition paper comments.
- What is inferred by this repository: reusable pipeline/card abstractions and skill-evolution recommendations.
- What cannot be verified: exact formulas in OCR-noisy passages, original submitted code files, original result files, and appendix code runnability.
- What should not update Skills yet: B题 insights should remain as cards, candidate pipeline, and skill-evolution recommendations until more official cases support stable rule changes.
