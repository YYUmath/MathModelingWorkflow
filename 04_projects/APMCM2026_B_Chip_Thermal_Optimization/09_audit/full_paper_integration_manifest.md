# APMCM2026 B 全文整合清单

## 当前有效版本

| 问题 | 有效源文件 | 有效 PDF | 采用原因 |
|---|---|---|---|
| 问题一 | `08_paper/q1_closed_reduced_physical_model.tex` | `08_paper/q1_closed_reduced_physical_model.pdf` | 已按闭合降阶物理主模型重写，明确子模型边界 |
| 问题二 | `08_paper/q2_surrogate_model.tex` | `08_paper/q2_surrogate_model.pdf` | 已按“先映射关系、再拟合预测评估”的题目顺序修订 |
| 问题三 | `08_paper/q3_mixed_integer_multiobjective.tex` | `08_paper/q3_mixed_integer_multiobjective_final.pdf` | 已保持 `n` 为整数并给出混合变量多目标优化结果 |
| 问题四 | `08_paper/q4_weight_space_minimax_regret.tex` | `08_paper/q4_weight_space_minimax_regret.pdf` | 已补充三结构参数对权重变化的响应，并采用最小最大后悔判据 |
| 问题五 | `08_paper/q5_structural_robustness_condition_scenarios.tex` | `08_paper/问题五_敏感性与稳定性分析_简洁合规版.pdf` | 已改为简洁合规版，使用连续有界扰动、整数排数场景和条件性工况分析 |

## 已生成全文审阅稿

- 文件：`08_paper/APMCM2026_B_main_body_review_draft.pdf`
- 内容：按问题一至问题五顺序合并当前有效 PDF。
- 作用：用于全文逻辑、重复表述、术语一致性、摘要提炼和最终模板迁移前审查。
- 限制：该 PDF 只是主文审阅稿，不是官方提交模板；各问题仍保留独立标题和编号。

## 需要避免混用的旧版本

- Q2 旧版：`q2_surrogate_model_excellent_style.*`、`q2_surrogate_model_realism_final.*`、`q2_surrogate_model_visual_final.*`。
- Q4 旧版：`问题四_三结构参数权重响应最终版.pdf`、`问题四_应用场景权重敏感性与结构参数响应优化版.pdf` 等历史输出。
- Q5 旧版：`问题五_关键参数小范围扰动敏感性与稳定性分析.pdf`、`问题五_结构扰动稳定性与工况条件场景分析.pdf`。

## 摘要可用证据

| 问题 | 摘要可报告的核心证据 |
|---|---|
| Q1 | 建立结构参数到三项性能指标的闭合降阶物理关系；解释 `a`、`b`、`n` 的热流耦合机制 |
| Q2 | 三次岭响应面作为代理模型；严格分层检验下三项指标 nRMSE 约为 6.73%、3.68%、6.95% |
| Q3 | 综合最优结构为 `a=0.2175,b=4.5,n=5`，性能为 `R*=0.736848, Δp*=0.090311, U*=0.779378` |
| Q4 | 全权重空间中 `n=4` 场景占比约 53.58%；偏好鲁棒方案为 `a=0.225,b=4.5,n=6` |
| Q5 | `rho=3%` 时 Q3/Q4 压降最坏退化分别为 3.930% 和 4.184%；排数偏离一级使压降变化约 6.3%--6.8% |

## 下一步检查项

1. 全文统一符号表：确认 `R^*`、`\Delta p^*`、`U^*`、`a`、`b`、`n` 的命名一致。
2. 统一“深高比不外推”的表述，避免 Q1--Q5 中出现“越大越好”的残留句。
3. 将摘要审阅稿提交人工确认后，再迁移到最终论文模板。
4. 进入 Stage 12.5 前，需要先把主文迁入单一模板并统一编号。

