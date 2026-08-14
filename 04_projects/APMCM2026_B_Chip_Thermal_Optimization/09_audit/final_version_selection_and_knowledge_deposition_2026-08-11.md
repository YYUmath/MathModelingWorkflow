# 最终版本选择与知识沉淀记录

日期：2026-08-11

## 1. 最终版本选择

团队反馈认为，AI 后续将算法表改为 Step 式伪代码框后，整体呈现效果不如原始 PDF。因此，本项目最终采用用户提供的原始 PDF 作为最终稿。

最终采用文件：

- `04_projects/APMCM2026_B_Chip_Thermal_Optimization/08_paper/高性能芯片热管理系统优化问题_最终采用版.pdf`

文件来源：

- 用户提供的匿名化终稿 PDF（原文件名含参赛编号，未提交 Git）
- 项目内参考副本位于被 Git 忽略的 `09_audit/reference_*.pdf`

核验结果：

- 页数：32 页；
- 文件大小：6393909 字节；
- 该文件复制为最终采用版，未删除已有草稿。

## 2. 被拒绝修改

被拒绝的修改为：将结构增强稿中的 4 个算法表统一改为“算法标题、输入、输出、Step1--Step5、判据”的伪代码框。

拒绝原因：

1. 形式上更接近某些论文中的 Step 写法，但与当前成稿的整体版式和叙事节奏不匹配；
2. 修改只改变呈现样式，没有改善模型链和结论支撑；
3. 在终稿阶段，局部样式仿照若破坏全文一致性，应优先回退。

## 3. 可沉淀经验

| Source | New insight | Current storage | Suggested action |
|---|---|---|---|
| APMCM2026 B 项目最终稿选择 | 终稿阶段不能只因“像优秀论文”而改局部格式；若改写降低全文一致性，应采用原稿并记录反例 | 本报告；pitfall 知识卡 | Knowledge Card only |
| 用户提供终稿参考 | 参考材料可用于识别写作节奏，但摘要质量不合格时不能作为摘要正例 | 本报告 | Do not use as positive excellent-paper language evidence |
| AI 伪代码改写被拒绝 | AI 改写即使编译和视觉抽检通过，也可能不满足人类审稿的整体风格判断 | AI 使用记录；本报告 | Add final human-review gate before release |

## 4. Skill reference update candidates

| Target Skill | Reference file | Proposed addition | Reason | Evidence count | Priority |
|---|---|---|---|---|---|
| chinese-paper-writer | references or checklist, not SKILL.md | 终稿阶段局部格式仿照需通过全文一致性检查；被用户否决的项目稿不能作为正向语言证据 | 单项目反例，不足以改主规则 | 1 | low |
| visualization-designer | checklist, not SKILL.md | 视觉抽检通过不等于论文风格通过，应增加“人类终稿接受”记录 | 本次页面渲染正常但用户仍否决 | 1 | low |

## 5. SKILL.md update candidates

无。证据仅来自一个项目反例，不应修改 Skill 主说明。

## 6. Pipeline update candidates

无。该经验属于终稿写作与人工审查的局部风险，不形成新的全题建模流程。

## 7. New Skill candidates

无。

## 8. Do-not-update list

1. 不把用户提供 PDF 的摘要作为优秀摘要正例；用户已明确指出摘要明显不行。
2. 不把 Step 式伪代码框作为通用优选格式；本项目中该修改已被拒绝。
3. 不把 AI 视觉抽检通过等同于终稿可接受；最终风格判断仍需人类确认。

## 9. Required human approval

若后续要把本经验升级为 Skill reference 或 checklist，需要团队明确批准要修改的目标文件。当前仅新增知识卡和项目审查记录。

## 10. Update log entry draft

```text
2026-08-11 APMCM2026 B final-version selection pitfall
- Source: 04_projects/APMCM2026_B_Chip_Thermal_Optimization/09_audit/final_version_selection_and_knowledge_deposition_2026-08-11.md
- New card: 02_knowledge_base/02_knowledge_cards/pitfalls/APMCM2026_B_style_imitation_regression_pitfall.md
- Lesson: Do not treat excellent-paper-like local formatting as automatically better. If a late-stage AI rewrite degrades whole-paper consistency, preserve the accepted original PDF and record the rejected rewrite as a negative case.
- Boundary: one project case only; no SKILL.md update.
```
