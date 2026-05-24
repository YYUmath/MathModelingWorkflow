# CUMCM_2024_A Source Packet

## 1. Metadata

- Unit ID: `CUMCM_2024_A`
- Contest: CUMCM / 高教社杯全国大学生数学建模竞赛
- Year: 2024
- Problem: A
- Source status: case study completed
- Created: 2026-05-16
- Last updated: 2026-05-16

## 2. Official Source Inventory

| Source type | Status | URL or local path | Access date | Notes |
|---|---|---|---|---|
| Official problem statement | verified and extracted | https://dxs.moe.gov.cn/zx/a/hd_sxjm_sthb/240605/1887443.shtml; `00_raw_papers/CUMCM_2024_A/CUMCM_2024_A_problem_statement.txt` | 2026-05-16 | Official attachment PDF text extracted. |
| Attachments/data/result templates | verified and extracted | `00_raw_papers/CUMCM_2024_A/problem_attachment_cn/` | 2026-05-16 | Chinese archive extracted with `D:\Program Files\7-zip\7z.exe`; A题 result templates found. |
| Official excellent paper | verified and OCRed | https://dxs.moe.gov.cn/zx/a/hd_sxjm_sxjmlw_2024qgdxssxjmjslwzs_2024atlw/241104/1977935.shtml; `00_raw_papers/CUMCM_2024_A/A163_official_paper_ocr.txt` | 2026-05-16 | A163 official display page; 45 images OCRed. |
| Official post-contest guidance | verified and OCRed | https://dxs.moe.gov.cn/zx/a/hd_sxjm_sxjmstjp_2024sxjmstjp/241202/1982935.shtml; `00_raw_papers/CUMCM_2024_A/official_guidance_ocr.txt` | 2026-05-16 | Official guidance page; 10 images OCRed. |

## 3. Input Completeness Check

| Item | Status | Confidence | Notes |
|---|---|---|---|
| Official problem statement readable | complete | high | Official A题 PDF text extracted to local txt. |
| Paper text extractable | complete | medium-high | Official paper is image-based; OCR is readable but formulas/code have noise. |
| Attachments available | complete | high | Official archive extracted; A题 result templates exist. |
| Result templates required | complete | high | `result1.xlsx`, `result2.xlsx`, and `result4.xlsx` exist in official attachment. |
| Paper result files/code available | partial | low-medium | A163 appendix lists result/code files, but separate submitted artifacts were not found. |
| Official guidance available | complete | medium-high | Official guidance page and OCR stored locally. |

## 4. Training Outputs

| Output | Path | Status |
|---|---|---|
| Case study | `02_knowledge_base/01_case_studies/CUMCM_2024_A_case_study.md` | complete |
| Knowledge cards | `02_knowledge_base/02_knowledge_cards/` | complete: 5 cards |
| Modeling idea report | `02_knowledge_base/07_official_guidance/source_packets/CUMCM_2024_A_modeling_idea_report.md` | complete |
| Candidate pipeline | `02_knowledge_base/03_pipeline_patterns/linked_rigid_body_path_iteration_pipeline.md` | complete: candidate |
| Code reproduction report | `02_knowledge_base/07_official_guidance/source_packets/CUMCM_2024_A_reproduction_note.md` | complete |
| Presentation/writing pattern note | `02_knowledge_base/07_official_guidance/source_packets/CUMCM_2024_A_presentation_note.md` | complete |
| Skill evolution recommendation | `02_knowledge_base/07_official_guidance/source_packets/CUMCM_2024_A_skill_evolution.md` | complete |

## 5. Evidence Boundary

- What is official: problem statement, official attachment archive, A163 official display page, and 2024 A official guidance page.
- What is from the excellent paper author: A163 modeling choices, reported values, appendix code list, and paper narrative.
- What is inferred by this repository: reusable linked-rigid-body path iteration pipeline and knowledge cards.
- What cannot be verified: A163 submitted `result*.xlsx` files and runnable original code.
- What should not update Skills yet: all insights from this single unit should remain cards, notes, or a candidate pipeline until repeated evidence exists.
