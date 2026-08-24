# prediction_view.md

本文件是任务类型索引视图，不是互斥分类仓库。

同一篇 Case Study 或同一张 Knowledge Card 可以同时出现在多个视图中。

## 索引记录格式

| ID | 标题 | 来源 | task_tags | model_tags | 适用场景 | 硬套风险 |
|---|---|---|---|---|---|---|
| CUMCM_2023_C_retail_transaction_daily_panel | Retail Transaction Daily Panel | [card](../02_knowledge_cards/data_processing/CUMCM_2023_C_retail_transaction_daily_panel.md); [case](../01_case_studies/CUMCM_2023_C_case_study.md) | data_cleaning; daily_aggregation; retail_panel | natural_join; time_series_panel; discount_return_handling | 交易流水需要转成日级预测/决策面板 | 未处理退货、折扣和异常加成率就直接预测 |
| CUMCM_2023_C_category_newsvendor_elastic_pricing | Category Newsvendor Elastic Pricing | [card](../02_knowledge_cards/model_modules/CUMCM_2023_C_category_newsvendor_elastic_pricing.md); [pipeline](../03_pipeline_patterns/perishable_retail_demand_pricing_replenishment_pipeline.md) | category_planning; pricing_replenishment; profit_maximization | price_elastic_demand; cost_prediction; newsvendor_model | 预测需求和成本后进入补货定价优化 | 只比较预测精度，不审计决策接口 |
| CUMCM_2023_C_black_box_forecast_optimizer_pitfall | Black-Box Forecast Optimizer Pitfall | [card](../02_knowledge_cards/pitfalls/CUMCM_2023_C_black_box_forecast_optimizer_pitfall.md); [guidance](../07_official_guidance/CUMCM_2023_C_official_guidance_note.md) | forecast_misuse; model_validity; pricing_replenishment | LSTM; Prophet; PSO; NSGA_II | 预测模型和优化算法连用时的前置审查 | 算法堆叠但没有需求-价格-利润接口 |
| HuaShuCup2026_C_predict_then_service_feasible_dispatch | Predict Then Service-Feasible Dispatch | [card](../02_knowledge_cards/model_modules/HuaShuCup2026_C_predict_then_service_feasible_dispatch.md); [case](../01_case_studies/HuaShuCup2026_C_compute_power_coordination_project_case.md) | time_series_forecasting; task_scheduling; version_lock | gradient_boosting; baseline_comparison; two_stage_list_scheduling | 预测与任务硬可行性必须分层，正式数值需锁定版本 | 只因主模型相对最好就忽略绝对误差和下游影响 |
| HuaShuCup2026_C_award_without_evidence_closure_pitfall | Award Without Evidence Closure Pitfall | [card](../02_knowledge_cards/pitfalls/HuaShuCup2026_C_award_without_evidence_closure_pitfall.md) | result_validation; award_paper_review | prediction_error; version_lock | 获奖论文进入预测知识库前的误差与版本复核 | 用奖项替代误差可接受性检查 |
