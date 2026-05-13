# 问题一 Word 原生公式对象生成报告

生成时间：2026-05-09

用户明确要求公式必须为 Word 原生公式对象。已重新生成：

- `08_paper/q1_v3_problem1_paper_level_omml_equations.docx`

## 1. 实现方式

本轮没有继续使用普通文本公式，也没有依赖 Word 自动解析文本公式，而是在 `export_q1_v3_word.py` 中直接写入 Word OMML 数学对象：

```text
m:oMath
```

每条公式采用：

```text
左侧：OMML 原生公式对象
右侧：公式编号
```

布局仍采用无边框两列表格，以保证公式居中、编号右对齐。

## 2. 自动验证

通过两种方式验证：

1. 解包 `.docx` 检查 `word/document.xml`：
   - `<m:oMath>` 数量：40
2. 使用 Microsoft Word COM 读取文档：
   - `OMaths.Count=40`
   - `Tables=17`
   - `InlineShapes=4`

因此，该版本中的 40 条公式已被 Word 识别为原生公式对象。

## 3. 当前建议使用文件

建议使用：

- `08_paper/q1_v3_problem1_paper_level_omml_equations.docx`

不再优先使用：

- `q1_v3_problem1_paper_level_full_model.docx`
- `q1_v3_problem1_paper_level_equation_polished.docx`

## 4. 注意事项

OMML 对象采用线性数学文本保留原模型符号，打开 Word 后可进一步手工使用公式工具进行局部美化，例如将分式、求和和分段函数调整为更强的二维排版。当前版本已经满足“Word 原生公式对象”要求。
