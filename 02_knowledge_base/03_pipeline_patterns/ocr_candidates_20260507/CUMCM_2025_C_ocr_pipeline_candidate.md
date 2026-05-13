# CUMCM_2025_C OCR Pipeline Candidate

- evidence_count: 2
- maturity: candidate
- evidence_type: OCR_TEXT_ONLY + existing R3 where available
- source_cases: CUMCM_2025_C_excellent_papers_paper_A, CUMCM_2025_C_excellent_papers_paper_B
- should_update_after_more_cases: true

## Candidate Chain

相关性和显著性建模 -> BMI分组与最佳时点 -> 多因素风险最小化 -> 检测误差敏感性 -> 女胎异常分类判定

## Applicability

- Domain: 医学统计/分组决策/异常判别
- Task tags: statistics, classification, risk_analysis, optimization
- Model tags: 回归, 分组优化, 风险函数, 误差敏感性, 分类判别

## Failure Risks

- OCR text may omit formulas, subscripts, tables, or code details.
- Candidate is not stable until multiple cases reach R3/R4 with runnable code.
- Do not promote to stable pattern from OCR evidence alone.
