# CUMCM_2024_B OCR Pipeline Candidate

- evidence_count: 3
- maturity: candidate
- evidence_type: OCR_TEXT_ONLY + existing R3 where available
- source_cases: CUMCM_2024_B_excellent_papers_paper_A, CUMCM_2024_B_excellent_papers_paper_B, CUMCM_2024_B_excellent_papers_paper_C
- should_update_after_more_cases: true

## Candidate Chain

抽样检测方案 -> 零配件/成品检测拆解决策 -> 多工序多零配件推广 -> 抽样不确定性下重做决策

## Applicability

- Domain: 质量检测/生产决策/多阶段成本优化
- Task tags: decision, optimization, probability, cost_modeling
- Model tags: 假设检验, 期望成本, 动态/枚举决策, 多阶段生产树

## Failure Risks

- OCR text may omit formulas, subscripts, tables, or code details.
- Candidate is not stable until multiple cases reach R3/R4 with runnable code.
- Do not promote to stable pattern from OCR evidence alone.
