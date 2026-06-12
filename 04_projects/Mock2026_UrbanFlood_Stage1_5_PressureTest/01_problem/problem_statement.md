# Mock 2026 Urban Flooding Problem Statement

## Source and Scope

This is a synthetic mathematical modeling pressure-test problem created for workflow validation. It is not an official contest problem and does not use real city operating data.

The problem is inspired by authoritative public guidance on urban drainage and flooding, including:

- 国务院办公厅《国务院办公厅关于加强城市内涝治理的实施意见》, accessed 2026-05-28, https://www.mee.gov.cn/zcwj/gwywj/202104/t20210426_830446.shtml
- 住房和城乡建设部、国家发展改革委、水利部《“十四五”城市排水防涝体系建设行动计划》, accessed 2026-05-28, https://www.mohurd.gov.cn/gongkai/zc/wjk/art/2022/art_17339_766316.html
- 住房和城乡建设部、中国气象局《城市暴雨强度公式编制和设计暴雨雨型确定技术导则》, accessed 2026-05-28, https://zjt.fujian.gov.cn/xxgk/zfxxgkzl/xxgkml/dfxfgzfgzhgfxwj/csjs_3792/201407/P020180612315406192824.pdf
- 住房城乡建设部《海绵城市建设技术指南--低影响开发雨水系统构建（试行）》, accessed 2026-05-28, https://www.mohurd.gov.cn/file/2022/20220801/7f6280a1-540e-4ab9-b519-ac2f9cf0b938.pdf

These sources are used only for background, professional constraints, and formula direction. They are not used as contest answers.

## Background

A medium-sized city has several recurring waterlogging points during short-duration heavy rainfall. The city wants to evaluate flood risk, understand rainfall-runoff and drainage capacity, and design an emergency drainage and traffic-control plan for a forecast storm.

The city is divided into six simplified drainage cells. Each cell has a catchment area, impervious ratio, ground depression storage, pipe drainage capacity, nearby pump capacity, population exposure, and road importance score.

## Synthetic Data Description

### Catchment and Exposure Data

| Cell | Area km2 | Impervious ratio | Ground storage 10^4 m3 | Pipe capacity m3/s | Pump capacity m3/s | Population 10^4 | Road importance 1-5 | Downstream |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| A old town | 1.20 | 0.78 | 1.8 | 4.5 | 1.0 | 3.8 | 5 | C |
| B commercial | 0.95 | 0.86 | 1.2 | 3.2 | 1.2 | 2.4 | 5 | C |
| C low junction | 1.50 | 0.72 | 2.0 | 5.0 | 2.5 | 4.5 | 5 | River |
| D residential | 1.10 | 0.65 | 2.4 | 3.8 | 0.8 | 3.0 | 3 | C |
| E park-sponge | 1.80 | 0.35 | 5.5 | 3.0 | 0.5 | 1.2 | 2 | River |
| F station hub | 0.75 | 0.90 | 0.9 | 2.6 | 1.5 | 1.8 | 5 | River |

### Forecast Rainfall Hyetograph

The following synthetic 3-hour storm is used for pressure testing. It is not a real forecast.

| Time min | Rainfall intensity mm/h |
|---:|---:|
| 0-30 | 22 |
| 30-60 | 48 |
| 60-90 | 86 |
| 90-120 | 65 |
| 120-150 | 35 |
| 150-180 | 18 |

### Emergency Resources

| Resource | Quantity | Capacity or effect | Deployment limit |
|---|---:|---|---|
| Mobile pump | 3 | 0.8 m3/s each | At most 1 per cell |
| Temporary barrier | 6 | Reduces underground-space inflow risk | Up to 2 per cell |
| Traffic control team | 4 | Can close/guide one road node | One team per high-risk cell |

## Questions

### Question 1: Waterlogging Risk Evaluation

Construct a risk evaluation model for the six cells under the forecast storm. The model should rank the cells and explain which factors dominate the risk.

Deliverables:

- Risk index for each cell.
- Risk grade: low, medium, high, or severe.
- Explanation of major risk drivers.

### Question 2: Rainfall-Runoff and Ponding Mechanism

Build a simplified rainfall-runoff and drainage balance model to estimate time-varying ponding volume and depth in each cell. Explain how impervious ratio, drainage capacity, pump capacity, and ground storage affect the result.

Deliverables:

- Formula or recurrence for runoff, drainage, storage, and ponding.
- Peak ponding time and maximum ponding depth for each cell.
- Sensitivity discussion for rainfall intensity and pipe capacity.

### Question 3: Emergency Drainage and Traffic-Control Optimization

Given the limited mobile pumps, barriers, and traffic-control teams, design a resource allocation plan to minimize severe-risk exposure and protect critical road nodes.

Deliverables:

- Decision variables and objective.
- Constraints for resource quantities, deployment limits, and drainage capacity.
- Recommended allocation plan.
- Explanation of why the plan is better than a simple high-population-first rule.

### Question 4: Scenario Comparison and Professional Recommendation

Compare three scenarios: no emergency action, drainage-resource allocation only, and drainage plus traffic-control allocation. Recommend a final plan and explain limitations.

Deliverables:

- Scenario comparison table.
- Expected reduction in high-risk exposure or road disruption.
- Final recommendation and rollback conditions if forecast rainfall exceeds the design scenario.
