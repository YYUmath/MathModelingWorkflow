# CUMCM_2024_A OCR Pipeline Candidate

- evidence_count: 5
- maturity: candidate
- evidence_type: OCR_TEXT_ONLY + existing R3 where available
- source_cases: CUMCM_2024_A_excellent_papers_paper_A, CUMCM_2024_A_excellent_papers_paper_B, CUMCM_2024_A_excellent_papers_paper_C, CUMCM_2024_A_excellent_papers_paper_D, CUMCM_2024_A_excellent_papers_paper_E
- should_update_after_more_cases: true

## Candidate Chain

等距螺线运动建模 -> 多把手位置速度递推 -> 碰撞检测 -> 螺距搜索 -> S形调头路径 -> 速度倍率约束

## Applicability

- Domain: 几何运动学/碰撞检测/路径规划
- Task tags: mechanism, geometry, simulation, optimization
- Model tags: 等距螺线, 逐步逼近, 碰撞检测, 圆弧相切, 矩阵化速度计算

## Failure Risks

- OCR text may omit formulas, subscripts, tables, or code details.
- Candidate is not stable until multiple cases reach R3/R4 with runnable code.
- Do not promote to stable pattern from OCR evidence alone.
