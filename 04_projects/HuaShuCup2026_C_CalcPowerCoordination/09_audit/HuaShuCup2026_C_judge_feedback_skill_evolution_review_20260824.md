# HuaShuCup 2026 C 评委反馈知识演化评审

2026-08-25 修订：用户明确指定获奖稿为团队当前最高写作与交付基线，演化顺序调整为“先对齐团队风格，再增量提升”。

## 1. Decision Summary

| Knowledge | Storage decision | Reason |
|---|---|---|
| 获奖不等于证据闭环 | 新增 pitfall card | 有论文页图、评委反馈和后续重构稿形成成对证据。 |
| 团队写作与交付主基线 | 新增 writing card 与 style profile | 用户明确要求先达到团队当前水平、适应团队风格，再进行提升。 |
| 预测误差可接受性与数值版本锁定 | 更新现有模型模块卡 | 与既有预测—调度接口直接相关。 |
| 启发式收敛证据与 solver 类型区分 | 更新验证/可视化卡 | 评委明确指出缺失，但规则必须区分 LNS、MILP 和 LP。 |
| 跨模块集中贡献表 | 更新可视化与写作卡 | 评委二直接指出联合方案贡献不直观。 |
| 终稿编辑残留页图扫描 | 更新写作卡 | 第 5 页提供直接负面证据。 |
| 全题 pipeline | 保持 candidate、evidence_count=1 | 评委意见仍来自同一案例，不能增加独立案例计数。 |

## 2. Skill Changes

本轮不直接修改 `.agents/skills/*/SKILL.md`、references、templates 或 checklists，而是在知识库建立用户批准的团队风格配置。原因：

1. 用户已经明确批准将本稿作为团队写作基线，但没有要求改变所有项目通用的 Skill 默认规则；
2. 团队风格配置应优先于本项目写作，却不应自动覆盖其他团队或官方优秀论文训练；
3. 先通过 profile、writing card 和 task view 实现可检索、可回滚的局部适配。

## 3. Future Skill Reference Candidates

| Skill | Proposed support-layer addition | Required additional evidence |
|---|---|---|
| `model-feasibility-tester` | heuristic convergence + multi-seed + exact-gap checklist | 至少一个独立启发式项目复现 |
| `model-validity-auditor` | award/result distinction and strategy re-computation gate | 另一个带外部评审的获奖案例 |
| `visualization-designer` | cross-module incremental contribution table | 至少两个多模块联合优化案例 |
| `chinese-paper-writer` | PDF residual scan and version-lock gate | 独立终稿前后对照或人工批准 |
| `chinese-paper-writer` | team-specific baseline-first, enhance-second routing | 下一篇真实章节的基线稿与增强稿人工对照 |

## 4. Do-Not-Promote List

- XGBoost、LNS、LP 和 epsilon 约束的具体组合；
- 31.69%、28.53%、迁移率、碳排和新能源利用率等项目数值；
- “一等奖论文语言”标签；
- “小规模精确枚举证明全量全局最优”；
- “同一方案下多目标天然一致”；
- 对评委所说“三种策略”的未经定位解释。
- 把本团队风格直接升级成其他团队通用或官方优秀论文风格规则。

## 5. Human Approval Boundary

当前已经建立团队级 style profile 与 writing card。若下一篇真实章节的成对评审证明该路由有效，再由用户决定是否把“团队基线稿—增强稿”写入 `chinese-paper-writer` 的正式 references/checklists；升级时需说明目标文件、证据数量、回滚方式和对其他项目的影响。
