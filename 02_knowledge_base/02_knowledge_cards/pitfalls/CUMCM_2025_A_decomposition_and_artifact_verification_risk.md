---
card_id: CUMCM_2025_A_decomposition_and_artifact_verification_risk
source_paper: 00_raw_papers/CUMCM/2025_A/excellent_papers/paper_A.pdf
source_case: 02_knowledge_base/01_case_studies/CUMCM_2025_A_paper_A_case_study.md
knowledge_type: pitfall
task_tags: [risk_audit, decomposition_risk, deliverable_verification]
model_tags: [decomposition_optimization, assignment_model, heuristic_search]
data_tags: [result_files, code_appendix, template_outputs]
domain_tags: [UAV_tasking, smoke_screen, competition_submission]
pipeline_position: final_audit
input_type: decomposed optimization route and claimed external result files
output_type: risk checklist for global optimality and artifact traceability
---

# Decomposition and Artifact Verification Risk

## Applicable Conditions

适用于论文把高维全局优化拆成任务分配、分目标优化、局部搜索等多个阶段，并且最终结果依赖附件、代码或外部表格交付的情形。

## Unsuitable Conditions

不适用于有严格解析最优解、完整结果表在正文中展示、且代码数据全部可复现的简单问题。若不存在外部交付文件，也不需要强调附件核验风险。

## Reusable Parts

- 检查分解后的子目标是否与原始全局目标一致。
- 检查任务分配是否可能排除了更优的联合策略。
- 检查论文正文、附件模板、实际结果文件三者字段是否一致。
- 对扫描论文或图片型论文，要标注无法逐行检索和代码复核的限制。

## Non-Reusable Parts

- 本题缺少论文实际提交 `result*.xlsx` 的风险来自当前训练样本，不应自动套到其他样本。
- 本题的任务分配风险与多无人机多导弹结构相关，其他领域需重新识别耦合关系。
- 不能因为使用启发式算法就直接判定论文错误，只能标注最优性风险。

## Recommended Combinations

与“模型接口审计”“官方结果模板字段映射”“数值稳定性验证”组合。

## Risk of Blind Imitation

高。最常见误用是看到分层优化效果不错，就忽略原问题的联合约束；或只读正文结果，不核对附件和代码可复现性。

## Reproduction Suggestions

审查时建立三项清单：全局目标是否被保持、分解接口是否丢信息、交付文件是否可读取并与论文结果一致。任何一项无法确认，都应在结论中降置信度。
