# 第二问公式逐式核查报告

核查时间：2026-05-10。

## 核查对象

- `08_paper/q2_clean_paper_section.md`
- `05_code/export_q2_clean_word.py`
- `08_paper/q2_clean_paper_section_formula_checked.docx`
- 对照代码：`05_code/q2_clean_solver.py`、`05_code/q1_clean_solver.py`

## 发现并修正的问题

| 序号 | 原公式或表述 | 问题 | 修正结果 |
|---|---|---|---|
| 1 | `R_s=100 eta x/E_s` | 与代码不完全一致，代码中场景续航包含 `chi_s` 场景可达折减系数 | 改为 `R_s=100 chi_s eta x/E_s` |
| 2 | 符号表未列出 `chi_s` | 公式新增或代码实际使用的变量未定义 | 增加 `chi_s`：场景可达折减系数 |
| 3 | `eta` 只写作常量 | 代码中 `eta` 由容量和能量密度共同决定 | 补充说明 `eta=eta(x,e_b)` |
| 4 | `max(F_R,F_E,F_L,F_C)` | 容易被理解为取四个目标中的最大标量，而不是多目标规划 | 改为 `max_{e_b,m_b,L} F=(F_R,F_E,F_L,F_C)` |
| 5 | 约束组未显式写出 `E_lim=E_lim(CM)` | 政策合规约束缺少电耗限值与整备质量的接口 | 在约束组中补充 `E_lim=E_lim(CM)` |
| 6 | 约束组只写 `R_s>=D_s` | 未体现第二问实际采用的场景电耗和 `chi_s` 折减 | 改为 `R_s=100 chi_s eta x/(rho_s E_cert)>=D_s` |
| 7 | 约束组未写容量枚举范围 | 代码中存在 `x in [40,130]` 的容量范围筛选 | 补充 `x in [x_min,x_max]` |
| 8 | Word 中 `F_R=exp[-((u_s-u_s^0)/sigma_s)^2]` 排版异常 | `exp` 函数、方括号和 `u_s^0` 上下标组合在 OMML 中显示不稳定 | 改为等价形式 `F_R=e^{-((u_s-u_s^0)/sigma_s)^2}`，并写作 `u_s^{0}` |

## 逐式核查结论

| 公式 | 结论 |
|---|---|
| `x=e_b m_b/1000` | 正确，与代码 `capacity_from_decision` 一致 |
| `CM=CM_b+m_b-m_b0-L` | 正确，与代码 `curb_mass_from_decision` 一致 |
| `E_cert=E_cert,b+gamma(CM-CM_b)/100` | 正确，与代码 `certified_consumption` 一致 |
| `m_E=E_lim-E_cert` | 正确，与政策合规裕度计算一致 |
| `E_s=rho_s E_cert` | 正确，与代码 `scenario_consumption` 一致 |
| `R_s=100 chi_s eta x/E_s` | 修正后正确，与代码 `scenario_range_km` 一致 |
| `u_s=(R_s-D_s)/D_s` | 正确，与续航冗余率定义一致 |
| `F_R=e^{-((u_s-u_s^0)/sigma_s)^2}` | 正确，与代码 `range_need_score` 一致；新版 Word 采用该稳定排版形式 |
| `g_E=(E_lim-E_cert)/E_lim` | 正确，与第一问 `g_E` 定义一致 |
| `F_E=(g_E-g_E^min)/(g_E^max-g_E^min)` | 正确，对应 `normalize_positive(g_E)` |
| `F_L=L/L_max` | 正确，对应轻量化得分 |
| `C=c_bx+c_LL` | 正确，对应 `cost_yuan` |
| `F_C=(C^max-C)/(C^max-C^min)` | 正确，对应 `normalize_negative(cost_yuan)` |
| `S=w_RF_R+w_EF_E+w_LF_L+w_CF_C` | 正确，对应 `q2_score` |

## Word 核验

- 新版 Word：`08_paper/q2_clean_paper_section_formula_checked_v2.docx`
- OMML 公式对象数：19
- 嵌入图片数：3
- 公式转换失败数：0

## 说明

原文件 `q2_clean_paper_section.docx` 在导出时被占用，未强行覆盖；修正公式后的 Word 另存为 `q2_clean_paper_section_formula_checked.docx`。
用户反馈 `F_R` 公式在 Word 中仍有排版错误后，已进一步将该公式改为指数形式，并另存为 `q2_clean_paper_section_formula_checked_v2.docx`。
