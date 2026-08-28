# 复现与编译说明

工作目录为项目根目录 `D:/MathModelingWorkflow`。

## 结果复现

```powershell
python 04_projects/APMCM2026_B_Chip_Thermal_Optimization/11_question_deliverables/Q2/v2/05_core_code/run_stage6_8_feasibility.py
python 04_projects/APMCM2026_B_Chip_Thermal_Optimization/11_question_deliverables/Q2/v2/05_core_code/audit_q2_prediction_realism.py
```

正式复现时应使用项目原始数据目录，并保持随机种子 `20260613`、8 次重复 5 折交叉验证以及相同的候选模型集合。若运行环境缺少依赖，应先报告并征得用户同意，不得静默换用低质量算法或省略验证。

## LaTeX 编译

```powershell
cd 04_projects/APMCM2026_B_Chip_Thermal_Optimization/11_question_deliverables/Q2/v2/02_paper
xelatex -interaction=nonstopmode -halt-on-error 问题二_论文正文与建模算法补充说明.tex
xelatex -interaction=nonstopmode -halt-on-error 问题二_论文正文与建模算法补充说明.tex
```

连续编译两次用于解析交叉引用。当前版本已通过该命令并生成 11 页 PDF。

## Word 公式规则

当前 Word 文件使用原生可编辑 OMML 公式，并以 LaTeX 文件作为公式语义源。MathType 自动化试验没有生成可验证的 MathType OLE 公式，因此尚未批准为统一后端；详见 `07_audit/mathtype_backend_trial.md`。

