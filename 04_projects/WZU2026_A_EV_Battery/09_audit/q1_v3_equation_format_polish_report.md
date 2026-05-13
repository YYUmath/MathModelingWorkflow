# 问题一 Word 公式排版修订报告

修订时间：2026-05-09

用户指出 `q1_v3_problem1_paper_level_full_model.docx` 中公式排版未达到论文级别。已针对公式排版重新导出：

- `08_paper/q1_v3_problem1_paper_level_equation_polished.docx`

## 1. 本次修订内容

1. 将原先“居中等宽文本公式”改为“无边框两列表格公式块”：
   - 左侧公式居中；
   - 右侧公式编号右对齐；
   - 公式字体改为 `Cambria Math`；
   - 正文、表格和算法步骤不混入公式编号。
2. 公式编号自动生成，共识别并生成 40 个编号公式：
   - 起始编号：`(1)`；
   - 结束编号：`(40)`。
3. 伪代码保持为普通算法步骤，共 6 行，不作为公式编号。
4. 输出文档仍保留：
   - 4 张正式表格；
   - 4 张可视化图；
   - 完整模型建立内容。

## 2. 自动检查结果

`q1_v3_problem1_paper_level_equation_polished.docx`：

- 图片数：4
- 结果与指标表格：4
- 编号公式块：40
- 伪代码步骤：6

## 3. Word 原生公式转换尝试

已尝试使用 Microsoft Word COM 将公式块转换为 Word 原生公式对象，并新建脚本：

- `05_code/convert_q1_v3_formulas_to_word_equations.ps1`

检测结果：

- Word COM 可用；
- 识别到 40 个公式块；
- 自动转换为原生公式对象失败，原因是当前线性公式中含有下划线变量、分段表达、多行文本和非 Word 线性公式语法，Word 的 `OMaths.BuildUp()` 无法稳定解析。

因此，不建议使用自动生成的 `native_equations` 版本作为正式稿；当前建议使用：

- `08_paper/q1_v3_problem1_paper_level_equation_polished.docx`

## 4. 后续人工精修建议

若最终提交模板强制要求 Word 原生公式对象，建议人工在 Word 中将核心公式逐条重排为公式对象，优先处理：

1. GB 36980.1-2025 分段限值函数；
2. 合规裕度 `m_E`、`r_E`、`q_E`；
3. 临界容量和临界整备质量裕度；
4. 容量--能量密度--整备质量耦合式；
5. 综合裕度 `H`；
6. 多目标规划模型。

如果最终模板只要求论文可读性和统一编号，当前 `equation_polished` 版已优于此前的等宽文本公式版。
