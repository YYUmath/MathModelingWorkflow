# CUMCM 2021-2025 ABC Batch Training Plan

- Created: 2026-05-16
- Scope: CUMCM undergraduate A/B/C problems from 2021, 2022, 2023, 2024, and 2025.
- Training mode: official-source-first batch training.
- Status: nine units completed; continuing official-source batch training.

## 1. Source Policy

Only the following source types may enter the batch training evidence base:

1. Official problem statements from the contest organizer, official contest website, or China University Student Online math modeling pages.
2. Official excellent-paper display pages from China University Student Online.
3. Official post-contest lectures, judging comments, official solution notes, or official teaching/lecture materials released by the contest organizer or official channel.
4. Official attachments, data files, result templates, and format documents.

Do not use:

- CSDN, blogs, Zhihu, forums, Bilibili comments, GitHub solutions, commercial course notes, or repost packages.
- Unofficial "full solution", "complete code", "excellent paper collection", or "download bundle" pages.
- Current-year or live-contest discussions.

## 2. Batch Workflow

Each problem should pass the following gates:

```text
source inventory
-> official problem statement verification
-> official excellent paper selection
-> official guidance/lecture inventory
-> case-study-analyzer
-> knowledge-card-builder
-> modeling-idea-analyzer
-> pipeline-pattern-matcher
-> code-reproduction-orchestrator when reproducible material exists
-> presentation/abstract pattern extraction
-> skill-evolution-manager
```

## 3. Batch Units

One unit is one year-problem pair:

```text
CUMCM_<year>_<problem>
```

Example:

```text
CUMCM_2025_A
```

Each unit should eventually produce:

1. A case study in `02_knowledge_base/01_case_studies/`.
2. 3-8 knowledge cards in `02_knowledge_base/02_knowledge_cards/`.
3. A candidate pipeline pattern only when the full-problem model chain is reusable.
4. Official guidance note when official post-contest guidance exists.
5. Source-verification record.
6. Skill evolution recommendation.

## 4. Official Source Entry Points Verified So Far

| Year | Source type | Official entry |
|---|---|---|
| 2025 | official excellent paper display | https://dxs.moe.gov.cn/zx/hd/sxjm/sxjmlw/2025qgdxssxjmjslwzs/ |
| 2024 | official problem statement page | https://dxs.moe.gov.cn/zx/a/hd_sxjm_sthb/240605/1887443.shtml |
| 2024 | official excellent paper display | https://dxs.moe.gov.cn/zx/hd/sxjm/sxjmlw/2024qgdxssxjmjslwzs/ |
| 2023 | official problem statement page | https://dxs.moe.gov.cn/zx/a/hd_sxjm_sthb/230523/1840580.shtml |
| 2023 | official excellent paper display | https://dxs.moe.gov.cn/zx/hd/sxjm/sxjmlw/2023qgdxssxjmjslwzs/2023gjsbqgdxssxjmjslwzs.shtml |
| 2022 | official problem statement page | https://dxs.moe.gov.cn/zx/a/hd_sxjm_sthb/220811/1792383.shtml |
| 2022 | official excellent paper display | https://dxs.moe.gov.cn/zx/hd/sxjm/sxjmlw/2022qgdxssxjmjslwzs/2022gjsbqgdxssxjmjslwzs.shtml |
| 2022 | official post-contest lecture index | https://dxs.moe.gov.cn/zx/hd/sxjm/sxjmstjp/2022sxjmstjp/2022gjsbqgdxssxjmjsstjp.shtml |
| 2021 | official problem statement page | https://dxs.moe.gov.cn/zx/a/hd_sxjm_sthb/210825/1724649.shtml |
| 2021 | official excellent paper display | https://dxs.moe.gov.cn/zx/hd/sxjm/sxjmlw/2021qgdxssxjmjslwzs/2021gjsbqgdxssxjmjslwzs.shtml |

## 5. 2025 Source Caveat

The 2025 official excellent-paper display page is verified. The official problem-statement download page still needs a direct official problem PDF or official contest-site download link before full case-study analysis. Until then, 2025 A/B/C should remain in `source_inventory_pending_problem_statement` state, even though official paper pages and official news/lecture pages exist.

## 5.1 2026-05-26 Completion Priority

The current batch priority is training-deposition completion, not Skill optimization.

| Priority | Unit or artifact family | Required next evidence | Allowed target level |
|---|---|---|---|
| P0 | CUMCM 2022 C | compositional preprocessing contract, unknown-sample interface, sensitivity table, artifact manifest | `reusable_template_ready` candidate |
| P0 | CUMCM 2024 C | multi-year rotation, bean-rotation audit, uncertainty/correlation extensions, full official-template export | `reusable_template_ready` candidate |
| P0 | CUMCM 2023 B | route-coordinate generation, overlap/leakage audit, raw/interpolated terrain comparison | `reusable_template_ready` candidate |
| P0 | CUMCM 2024 B | sampled-parameter status table, quality-state transition audit, expected-profit uncertainty rerun | `reusable_template_ready` candidate |
| P1 | WZU2026 project review | consolidated run contract, artifact manifest, figure/table claim-evidence map | `workflow_template_candidate` |
| P2 | 2021 and 2025 A/B/C | official problem statement, excellent paper, attachments/templates, guidance inventory | source-verified case-study candidate |

No item in this table authorizes `SKILL.md` edits. Any later Skill support-layer proposal must pass `skill-evolution-manager` and require human approval.

## 6. First Execution Order

Recommended order:

1. `CUMCM_2024_A`: official problem page and multiple official paper displays exist.
2. `CUMCM_2024_B`
3. `CUMCM_2024_C`
4. `CUMCM_2023_A`
5. `CUMCM_2023_B`
6. `CUMCM_2023_C`
7. `CUMCM_2022_A`
8. `CUMCM_2022_B`
9. `CUMCM_2022_C`
10. `CUMCM_2021_A`
11. `CUMCM_2021_B`
12. `CUMCM_2021_C`
13. `CUMCM_2025_A`
14. `CUMCM_2025_B`
15. `CUMCM_2025_C`

Reason: start with years where official problem statement and official paper display are already both located; defer 2025 until the direct official problem statement source is fully verified.

## 7. Batch Safety Rules

1. Do not bulk-update `SKILL.md` from the first few samples.
2. First pass output should mostly be case studies, cards, candidate pipelines, and references/checklists.
3. Mark all pipeline patterns as `candidate` until repeated across multiple official-source cases.
4. Keep official guidance separate from excellent-paper author choices.
5. If only scanned paper images are available, record OCR method, verifiable pages, and confidence reduction.
6. Do not write stable claims about "国赛常用套路" until repeated evidence exists across years and problems.

## 8. Progress Log

| Date | Unit | Status | Outputs | Notes |
|---|---|---|---|---|
| 2026-05-16 | `CUMCM_2024_A` | case study completed | case study, official guidance note, 5 cards, 1 candidate pipeline, modeling-idea report, reproduction note, presentation note, skill-evolution recommendation | A163 result files and original runnable code were not available; artifact consistency remains unverified. |
| 2026-05-17 | `CUMCM_2024_B` | case study completed | case study, official guidance note, 7 cards, 1 candidate pipeline, modeling-idea report, reproduction note, presentation note, skill-evolution recommendation | B159 appendix code was visible only through OCR; official guidance differs from B159 on Q1 sampling framing and Q4 uncertainty route, so both are preserved separately. |
| 2026-05-17 | `CUMCM_2024_C` | case study completed | case study, official guidance note, 7 cards, 1 candidate pipeline, modeling-idea report, reproduction note, presentation note, skill-evolution recommendation | C038 official paper and two official guidance lectures were OCRed; submitted result xlsx and original runnable code were not available, so template consistency remains unverified. |
| 2026-05-18 | `CUMCM_2023_A` | case study completed | case study, official guidance note, 7 cards, 1 candidate pipeline, modeling-idea report, reproduction note, presentation note, skill-evolution recommendation | A0165 official paper and official Wu Mengda lecture were OCRed; submitted result2/result3 xlsx and original runnable code were not available, and OCR-read rated-output values require caution. |
| 2026-05-18 | `CUMCM_2023_B` | case study completed | case study, official guidance note, 7 cards, 1 candidate pipeline, modeling-idea report, reproduction note, presentation note, skill-evolution recommendation | B477 official paper and official Xue Yi lecture were OCRed; submitted result1/result2 xlsx and original runnable code were not available, and B477's heuristic Q4 route is kept separate from official guidance. |
| 2026-05-18 | `CUMCM_2023_C` | case study completed | case study, official guidance note, 8 cards, 1 candidate pipeline, modeling-idea report, reproduction note, presentation note, skill-evolution recommendation | C228 official paper and official Wang Zhiyong lecture were OCRed; original support files and runnable code were not available, and C228's LSTM/PSO/NSGA-II route is kept separate from official guidance's interpretable economic-inventory route. |
| 2026-05-24 | `CUMCM_2022_A` | case study completed | case study, official guidance note, 5 cards, 1 candidate pipeline, modeling-idea report, reproduction note, presentation note, skill-evolution recommendation | A001 official paper and official Cai Zhijie lecture were OCRed with `paddleocr-local`; official A problem archive and result templates were downloaded; submitted result workbooks and original runnable code were not available, so numerical reproduction remains unverified. |
| 2026-05-25 | `CUMCM_2022_B` | case study completed | case study, official guidance note, 5 cards, 1 candidate pipeline, modeling-idea report, reproduction note, presentation note, skill-evolution recommendation | B030 official paper and official Qiao Chen lecture were OCRed with `paddleocr-local`; official B problem statement was extracted; no B-specific attachment/result template was found; submitted support files and original runnable code were not available, so numerical reproduction remains unverified. |
| 2026-05-25 | `CUMCM_2022_C` | case study completed | case study, official guidance note, 6 cards, 1 candidate pipeline, modeling-idea report, reproduction note, presentation note, skill-evolution recommendation | C155 official paper and official Deng Minghua lecture were OCRed with `paddleocr-local`; official C problem statement and `附件.xlsx` were extracted; workbook schema and valid-row count were audited; original runnable code was not independently verified. |
