# MathType Word 公式后端试验记录

## 试验目的

验证能否将 LaTeX 公式稳定、批量地转换为 Word 中可继续由 MathType 编辑的公式对象，并据此决定是否统一后续 Word 公式规则。

## 环境与试验

- 已检测到 MathType 主程序和 Word 启动加载项。
- 已检测到 `Equation.DSMT4`、`Equation.DSMT36` OLE 类注册。
- 使用 Word VBA 命令 `MTCommand_TeXToggle` 对试验文档执行转换。
- 试验文件保存在项目 `09_audit/mathtype_backend_trial/`，测试脚本为 `05_code/test_mathtype_backend.ps1`。

## 结果

- 转换后 MathType OLE 对象数：0。
- 转换后 Word OMML 对象数：0。
- 输入公式仍为普通 TeX 文本。
- 宏调用耗时过长，随后在正式 Word 原生导出中加载项仍出现长时间阻塞。

## 决策

本试验不合格，不能据此把 MathType 写成统一公式后端。当前规则继续采用“Word 原生可编辑 OMML + LaTeX 语义源”；不使用公式截图或不可编辑图片。只有在后续建立可重复、可统计对象数量、可逐页渲染且无阻塞的 MathType 转换链后，才重新评估统一规则。

