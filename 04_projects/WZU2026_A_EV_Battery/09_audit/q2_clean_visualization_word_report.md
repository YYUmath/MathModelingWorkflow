# 第二问可视化与 Word 导出说明

生成时间：2026-05-10。

## 可视化清单

| 图件 | 路径 | 作用 | 支撑结论 |
|---|---|---|---|
| 图 1 两种场景下容量与综合目标得分关系 | `06_figures/q2_clean_fig1_objective_score.png` | 展示容量增加并不必然提高第二问综合目标得分 | 城市场景高分方案集中在较小容量附近，长途场景高分方案集中在约 95 kWh 附近 |
| 图 2 中型 SUV 样车合规容量区间 | `06_figures/q2_clean_fig2_suv_capacity_intervals.png` | 展示政策合规、城市通勤、长途出行和双场景联合约束下容量区间变化 | 长途出行需求将容量下界抬高到约 92.63 kWh |
| 图 3 两种场景最优方案的目标分解 | `06_figures/q2_clean_fig3_optimum_decomposition.png` | 展示续航需求、政策合规、轻量化和经济性四个目标的得分差异 | 两种场景的容量差异来自多目标折中，而不是单一合规条件 |

## Word 输出

- 输出文件：`08_paper/q2_clean_paper_section.docx`
- 导出脚本：`05_code/export_q2_clean_word.py`
- Word 原生公式对象数：15
- 嵌入图片数：3
- 嵌入结果表：3
- 公式转换失败数：0

## 复现命令

```powershell
python 04_projects/WZU2026_A_EV_Battery/05_code/q2_clean_solver.py
python 04_projects/WZU2026_A_EV_Battery/05_code/export_q2_clean_word.py
```

## 说明

第二问 Word 采用 `latex2mathml` 与 Microsoft Office `MML2OMML.XSL` 转换公式，因此公式为 Word 原生可编辑对象，不是图片。图表仍由 `q2_clean_solver.py` 可复现生成。
