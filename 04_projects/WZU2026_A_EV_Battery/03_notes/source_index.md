# WZU2026 A题资料索引

## 1. 项目名称

WZU2026_A_EV_Battery

题目：
新能源汽车电池容量优化与政策适配研究

## 2. 本地核心资料

### 原题

路径：
00_problem/problem_statement.pdf

用途：
- 读取题目背景；
- 提取显性约束；
- 提取四个问题；
- 提取题设参数；
- 确定最终论文回答范围。

备注：
`00_problem/00_problem.pdf` 作为原始副本保留；后续统一使用标准路径 `00_problem/problem_statement.pdf`。

### GB 36980.1—2025 标准

路径：
01_data_raw/standards/GB36980_1_2025.pdf

用途：
- 建立 ECL(CM) 法规电耗限值函数；
- 判定 M1 类适用范围；
- 判断三排以下、非全轮驱动、非高性能车型的限值；
- 支撑合规裕度模型。

### 论文格式规范

路径：
00_problem/format/WZUMCM_format_cover.doc

用途：
- 确定论文格式；
- 确定附录代码要求；
- 确定参考文献要求；
- 确定正文和附录边界。

### 比赛通知

路径：
00_problem/rules/WZU_competition_notice_2026.pdf

用途：
- 确定比赛时间；
- 确定提交要求；
- 确定网络资源使用边界；
- 确定队外交流限制。

## 3. 外部资料清单

路径：
11_references/external_sources.md

说明：
该文件只记录网址和用途。  
网址内容必须经过 source_access_report.md 和 source_notes.md 确认后才能用于建模或引用。
其中 Codex/Skills/AGENTS.md 只属于工作流工具资料，不属于本题建模证据，也不进入论文参考文献。

## 4. 后续需要生成的资料文件

### 资料访问报告

路径：
09_audit/source_access_report.md

作用：
记录哪些网址可访问、哪些不可访问、哪些需要人工下载。

### 资料摘录

路径：
11_references/source_notes.md

作用：
记录每份外部资料的关键条文、支撑问题、支撑公式、引用位置。

### 资料完整性检查

路径：
09_audit/source_integrity_check.md

作用：
检查本地 PDF、DOC、网页摘录是否存在、可读、是否需要 OCR。

### 参考文献候选

路径：
11_references/reference_candidates.bib

作用：
保存可能进入论文参考文献的 BibTeX 或标准引用格式。

## 5. 当前注意事项

1. 当前资料库只用于本题，不直接污染总知识库。
2. 当前模型结果只是 baseline 参考，不是最终模型。
3. 后续需要 Codex 先批判性审查，再决定保留、修改或替代。
4. 第二问中的基准电池容量 xb 题面没有给出，不能编造。
5. 任何外部资料必须保存来源、用途和引用位置。
6. 本索引只确认资料位置和用途，不代表网页内容已访问或资料条文已摘录。
