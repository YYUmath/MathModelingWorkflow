# evaluation_view.md

本文件是任务类型索引视图，不是互斥分类仓库。

同一篇 Case Study 或同一张 Knowledge Card 可以同时出现在多个视图中。

## 索引记录格式

| ID | 标题 | 来源 | task_tags | model_tags | 适用场景 | 硬套风险 |
|---|---|---|---|---|---|---|
| CUMCM_2024_B_expected_profit_decision_enumeration | Expected-Profit Decision Enumeration | [card](../02_knowledge_cards/model_modules/CUMCM_2024_B_expected_profit_decision_enumeration.md); [case](../01_case_studies/CUMCM_2024_B_case_study.md) | decision_enumeration; expected_profit; inspection_strategy; disassembly_strategy | finite_strategy_enumeration; expected_value | 小规模生产检测/拆解决策需要按经济指标选方案 | 没有先定义利润口径就比较策略 |
| CUMCM_2024_B_decision_basis_indicator_reporting | Decision Basis And Indicator Reporting | [card](../02_knowledge_cards/writing/CUMCM_2024_B_decision_basis_indicator_reporting.md); [presentation note](../07_official_guidance/source_packets/CUMCM_2024_B_presentation_note.md) | decision_reporting; indicator_definition; result_table | expected_profit; strategy_table | 需要给出决策依据和指标结果的竞赛论文 | 把不同利润定义混在一张表里 |
| CUMCM_2023_C_item_selection_service_level_optimization | Item Selection Service-Level Optimization | [card](../02_knowledge_cards/model_modules/CUMCM_2023_C_item_selection_service_level_optimization.md); [case](../01_case_studies/CUMCM_2023_C_case_study.md) | item_selection; mixed_integer_decision; service_level | binary_selection; category_service_level; VIKOR_author_choice | 单品组合需要兼顾收益、品类需求和多样性约束 | 只按销量排序，忽略替代/互补和服务水平 |
