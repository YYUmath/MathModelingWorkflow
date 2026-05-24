# CUMCM_2024_C Source Packet

## 1. Metadata

- Unit ID: `CUMCM_2024_C`
- Contest: CUMCM / 高教社杯全国大学生数学建模竞赛
- Year: 2024
- Problem: C
- Source status: official sources downloaded and OCR/text extracted
- Created: 2026-05-17
- Last updated: 2026-05-17

## 2. Official Source Inventory

| Source type | Status | URL or local path | Access date | Notes |
|---|---|---|---|---|
| Official problem statement | official page verified; local PDF copied and text extracted | https://dxs.moe.gov.cn/zx/a/hd_sxjm_sthb/240605/1887443.shtml; `00_raw_papers/CUMCM_2024_C/CUMCM_2024_C_problem_statement.pdf`; `00_raw_papers/CUMCM_2024_C/CUMCM_2024_C_problem_statement.txt` | 2026-05-17 | C题 PDF copied from the official 2024 attachment archive. |
| Attachments/data | copied from official archive | `00_raw_papers/CUMCM_2024_C/附件1.xlsx`; `00_raw_papers/CUMCM_2024_C/附件2.xlsx` | 2026-05-17 | Official land/crop information and 2023 planting/statistical data. |
| Result templates | copied from official archive | `00_raw_papers/CUMCM_2024_C/附件3/result1_1.xlsx`; `result1_2.xlsx`; `result2.xlsx` | 2026-05-17 | Official required submission templates. |
| Official excellent paper | official page verified; images downloaded and OCRed | https://dxs.moe.gov.cn/zx/a/hd_sxjm_sxjmlw_2024qgdxssxjmjslwzs_2024ctlw/241104/1977952.shtml; `00_raw_papers/CUMCM_2024_C/C038_official_paper_ocr.txt` | 2026-05-17 | C038 official display paper; 61 image pages OCRed. |
| Official post-contest guidance 1 | official page verified; images downloaded and OCRed | https://dxs.moe.gov.cn/zx/a/hd_sxjm_sxjmstjp_2024sxjmstjp/241127/1980958.shtml; `00_raw_papers/CUMCM_2024_C/official_guidance_han_ocr.txt` | 2026-05-17 | Han Zhonggeng C题讲评; 28 page images OCRed. |
| Official post-contest guidance 2 | official page verified; images downloaded and OCRed | https://dxs.moe.gov.cn/zx/a/hd_sxjm_sxjmstjp_2024sxjmstjp/241128/1981058.shtml; `00_raw_papers/CUMCM_2024_C/official_guidance_tan_ocr.txt` | 2026-05-17 | Tan Zhiyi C题讲评; 17 page images OCRed. |

## 3. Input Completeness Check

| Item | Status | Confidence | Notes |
|---|---|---|---|
| Official problem statement readable | yes | high | PDF text extracted with PyMuPDF. |
| Official data attachments readable | copied, not deeply parsed yet | medium-high | xlsx files are present; detailed workbook audit is deferred. |
| Official result templates exist | yes | high | `result1_1.xlsx`, `result1_2.xlsx`, `result2.xlsx`. |
| Paper text extractable | yes, via OCR | medium-high | 61 image pages OCRed; formulas and appendix code have OCR noise. |
| Paper result files/code available | appendix snippets only | low-medium | No original submitted xlsx/code package downloaded from official display page. |
| Official guidance available | yes, two official lectures | medium-high | Both OCRs are readable; formula-heavy pages contain noise. |

## 4. Training Outputs

| Output | Path | Status |
|---|---|---|
| Case study | `02_knowledge_base/01_case_studies/CUMCM_2024_C_case_study.md` | completed |
| Knowledge cards | `02_knowledge_base/02_knowledge_cards/` | completed |
| Modeling idea report | `02_knowledge_base/07_official_guidance/source_packets/CUMCM_2024_C_modeling_idea_report.md` | completed |
| Candidate pipeline | `02_knowledge_base/03_pipeline_patterns/multi_year_crop_planning_uncertainty_pipeline.md` | completed |
| Code reproduction report | `02_knowledge_base/07_official_guidance/source_packets/CUMCM_2024_C_reproduction_note.md` | completed |
| Presentation/writing note | `02_knowledge_base/07_official_guidance/source_packets/CUMCM_2024_C_presentation_note.md` | completed |
| Skill evolution recommendation | `02_knowledge_base/07_official_guidance/source_packets/CUMCM_2024_C_skill_evolution.md` | completed |

## 5. Evidence Boundary

- What is official: problem statement, attachments, result templates, official C038 page, and two official lecture pages.
- What is from C038 author choices: DEGA algorithm, CVaR objective, Spearman correlation route, reported profit values, robustness/sensitivity claims.
- What is from official guidance: mathematical-programming framing, split crop-class models, uncertainty/risk modeling, correlation-model ideas, result feasibility checks, and warnings about blind metaheuristics.
- What is inferred by this repository: reusable pipeline/cards and skill-evolution recommendations.
- What cannot be verified: exact formulas in OCR-noisy passages, original submitted result files, original runnable code, and whether C038's result xlsx matched official templates.
