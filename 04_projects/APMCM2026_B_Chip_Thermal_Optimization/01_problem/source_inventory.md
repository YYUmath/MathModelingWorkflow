# 源文件清单与完整性记录

访问日期：2026-06-13

原始题包根目录：

`E:\亚太杯\2026年第十六届APMCM 亚太地区大学生数学建模竞赛（中文赛项）赛题发布\B题 高性能芯片热管理系统的优化问题`

| 文件 | 来源角色 | SHA-256 |
|---|---|---|
| B题 高性能芯片热管理系统的优化问题.pdf | 题面 | `31CE5CF81EB2A2AF697FCA04C6E39EA3AE444F9B736DDFDA21CF2CCED242A81B` |
| 附件 1：芯片歧管式微通道热管理系统结构参数说明(3).pdf | 结构、材料、工况与边界条件 | `D9E6B3F1544C3B868ABC94436BF9C18BA0EA5A7724F54CDCFA373068CC068210` |
| 附件 2：不同结构参数下无量纲的热阻、压降和温度非均匀性结果数据.xlsx | 84 组结构-性能样本 | `49EDAF3A4D8E8CE58093790724340BD29F0A1AC083DEF122E4AB5F360A578409` |
| Design and intelligent optimization of TSV-based embedded microchannel heatsinks in 2.5D Packaging.pdf | 题包参考论文 [1] | `2D8CB76816630541097884C50082168BD3C42D7D6903B4EA518D55DC4D1BE97F` |
| Hot-Trim_Thermal_and_Reliability_Management_for_Commercial_Multicore_Processors_Considering_Workload_Dependent_Hot_Spots.pdf | 题包参考论文 [2] | `8AE8F0647A45937B51DAA0877E933BB748C04744D666F7DEE2A167D6226A39F8` |
| Integrated manifold microchannels and near-junction cooling for enhanced thermal management in 3D heterogeneous packaging technology.pdf | 题包参考论文 [3] | `73E3E01543F27A832CC868421195B443EAE1B014329888A325DB55BD88BD58A0` |

## 数据附件核验

- 工作表：`Sheet1`
- 有效区域：`A1:G86`
- 样本数：84
- 输入变量：针肋宽度比、歧管深高比、单个歧管单元内沿流向的针肋排数
- 输出指标：无量纲热阻、无量纲压降、无量纲温度非均匀性
- 缺失值：0
- 重复结构组合：0
- 特殊基线：4 个无针肋样本，针肋宽度比和针肋排数均为 0

## 数据取值域

| 变量或指标 | 最小值 | 最大值 | 离散取值或说明 |
|---|---:|---:|---|
| 针肋宽度比 | 0 | 0.3 | `0` 为无针肋基线；有针肋取 `0.1, 0.15, 0.2, 0.3` |
| 歧管深高比 | 3 | 4.5 | `3, 3.5, 4, 4.5` |
| 针肋排数 | 0 | 10 | `0` 为无针肋基线；有针肋取 `2, 4, 6, 8, 10` |
| 无量纲热阻 | 0.721922 | 0.773783 | 越小越优 |
| 无量纲压降 | 0.076688 | 0.204048 | 越小越优 |
| 无量纲温度非均匀性 | 0.774010 | 0.873100 | 越小越优 |

## 待核验定义

- 三项无量纲指标的原始量定义、归一化基准和量纲恢复方式。
- 附件 1 图示中未被文字提取完整的几何尺寸与固定结构参数。
- 84 个样本是否均来自同一数值仿真设置，以及仿真误差、网格无关性和重复性信息。

