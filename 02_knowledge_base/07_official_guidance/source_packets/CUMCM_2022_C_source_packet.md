# CUMCM_2022_C Source Packet

## 1. Metadata

- Unit ID: `CUMCM_2022_C`
- Contest profile: `CUMCM`
- Workflow mode: `official_source_training`
- Contest: CUMCM / 高教社杯全国大学生数学建模竞赛
- Year: 2022
- Problem: C
- Problem title: 古代玻璃制品的成分分析与鉴别
- Source status: official problem statement and attachment extracted; C155 paper and official C-problem guidance OCRed
- Created: 2026-05-25
- Last updated: 2026-05-25

## 2. Official Source Inventory

| Source type | Status | URL or local path | Access date | Notes |
|---|---|---|---|---|
| Official problem page | verified and cached | `https://dxs.moe.gov.cn/zx/a/hd_sxjm_sthb/220811/1792383.shtml`; `00_raw_papers/CUMCM_2022_C/problem_page.html` | 2026-05-25 | Official China University Student Online problem release page. |
| Official problem archive | downloaded and extracted | `https://univs-news-1256833609.file.myqcloud.com/48gDPNKqf63is/48cK7N%21Fs3X0s.rar`; `00_raw_papers/CUMCM_2022_C/2022_cumcm_problems.rar`; `00_raw_papers/CUMCM_2022_C/problem_archive/` | 2026-05-25 | Archive contains A/B/C/D/E problems and `format2022.doc`; C source is `C题.rar`. |
| Official C problem statement | extracted | `00_raw_papers/CUMCM_2022_C/problem_attachment_cn/C题.pdf`; working copy `00_raw_papers/CUMCM_2022_C/C_problem_statement.pdf`; text `00_raw_papers/CUMCM_2022_C/CUMCM_2022_C_problem_statement.txt` | 2026-05-25 | PDF text extracted in `paddleocr-local`; 2 pages, readable. ASCII working copy was created to avoid Windows/Conda Chinese-path issues. |
| Official C attachment | extracted and schema-audited | `00_raw_papers/CUMCM_2022_C/problem_attachment_cn/附件.xlsx`; working copy `00_raw_papers/CUMCM_2022_C/C_attachment.xlsx` | 2026-05-25 | Workbook has `表单1` 59x5, `表单2` 70x15, `表单3` 9x16. `表单2` has 69 data rows; 67 pass the 85%-105% sum rule; invalid rows are sample `15` and `17`. |
| Official excellent paper index | verified and cached | `https://dxs.moe.gov.cn/zx/hd/sxjm/sxjmlw/2022qgdxssxjmjslwzs/2022gjsbqgdxssxjmjslwzs.shtml`; `00_raw_papers/CUMCM_2022_C/excellent_paper_index.html` | 2026-05-25 | Official index lists C155 as a C-problem display paper. |
| Official excellent paper | official page verified; images downloaded and OCRed | `https://dxs.moe.gov.cn/zx/a/hd_sxjm_sxjmlw_2022qgdxssxjmjslwzs/221106/1820281.shtml`; `00_raw_papers/CUMCM_2022_C/C155_official_paper_images/`; `00_raw_papers/CUMCM_2022_C/C155_official_paper_ocr.txt` | 2026-05-25 | C155 selected according to the existing training queue; 41 official image pages OCRed with `paddleocr-local`. |
| Official post-contest guidance index | verified and cached | `https://dxs.moe.gov.cn/zx/hd/sxjm/sxjmstjp/2022sxjmstjp/2022gjsbqgdxssxjmjsstjp.shtml`; `00_raw_papers/CUMCM_2022_C/guidance_index.html` | 2026-05-25 | Official 2022 judging/commentary index. |
| Official C-problem guidance | official page verified; images downloaded and OCRed | `https://dxs.moe.gov.cn/zx/a/hd_sxjm_sxjmstjp_2022sxjmstjp/230404/1834982.shtml`; `00_raw_papers/CUMCM_2022_C/official_guidance_C_images/`; `00_raw_papers/CUMCM_2022_C/official_guidance_C_ocr.txt` | 2026-05-25 | Official CUMCM2022C lecture by Deng Minghua, Peking University; 42 image pages OCRed with `paddleocr-local`. |

## 3. Input Completeness Check

| Item | Status | Confidence | Notes |
|---|---|---|---|
| Official problem statement readable | complete | high | Official C-problem PDF extracted cleanly. |
| Official attachment available | complete | high | `附件.xlsx` exists and sheet schema was audited with workspace Python/openpyxl. |
| Official result templates exist | not applicable | medium-high | C problem provides data attachment, not result templates. |
| Excellent paper text extractable | complete via OCR | medium-high | C155 is image-based; OCR is readable, but formulas, tables, and appendix code require caution. |
| Paper result files available | not verified | low | Official display page provides paper images; no separate submitted result files were found. |
| Code or supplementary materials exist | OCR appendix snippets only | low-medium | Appendix code is visible through OCR but should not be treated as directly runnable source. |
| Official guidance available | complete via OCR | medium-high | C-problem guidance OCR is readable; exact numerical tables still require image checks when used. |

## 4. Training Outputs

| Output | Path | Status |
|---|---|---|
| Case study | `02_knowledge_base/01_case_studies/CUMCM_2022_C_case_study.md` | complete |
| Official guidance note | `02_knowledge_base/07_official_guidance/CUMCM_2022_C_official_guidance_note.md` | complete |
| Knowledge cards | `02_knowledge_base/02_knowledge_cards/` | complete: 6 cards |
| Modeling idea report | `02_knowledge_base/07_official_guidance/source_packets/CUMCM_2022_C_modeling_idea_report.md` | complete |
| Candidate pipeline | `02_knowledge_base/03_pipeline_patterns/compositional_data_weathering_classification_pipeline.md` | complete: candidate |
| Code reproduction report | `02_knowledge_base/07_official_guidance/source_packets/CUMCM_2022_C_reproduction_note.md` | complete |
| Presentation/writing pattern note | `02_knowledge_base/07_official_guidance/source_packets/CUMCM_2022_C_presentation_note.md` | complete |
| Skill evolution recommendation | `02_knowledge_base/07_official_guidance/source_packets/CUMCM_2022_C_skill_evolution.md` | complete |

## 5. Evidence Boundary

- What is official: problem statement, official attachment workbook, C155 official display page, and official C-problem guidance page.
- What is from the excellent paper author: C155's CLR preprocessing, chi-square/Yates testing, descriptive statistics, Q/R clustering, decision-tree classification, weathering restoration trend model, grey relational analysis, reported classification and sensitivity results.
- What is from official guidance: compositional-data emphasis, CLR/ILR transformation recommendation, no-paired-sample limitation for weathering restoration, supervised/unsupervised split for classification/subclassification, variable-selection warning, and compositional-correlation warning.
- What is inferred by this repository: reusable compositional-data preprocessing contract, weathering-restoration caution, classification-to-unknown interface, subclass clustering/variable-selection card, compositional-correlation pitfall, candidate full-problem pipeline, and Skill evolution recommendation.
- What cannot be verified yet: C155 original submitted support files, exact code fidelity, exact OCR numerical tables, and reproduction of reported classification/sensitivity outputs.
- What should not update Skills yet: all 2022_C insights should remain case-level, card-level, reference-level, or candidate-pipeline-level until repeated evidence and human approval justify broader updates.

## 6. Routing Decision

Proceed to `case-study-analyzer`.

Required caution:

1. compare C155 against the official C-problem statement and attachment;
2. separate C155 author choices from official C-problem guidance;
3. treat the official workbook as the primary data artifact;
4. do not claim C155 code/results are reproduced from OCR appendix code;
5. keep the full-problem pipeline as `candidate`;
6. preserve the official warning that compositional data require special treatment before conventional statistics, classification, clustering, or correlation analysis.
