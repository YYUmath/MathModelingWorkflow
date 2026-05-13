# 资料库设置检查报告

检查日期：2026-05-07

项目目录：`04_projects/WZU2026_A_EV_Battery/`

## 1. 检查范围

本次只检查并完善资料库文件，不进行建模、不写论文、不写求解代码。

检查文件：
1. `03_notes/source_index.md`
2. `03_notes/source_reading_plan.md`
3. `03_notes/pending_questions.md`
4. `09_audit/source_integrity_check.md`
5. `11_references/external_sources.md`
6. `11_references/source_notes.md`
7. `11_references/reference_candidates.bib`

## 2. 存在性结论

用户指定的 7 个资料库文件均存在。

同时发现 `source_index.md` 与 `source_reading_plan.md` 引用了 `09_audit/source_access_report.md`，该文件此前不存在；已补充占位文件，便于后续记录外部网页访问核验。

## 3. 发现并修正的问题

| 问题 | 原状态 | 修正结果 |
|---|---|---|
| 原题路径不一致 | 索引和阅读计划写作 `00_problem/problem_statement.pdf`，但本地实际文件为 `00_problem/00_problem.pdf` | 已统一修正为 `00_problem/00_problem.pdf` |
| 访问报告缺失 | `source_access_report.md` 被多处引用但不存在 | 已创建 `09_audit/source_access_report.md` |
| `.bib` 内容格式不匹配 | `reference_candidates.bib` 原为普通参考文献列表 | 已改为 BibTeX 候选条目，并保留“待核验后引用”说明 |
| 工具资料分类边界不够明确 | Codex/Skills/AGENTS.md 位于外部资料清单，容易被误认为论文证据 | 已注明只属于工作流工具资料，不进入建模证据和论文参考文献 |
| 完整性检查仍为空泛占位 | `source_integrity_check.md` 多处为“待检查” | 已更新为本地文件存在性检查结论，并标明 PDF 文本抽取尚未核验 |

## 4. 本地核心资料路径核对

| 资料 | 当前路径 | 状态 |
|---|---|---|
| 原题 | `00_problem/00_problem.pdf` | 存在 |
| GB 36980.1--2025 标准 | `01_data_raw/standards/GB36980_1_2025.pdf` | 存在 |
| 论文格式规范 | `00_problem/format/WZUMCM_format_cover.doc` | 存在 |
| 比赛通知 | `00_problem/rules/WZU_competition_notice_2026.pdf` | 存在 |

## 5. 仍需后续确认

1. PDF 是否可文本抽取、是否需要 OCR，尚未核验。
2. 外部网址是否可访问，尚未核验。
3. `source_notes.md` 中所有主题资料仍为“待摘录”，不能直接用于模型、论文或结论。
4. `reference_candidates.bib` 仍只是候选库，只有完成来源访问和摘录核验后才能进入最终参考文献。
5. `pending_questions.md` 内容自洽，保留为建模前待确认清单；本次未开展任何建模判断。

## 6. 合规边界

本次未修改根目录 `AGENTS.md`，未修改 `.agents/skills`，未删除任何文件，未开始建模，未编写论文，未编写求解代码。
