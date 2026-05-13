# 问题一重新排版与公式对象核验报告

记录时间：2026-05-10

## 输出文件

- `08_paper/q1_problem1_structured_omml_final.docx`
- `08_paper/q1_problem1_mathtype_final_source.docx`

## 排版处理

1. 重新组织问题一 Word 结构：
   - 问题分析
   - 模型假设
   - 符号说明
   - 模型建立
   - 模型求解
   - 结果与可视化分析
   - 小结与局限
2. 统一正文格式：
   - 中文宋体，英文 Times New Roman
   - 正文 10.5 磅
   - 1.25 倍行距
   - 首行缩进
3. 统一公式格式：
   - 公式居中
   - 公式编号右对齐
   - 使用无边框两列表格固定公式与编号位置
4. 统一表格和图：
   - 保留 4 张问题一可视化图
   - 保留推荐容量、合规裕度、综合裕度等关键结果表

## 公式对象处理

本轮未继续使用 MathType 批量宏转换整篇文档。原因是 MathType 的 `MTTeXToggle.DlgMain` 在单公式测试中可以生成 `Equation.DSMT4` 对象，但在整篇 Word 自动批量转换中仍会触发 Visual Basic 错误窗口，导致流程不稳定。

最终采用稳定方案：

1. 用 LaTeX 表达论文公式；
2. 使用 `latex2mathml` 转为 MathML；
3. 使用 Office 自带 `MML2OMML.XSL` 转为 OMML；
4. 将 OMML 写入 docx，生成 Word 原生结构化公式对象。

## 自动核验结果

对 `q1_problem1_structured_omml_final.docx` 的自动核验结果为：

- docx 内部 `<m:oMath>` 数量：29
- Word COM 读取 `OMaths.Count`：29
- Word COM 读取 `InlineShapes.Count`：4
- Word COM 读取 `Tables.Count`：10

说明该文档中的公式为 Word 原生公式对象，且 4 张图片均被正常嵌入。

## 结论

`q1_problem1_structured_omml_final.docx` 是当前建议使用的问题一重新排版版本。它不依赖 MathType 批量宏，稳定性高于 MathType 自动转换稿；后续若需要，可在 Word 中用 MathType 手工编辑少量公式，但不建议再用宏批量转换整篇文档。
