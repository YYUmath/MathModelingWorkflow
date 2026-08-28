from pathlib import Path

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_ALIGN_VERTICAL, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt


OUT = Path(__file__).with_name("AI工具使用详情_官方附录草案.docx")


def set_run_font(run, name="宋体", size=10.5, bold=False):
    run.font.name = name
    run.font.size = Pt(size)
    run.font.bold = bold
    run._element.rPr.rFonts.set(qn("w:eastAsia"), name)


def set_cell(cell, text, *, bold=False, align=WD_ALIGN_PARAGRAPH.LEFT, size=9):
    cell.text = ""
    p = cell.paragraphs[0]
    p.alignment = align
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.line_spacing = 1.05
    r = p.add_run(str(text))
    set_run_font(r, "宋体", size, bold)
    cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
    tc_pr = cell._tc.get_or_add_tcPr()
    tc_mar = OxmlElement("w:tcMar")
    for side in ("top", "start", "bottom", "end"):
        elem = OxmlElement(f"w:{side}")
        elem.set(qn("w:w"), "80")
        elem.set(qn("w:type"), "dxa")
        tc_mar.append(elem)
    tc_pr.append(tc_mar)


def set_table_widths(table, widths_cm):
    table.autofit = False
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl_pr = table._tbl.tblPr
    tbl_w = tbl_pr.first_child_found_in("w:tblW")
    if tbl_w is None:
        tbl_w = OxmlElement("w:tblW")
        tbl_pr.append(tbl_w)
    tbl_w.set(qn("w:w"), str(int(sum(widths_cm) / 2.54 * 1440)))
    tbl_w.set(qn("w:type"), "dxa")
    for row in table.rows:
        for i, width in enumerate(widths_cm):
            row.cells[i].width = Cm(width)


def add_table(doc, headers, rows, widths):
    table = doc.add_table(rows=1, cols=len(headers))
    table.style = "Table Grid"
    set_table_widths(table, widths)
    for i, header in enumerate(headers):
        set_cell(table.rows[0].cells[i], header, bold=True,
                 align=WD_ALIGN_PARAGRAPH.CENTER, size=9)
    tr_pr = table.rows[0]._tr.get_or_add_trPr()
    header = OxmlElement("w:tblHeader")
    header.set(qn("w:val"), "true")
    tr_pr.append(header)
    for row in rows:
        cells = table.add_row().cells
        for i, value in enumerate(row):
            center = i == 0 or (len(row) <= 5 and i in {1, 3, 4})
            set_cell(cells[i], value, align=WD_ALIGN_PARAGRAPH.CENTER if center else WD_ALIGN_PARAGRAPH.LEFT)
    doc.add_paragraph()
    return table


def add_heading(doc, text, level=1):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(7 if level == 1 else 4)
    p.paragraph_format.space_after = Pt(5)
    r = p.add_run(text)
    set_run_font(r, "黑体", 12 if level == 1 else 11, True)
    return p


def add_body(doc, text, *, indent=False):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.line_spacing = 1.25
    if indent:
        p.paragraph_format.first_line_indent = Cm(0.74)
    r = p.add_run(text)
    set_run_font(r, "宋体", 10.5)
    return p


def main():
    doc = Document()
    section = doc.sections[0]
    section.page_width, section.page_height = Cm(21), Cm(29.7)
    section.top_margin = Cm(2.54)
    section.bottom_margin = Cm(2.54)
    section.left_margin = Cm(2.54)
    section.right_margin = Cm(2.54)

    styles = doc.styles
    styles["Normal"].font.name = "宋体"
    styles["Normal"]._element.rPr.rFonts.set(qn("w:eastAsia"), "宋体")
    styles["Normal"].font.size = Pt(10.5)

    title = doc.add_paragraph()
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    title.paragraph_format.space_after = Pt(14)
    run = title.add_run("AI 工具使用详情")
    set_run_font(run, "黑体", 16, True)

    add_body(
        doc,
        "本附录依据《“华数杯”大学生数学建模竞赛人工智能工具使用章程》第十四条编制。"
        "提交前，参赛队应根据实际会话记录、最终代码和最终论文逐项核对；未实际发生的内容应删除，不得补写或夸大。",
        indent=True,
    )

    add_heading(doc, "一、所用 AI 工具名称和版本")
    add_table(doc,
        ["序号", "AI 工具名称", "版本/型号", "开发机构/公司", "使用日期"],
        [["1", "Codex", "GPT-5", "OpenAI", "2026-08-07—2026-08-10"]],
        [0.9, 2.4, 2.0, 2.6, 4.0],
    )
    add_body(doc, "说明：上述型号以本次会话标识为准。若最终提交所用平台导出记录显示为更具体或不同的型号，应以平台记录替换本表、代码注释和参考文献中的型号，三处保持一致。")

    add_heading(doc, "二、具体使用目的和环节")
    add_table(doc,
        ["序号", "使用环节（论文章节）", "使用目的", "使用的 AI 工具"],
        [
            ["1", "题意理解、附件说明核对", "提取附件中各问数据范围、时序划分、SOC 终端约束及输出要求，形成核对清单。", "Codex"],
            ["2", "问题一：需求预测与基础调度", "协助检查预处理必要性、训练—验证—重训练划分、预测模型筛选与延迟敏感任务约束的代码实现。", "Codex"],
            ["3", "问题二：碳感知任务调度", "协助审查 GridPurchase 与 GridCharge 的口径分离、任务迁移/移时约束及指标可视化。", "Codex"],
            ["4", "问题三：储能协同优化", "协助检查多目标锚点、终端 SOC 可行性、充放电退化处理及基线—优化方案对比。", "Codex"],
            ["5", "问题四：联合协调与情景分析", "协助检查碳预算、价格和新能源扰动情景、任务侧复核策略及结果图表的一致性。", "Codex"],
            ["6", "全文图表、模型检验与文字组织", "协助调整图表清晰度、字体与标注，梳理稳定性分析框架，并提供章节结构与语言润色建议。", "Codex"],
        ],
        [0.8, 3.4, 7.2, 2.1],
    )

    add_heading(doc, "三、关键交互记录")
    add_table(doc,
        ["序号", "关键提示词（概述）", "AI 回复要点（概述）", "参赛队处理原则"],
        [
            ["1", "“重新读一遍问题 C 的附件一，确保不偏离官方。”", "归纳各问指定数据、时段划分、SOC 约束、指标口径和结果展示要求。", "以原始附件逐项复核；附件原文优先于 AI 概述。"],
            ["2", "“基础算力调度模型不合格；还要检查是否用到了全部条件。”", "指出实时推理任务应满足到达即开工和最大网络时延约束，批量/训练任务应满足最晚完成时刻，并建议重建基础调度模型。", "参赛队否决原有不合理模型，独立重建约束和目标后复跑。"],
            ["3", "“预测模型选择应该先对数据统计分析，再进行模型比较。”", "给出周期性分析、候选模型预筛、验证集比较、最终重训练及独立测试的流程建议。", "以实际统计、验证结果和官方规定的时段为准；不采纳无实证支撑的候选模型。"],
            ["4", "“GridPurchase 与 GridCharge 必须拆开，这个问题真实吗？”", "提醒按附件口径将供负荷购电与储能充电购电拆分，避免固定储能充电被错误扣减。", "参赛队依据附件定义修正变量、功率平衡式和程序。"],
            ["5", "“问题三模型最终修改建议是否真实存在？”", "建议统一锚点的次级优化规则、对所有方案一致处理充放电退化，并增加附件基线与可行优化方案的指标对比。", "参赛队对照附件要求核实后修改；不满足终端 SOC 的附件基线仅作状态对照。"],
            ["6", "“按照图片里的意思进行稳定性分析。”", "提供预测稳健性和优化稳健性的扰动实验框架。", "全部扰动结果由固定输入、固定随机种子和可复跑程序生成；无结果不写结论。"],
        ],
        [0.8, 3.3, 6.6, 2.8],
    )

    add_heading(doc, "四、采纳和人工修改情况")
    add_table(doc,
        ["序号", "AI 生成内容概述", "是否采纳", "人工修改情况说明"],
        [
            ["1", "附件要求与建模条件清单", "部分采纳", "队员逐条回查官方题目、附件和数据字段；以原文为最终依据。"],
            ["2", "问题一早期基础调度模型", "未直接采纳", "队员发现 GPU 利用率异常和任务时序假设偏离题意后，否决早期模型并重建两阶段调度约束。"],
            ["3", "问题一预测候选模型与比较流程", "部分采纳", "队员要求先完成统计与周期性分析，再以验证集结果筛选模型；最终结果由重训练和独立测试生成。"],
            ["4", "问题二碳调度程序审查建议", "部分采纳", "队员依据附件定义拆分 GridPurchase 和 GridCharge，并复核任务、PUE、迁移时延与新能源利用率计算。"],
            ["5", "问题三多目标与储能建模审查建议", "部分采纳", "队员统一锚点的次级优化规则，补充基线—优化对照；对不满足终端 SOC 的附件基线明确仅作状态参照。"],
            ["6", "问题四场景与策略表达建议", "部分采纳", "队员仅保留经程序复算、与扰动定义一致的情景结论；不使用无法由结果表和图表支持的表述。"],
            ["7", "论文段落和图表文字草稿", "部分采纳", "队员须按最终模型、数据、图表和计算结果重写并统一术语；不得将 AI 草稿直接作为完整论文提交。"],
        ],
        [0.8, 3.4, 1.8, 7.5],
    )

    add_heading(doc, "提交前核对", level=2)
    for number, item in enumerate([
        "删除与实际记录不符的提示词、用途和采纳情况；补入漏记的实际 AI 工具。",
        "确认核心创新点、模型建立、结果计算与讨论均由队员独立完成、复算和表述。",
        "将 AI 工具使用声明置于正文与参考文献之间，并将本附录置于论文附录中。",
        "在参考文献中列出所用 AI 工具；在每个 AI 辅助完成的提交代码文件开头添加 AI 辅助代码说明。",
        "对照最终提交版逐项检查模型、图表、表格、代码、附录和参考文献的一致性。",
    ], start=1):
        p = doc.add_paragraph(style="Normal")
        p.paragraph_format.left_indent = Cm(0.74)
        p.paragraph_format.first_line_indent = Cm(-0.55)
        p.paragraph_format.space_after = Pt(3)
        r = p.add_run(f"{number}.  {item}")
        set_run_font(r, "宋体", 10.5)

    doc.core_properties.title = "AI 工具使用详情"
    doc.core_properties.author = ""
    doc.save(OUT)
    print(OUT)


if __name__ == "__main__":
    main()
