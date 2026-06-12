# classification_view.md

本文件是任务类型索引视图，不是互斥分类仓库。

同一篇 Case Study 或同一张 Knowledge Card 可以同时出现在多个视图中。

## 索引记录格式

| ID | 标题 | 来源 | task_tags | model_tags | 适用场景 | 硬套风险 |
|---|---|---|---|---|---|---|
| CUMCM_2022_C_compositional_validity_clr_preprocessing | Compositional Validity And CLR Preprocessing | [card](../02_knowledge_cards/data_processing/CUMCM_2022_C_compositional_validity_clr_preprocessing.md); [case](../01_case_studies/CUMCM_2022_C_case_study.md) | compositional_data; preprocessing; classification | row_sum_audit; clr_transform; small_sample | 化学组成、比例数据进入分类或聚类前需要先审计闭合约束 | 直接对百分比做相关或距离分析 |
| CUMCM_2022_C_classification_clustering_sensitivity_validation | Classification And Clustering Sensitivity Validation | [card](../02_knowledge_cards/validation/CUMCM_2022_C_classification_clustering_sensitivity_validation.md); [pipeline](../03_pipeline_patterns/compositional_data_weathering_classification_pipeline.md) | classification; clustering; sensitivity_analysis | decision_tree; random_forest; k_means; perturbation_test | 小样本分类、聚类、未知样本判别需要稳定性检查 | 把训练集高准确率写成泛化性能 |
