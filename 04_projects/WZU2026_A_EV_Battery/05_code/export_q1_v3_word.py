"""Export a paper-level Word document for Question 1 v3.

The document is generated from the current Q1 v3 model and the reproducible
outputs produced by q1_v3_solver.py. The script deliberately creates a new Word
file instead of editing previous drafts.
"""

from __future__ import annotations

from html import escape
from pathlib import Path

import pandas as pd
from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
from docx.shared import Cm, Pt


PROJECT_ROOT = Path(__file__).resolve().parents[1]
PAPER_DIR = PROJECT_ROOT / "08_paper"
FIG_DIR = PROJECT_ROOT / "06_figures"
TABLE_DIR = PROJECT_ROOT / "07_tables"
OUTPUT_DOCX = PAPER_DIR / "q1_v3_problem1_paper_level_omml_equations.docx"


def set_run_font(run, east_asia: str = "宋体", latin: str = "Times New Roman", size: int = 10) -> None:
    run.font.name = latin
    run.font.size = Pt(size)
    run._element.rPr.rFonts.set(qn("w:eastAsia"), east_asia)


def set_paragraph_format(paragraph, first_line: bool = True) -> None:
    paragraph.paragraph_format.line_spacing = 1.25
    paragraph.paragraph_format.space_after = Pt(4)
    if first_line:
        paragraph.paragraph_format.first_line_indent = Pt(21)
    paragraph.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY


def add_body_paragraph(doc: Document, text: str) -> None:
    p = doc.add_paragraph()
    set_paragraph_format(p)
    run = p.add_run(text)
    set_run_font(run, size=10.5)


def add_formula(doc: Document, formula: str) -> None:
    """Add a native Word OMML equation with right-side numbering."""
    add_formula.counter += 1
    table = doc.add_table(rows=1, cols=2)
    table.autofit = True
    remove_table_borders(table)

    formula_cell = table.cell(0, 0)
    number_cell = table.cell(0, 1)
    formula_cell.width = Cm(14.0)
    number_cell.width = Cm(1.5)

    p_formula = formula_cell.paragraphs[0]
    p_formula.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_formula.paragraph_format.space_before = Pt(2)
    p_formula.paragraph_format.space_after = Pt(2)
    append_omml_equation(p_formula, formula)

    p_number = number_cell.paragraphs[0]
    p_number.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p_number.paragraph_format.space_before = Pt(2)
    p_number.paragraph_format.space_after = Pt(2)
    r_number = p_number.add_run(f"({add_formula.counter})")
    set_run_font(r_number, east_asia="Times New Roman", latin="Times New Roman", size=10.5)


add_formula.counter = 0


def append_omml_equation(paragraph, formula: str) -> None:
    """Append a native OMML math object to a paragraph.

    The formula text is stored inside an m:oMath element. Word opens it as a
    native equation object rather than as ordinary text. We use linear math text
    to preserve the exact model symbols and avoid bitmap equations.
    """
    safe_formula = escape(formula)
    xml = (
        f'<m:oMath {nsdecls("m")}>'
        f"<m:r><m:rPr><m:sty m:val=\"p\"/></m:rPr><m:t>{safe_formula}</m:t></m:r>"
        f"</m:oMath>"
    )
    paragraph._p.append(parse_xml(xml))


def add_formula_block(doc: Document, lines: list[str]) -> None:
    """Add a multi-line numbered formula block."""
    add_formula(doc, "\n".join(lines))


def add_algorithm_line(doc: Document, text: str) -> None:
    """Add an unnumbered algorithm line in a readable pseudocode style."""
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.left_indent = Cm(1.0)
    p.paragraph_format.space_after = Pt(1)
    run = p.add_run(text)
    set_run_font(run, east_asia="Consolas", latin="Consolas", size=9.5)


def add_algorithm_block(doc: Document, lines: list[str]) -> None:
    for line in lines:
        add_algorithm_line(doc, line)


def remove_table_borders(table) -> None:
    """Remove borders from a python-docx table."""
    tbl = table._tbl
    tbl_pr = tbl.tblPr
    borders = tbl_pr.first_child_found_in("w:tblBorders")
    if borders is None:
        borders = OxmlElement("w:tblBorders")
        tbl_pr.append(borders)
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        tag = "w:" + edge
        element = borders.find(qn(tag))
        if element is None:
            element = OxmlElement(tag)
            borders.append(element)
        element.set(qn("w:val"), "nil")


def add_heading(doc: Document, text: str, level: int) -> None:
    p = doc.add_heading(text, level=level)
    for run in p.runs:
        set_run_font(run, east_asia="黑体", latin="Times New Roman", size=14 if level == 1 else 12)


def add_caption(doc: Document, text: str) -> None:
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(8)
    run = p.add_run(text)
    set_run_font(run, east_asia="宋体", latin="Times New Roman", size=9)


def add_table_from_rows(doc: Document, headers: list[str], rows: list[list[object]], caption: str) -> None:
    add_caption(doc, caption)
    table = doc.add_table(rows=1, cols=len(headers))
    table.style = "Table Grid"
    header_cells = table.rows[0].cells
    for idx, header in enumerate(headers):
        header_cells[idx].text = header
    for row in rows:
        cells = table.add_row().cells
        for idx, value in enumerate(row):
            cells[idx].text = str(value)
    for row in table.rows:
        for cell in row.cells:
            for paragraph in cell.paragraphs:
                paragraph.paragraph_format.space_after = Pt(0)
                for run in paragraph.runs:
                    set_run_font(run, size=9)


def add_picture_with_caption(doc: Document, path: Path, caption: str, width_cm: float = 14.5) -> None:
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.add_run().add_picture(str(path), width=Cm(width_cm))
    add_caption(doc, caption)


def set_document_style(doc: Document) -> None:
    section = doc.sections[0]
    section.top_margin = Cm(2.54)
    section.bottom_margin = Cm(2.54)
    section.left_margin = Cm(2.8)
    section.right_margin = Cm(2.8)

    styles = doc.styles
    normal = styles["Normal"]
    normal.font.name = "Times New Roman"
    normal.font.size = Pt(10.5)
    normal._element.rPr.rFonts.set(qn("w:eastAsia"), "宋体")


def add_page_number(section) -> None:
    footer = section.footer
    paragraph = footer.paragraphs[0]
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = paragraph.add_run()
    fld_char1 = OxmlElement("w:fldChar")
    fld_char1.set(qn("w:fldCharType"), "begin")
    instr_text = OxmlElement("w:instrText")
    instr_text.set(qn("xml:space"), "preserve")
    instr_text.text = "PAGE"
    fld_char2 = OxmlElement("w:fldChar")
    fld_char2.set(qn("w:fldCharType"), "end")
    run._r.append(fld_char1)
    run._r.append(instr_text)
    run._r.append(fld_char2)


def main() -> None:
    PAPER_DIR.mkdir(parents=True, exist_ok=True)
    add_formula.counter = 0

    rec = pd.read_csv(TABLE_DIR / "q1_v3_recommended_capacity.csv")
    city = rec[rec["scenario"] == "city"].iloc[0]
    long = rec[rec["scenario"] == "long"].iloc[0]

    doc = Document()
    set_document_style(doc)
    add_page_number(doc.sections[0])

    title = doc.add_paragraph()
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = title.add_run("问题一：基于 GB 36980.1-2025 的纯电动乘用车电池容量合规优化模型")
    set_run_font(run, east_asia="黑体", latin="Times New Roman", size=16)
    title.paragraph_format.space_after = Pt(10)

    add_body_paragraph(
        doc,
        "本节围绕纯电动乘用车电池容量包设置问题，依据 GB 36980.1-2025 建立能耗限值合规判定模型，并将电池容量、包级能量密度、整车整备质量、电耗限值及轻量化技术纳入统一的非线性耦合框架。在此基础上，分别针对城市通勤和长途出行两类场景建立容量包多目标优化模型，输出满足政策合规、续航需求和综合裕度要求的基础推荐容量。",
    )

    add_heading(doc, "1 问题分析", 1)
    add_body_paragraph(
        doc,
        "纯电动乘用车电池容量越大，通常可带来更高可用电量和更长续航，但容量增加会提高电池包质量，并进一步推高整备质量和认证电耗。与此同时，GB 36980.1-2025 对不同整备质量区间的电耗限值作出强制规定，使得容量包设计不仅是续航问题，也是政策合规问题。能量密度提高和轻量化技术可以降低质量惩罚，但其成本和工程适用性也会影响最终容量选择。",
    )
    add_body_paragraph(
        doc,
        "因此，问题一按“法规合规判定—非线性耦合刻画—分场景多目标优化—结果解释”的路径展开。第一步判断候选容量包是否满足能耗限值；第二步描述容量、能量密度和轻量化对整备质量及认证电耗的影响；第三步在城市通勤和长途出行场景下分别筛选 Pareto 方案并确定推荐容量；第四步用可视化解释合规边界、耦合关系和场景差异。",
    )

    add_heading(doc, "2 模型假设", 1)
    assumptions = [
        "研究对象为普通 M1 类纯电动乘用车，主情景不触发高性能、越野或特殊车型修正。",
        "基础整备质量取 1800 kg，基础认证电耗取 12.0 kWh/100 km，基础容量包取 60 kWh。",
        "题面给出的 5--7 kg/kWh 解释为包级单位容量质量系数，由此反推电池包能量密度范围为 142.86--200 Wh/kg。",
        "题面未给出 CTP、CTB、CTC 和全铝车身单项减重，因此数值计算采用包级轻量化情景 L=0、100、150、200 kg。",
        "城市通勤需求取 350 km，长途出行需求取 600 km；城市工况电耗修正系数取 1.00，长途工况取 1.15。",
        "安全、体验和性能指标采用代理变量描述，不代表真实热安全、碰撞安全、寿命衰减或动力性能测试结果。",
    ]
    for item in assumptions:
        p = doc.add_paragraph(style=None)
        p.paragraph_format.left_indent = Pt(21)
        p.paragraph_format.space_after = Pt(2)
        run = p.add_run("• " + item)
        set_run_font(run, size=10.5)

    add_heading(doc, "3 符号说明", 1)
    add_table_from_rows(
        doc,
        ["符号", "含义", "单位"],
        [
            ["x", "电池容量", "kWh"],
            ["e_b", "电池包能量密度", "Wh/kg"],
            ["L", "轻量化总减重", "kg"],
            ["CM", "整车整备质量", "kg"],
            ["E_cert", "法规认证口径电耗", "kWh/100 km"],
            ["E_lim", "GB 36980.1-2025 修正能耗限值", "kWh/100 km"],
            ["m_E, r_E", "绝对与相对合规裕度", "kWh/100 km, /"],
            ["R_s", "场景 s 下续航能力", "km"],
            ["H", "容量包综合裕度得分", "/"],
            ["C_total", "容量包与轻量化直接成本", "元"],
        ],
        "表 1  问题一主要符号说明",
    )

    add_heading(doc, "4 模型建立", 1)
    add_body_paragraph(
        doc,
        "问题一的模型建立由四个相互衔接的模块组成：第一，依据 GB 36980.1-2025 建立强制合规判定与合规裕度指标；第二，构建容量、能量密度、整备质量、轻量化和认证电耗之间的非线性耦合模型；第三，建立覆盖续航、安全、体验、性能和法规合规的综合裕度评价模型；第四，在城市通勤和长途出行两类场景下建立多目标优化模型，并通过 Pareto 非支配筛选得到基础最优容量。",
    )
    add_heading(doc, "4.1 GB 36980.1-2025 合规判定模型", 2)
    add_body_paragraph(
        doc,
        "对于普通纯电动乘用车，标准中的基础能耗限值可表示为整备质量的分段函数。本文将该限值记为 ECL(CM)，并按标准口径四舍五入至小数点后一位。当前主情景缺少特殊车型修正字段，故修正系数取 1。",
    )
    add_formula_block(
        doc,
        [
            "ECL(CM)=10.1,                         CM <= 1090",
            "ECL(CM)=0.00556(CM-1780)+13.92,       1090 < CM <= 2710",
            "ECL(CM)=19.1,                         CM > 2710",
        ],
    )
    add_formula(doc, "E_lim(CM)=round_1[k_2 round_1(k_1 ECL(CM))],  k_1=k_2=1")
    add_body_paragraph(
        doc,
        "设候选容量包对应认证电耗为 E_cert，则绝对合规裕度和相对合规裕度定义如下。合规约束是硬约束，不能由其他目标的高得分抵消。",
    )
    add_formula(doc, "m_E(x,e_b,L)=E_lim(CM(x,e_b,L))-E_cert(x,e_b,L)")
    add_formula(doc, "r_E(x,e_b,L)=m_E(x,e_b,L)/E_lim(CM(x,e_b,L))")
    add_formula(doc, "q_E(x,e_b,L)=E_cert(x,e_b,L)/E_lim(CM(x,e_b,L)),  r_E=1-q_E")
    add_formula(doc, "E_cert(x,e_b,L) <= E_lim(CM(x,e_b,L))")
    add_body_paragraph(
        doc,
        "为进一步刻画容量包距离法规边界的剩余空间，定义容量侧临界合规裕度。给定能量密度和轻量化水平，若临界容量 x_crit 使合规裕度恰为零，则当前容量距离法规边界的容量余量为 m_x。该指标用于解释某一技术条件下容量还能增加多少才触及政策边界。",
    )
    add_formula(doc, "m_E(x_crit,e_b,L)=0")
    add_formula(doc, "m_x(x,e_b,L)=x_crit(e_b,L)-x")
    add_body_paragraph(
        doc,
        "类似地，可从整备质量角度定义临界质量裕度。由于 ECL(CM) 为分段函数，x_crit 和 CM_crit 通常通过网格搜索或分段扫描求得，而不强求闭式解析式。",
    )
    add_formula(doc, "E_lim(CM_crit)=E_cert(CM_crit)")
    add_formula(doc, "m_CM(x,e_b,L)=CM_crit-CM(x,e_b,L)")
    add_formula(doc, "I_comp=1, if m_E>=0;    I_comp=0, if m_E<0")

    add_heading(doc, "4.2 容量--能量密度--整备质量--轻量化耦合模型", 2)
    add_body_paragraph(
        doc,
        "电池包质量由容量和包级能量密度共同决定。该关系使容量与质量之间不是固定线性关系，而会随能量密度变化而改变。题面 5--7 kg/kWh 可等价写为 alpha=1000/e_b。",
    )
    add_formula(doc, "m_b(x,e_b)=1000x/e_b")
    add_formula(doc, "alpha=1000/e_b")
    add_formula(doc, "e_b in [1000/7, 1000/5] = [142.86, 200] Wh/kg")
    add_body_paragraph(
        doc,
        "轻量化技术从机理上可分为电池包结构集成类技术和车身结构轻量化技术。若记 z_i 为第 i 类技术是否采用、l_i 为单项减重，则无重叠时 L(z)=sum_i l_i z_i。考虑 CTP、CTB、CTC 等技术可能存在结构重叠和边际递减，可进一步加入组合折减项 kappa_ij。",
    )
    add_formula(doc, "L(z)=sum_i l_i z_i")
    add_formula(doc, "L(z)=sum_i l_i z_i - sum_{i<j} kappa_ij z_i z_j,  kappa_ij>=0")
    add_body_paragraph(
        doc,
        "由于题面未给出各项轻量化技术的单独实测减重，数值计算不直接赋予 l_i 和 kappa_ij 具体值，而采用包级轻量化情景 L∈{0,100,150,200}。这样既保留单项技术的作用机理，又避免编造不可追溯参数。",
    )
    add_formula(doc, "L in {0, 100, 150, 200}")
    add_formula(doc, "CM(x,e_b,L)=CM_b + 1000x/e_b - 1000x_b/e_b0 - L")
    add_formula(doc, "E_cert(x,e_b,L)=E_cert,b + gamma[CM(x,e_b,L)-CM_b]/100")
    add_body_paragraph(
        doc,
        "将整备质量表达式代入合规裕度可见，容量、能量密度和轻量化共同改变认证电耗，同时又通过整备质量进入分段限值函数 E_lim(CM)，从而形成分段非线性耦合关系。",
    )
    add_formula(doc, "m_E=E_lim[CM_b+1000x/e_b-1000x_b/e_b0-L]")
    add_formula(doc, "    - {E_cert,b + gamma[1000x/e_b-1000x_b/e_b0-L]/100}")
    add_body_paragraph(
        doc,
        "该展开式体现了题目强调的三者耦合关系：容量 x 增大会提高电池包质量，能量密度 e_b 增大可降低同容量下质量，轻量化 L 可抵消部分增重，而整备质量又同时影响认证电耗和法规限值。因此，合规边界不是容量的一维阈值，而是 x、e_b、L 共同决定的分段非线性边界。",
    )

    add_heading(doc, "4.3 综合裕度指标", 2)
    add_body_paragraph(
        doc,
        "车企设置容量包时不仅关注是否达标，还需兼顾续航、安全冗余、体验、性能和政策安全边界。本文构造综合裕度 H。法规合规采用相对裕度 r_E，续航采用基础续航潜力裕度，安全采用可用电量冗余代理，体验采用容量相对基准提升代理，性能采用整备质量惩罚的反向代理。",
    )
    add_formula(doc, "R_0(x,e_b,L)=100 eta x / E_cert(x,e_b,L)")
    add_formula(doc, "R_0,b=100 eta x_b/E_cert,b")
    add_formula(doc, "r_R=(R_0-R_0,b)/R_0,b")
    add_formula(doc, "W_ref=R_0,b E_cert,b/100")
    add_formula(doc, "B_0(x)=eta x-W_ref,     r_B=B_0/W_ref")
    add_formula(doc, "r_X(x)=(x-x_b)/x_b")
    add_formula(doc, "p_M(x,e_b,L)=[CM(x,e_b,L)-CM_b]/CM_b")
    add_formula(doc, "r_P(x,e_b,L)=-p_M(x,e_b,L)")
    add_body_paragraph(
        doc,
        "上述指标量纲不同，不能直接相加。对正向指标采用极差标准化，对负向指标采用反向极差标准化。若某指标在候选集中无差异，则该指标统一取 1，不参与区分。",
    )
    add_formula(doc, "h_j=(g_j-g_j^min)/(g_j^max-g_j^min),     正向指标")
    add_formula(doc, "h_j=(g_j^max-g_j)/(g_j^max-g_j^min),     负向指标")
    add_table_from_rows(
        doc,
        ["标准化指标", "原始指标", "方向", "含义"],
        [
            ["h_E", "r_E", "越大越好", "法规合规裕度"],
            ["h_R", "r_R 或 R_0", "越大越好", "续航潜力"],
            ["h_S", "r_B", "越大越好", "可用电量安全冗余"],
            ["h_X", "r_X", "越大越好", "体验代理"],
            ["h_P", "p_M", "越小越好", "性能惩罚代理"],
        ],
        "表 2  综合裕度指标体系",
    )
    add_body_paragraph(doc, "综合裕度得分定义为：")
    add_formula(doc, "H=w_E h_E+w_R h_R+w_S h_S+w_X h_X+w_P h_P")
    add_formula(doc, "w_E=0.30, w_R=0.25, w_S=0.20, w_X=0.15, w_P=0.10")
    add_body_paragraph(
        doc,
        "上述权重对应政策合规优先型车企偏好情景，用于给出主结果。由于权重具有偏好属性，后续问题或敏感性分析中应检查权重扰动对方案排序的影响。若获得专家打分或足够候选方案数据，还可采用主客观组合赋权 w=lambda w_AHP+(1-lambda)w_entropy。",
    )

    add_heading(doc, "4.4 分场景多目标优化模型", 2)
    add_body_paragraph(
        doc,
        "城市通勤和长途出行对容量包的约束强度不同。设 rho_s 为场景 s 的电耗修正系数，则场景电耗与场景续航为：",
    )
    add_formula(doc, "E_s(x,e_b,L)=rho_s E_cert(x,e_b,L)")
    add_formula(doc, "R_s(x,e_b,L)=100 eta x / E_s(x,e_b,L)")
    add_body_paragraph(
        doc,
        "对每个场景 s∈{city,long}，建立三目标优化模型：",
    )
    add_formula(doc, "min C_total(x,L),   max R_s(x,e_b,L),   max H(x,e_b,L)")
    add_formula(doc, "C_total(x,L)=c_b x + C_L(L),     C_L(L)=c_L L")
    add_formula(doc, "R_s(x,e_b,L) >= D_s")
    add_formula(doc, "x_min <= x <= x_max,  e_b_min <= e_b <= e_b_max,  L in {0,100,150,200}")
    add_formula(doc, "E_cert(x,e_b,L) <= E_lim(CM(x,e_b,L))")
    add_body_paragraph(
        doc,
        "其中成本目标抑制容量和轻量化过度配置，场景续航目标体现城市/长途需求差异，综合裕度目标则保证方案在政策、安全、体验和性能代理指标上保持一定余量。",
    )
    add_body_paragraph(
        doc,
        "该模型属于混合整数非线性多目标规划：轻量化情景具有离散性，CM 中包含 x/e_b 非线性项，E_lim(CM) 为分段函数，同时目标函数包含成本最小、续航最大和综合裕度最大三个方向。题目参数规模较小，因此采用网格枚举和 Pareto 筛选比直接调用黑箱启发式算法更可解释，也更便于论文复现。",
    )

    add_heading(doc, "5 模型求解", 1)
    add_body_paragraph(
        doc,
        "该模型包含离散轻量化情景、连续容量网格、能量密度情景以及分段限值函数。考虑到变量维度较低且需要保留 Pareto 权衡关系，采用网格枚举与 Pareto 非支配筛选相结合的求解方法，而不强行将所有目标压缩为单一目标。",
    )
    add_algorithm_block(
        doc,
        [
            "Step1  枚举 x、e_b、L，计算 CM、E_cert、E_lim、m_E、r_E。",
            "Step2  删除不满足 E_cert <= E_lim 的候选方案，得到合规集 F。",
            "Step3  在 F 内标准化 r_E、r_R、r_B、r_X、p_M，计算综合裕度 H。",
            "Step4  对 city 和 long 分别计算 R_s，并筛选 R_s >= D_s 的场景可行集 F_s。",
            "Step5  以 min C_total、max R_s、max H 进行 Pareto 非支配筛选。",
            "Step6  在 Pareto 集中按 S_s=0.45h_C+0.25h_Rs+0.30H 选取代表推荐方案。",
        ],
    )
    add_body_paragraph(
        doc,
        "单一推荐容量只作为可复现的代表方案，完整 Pareto 集仍应作为论文附表或代码输出保留，以避免将多目标问题误写成唯一最优问题。",
    )

    add_heading(doc, "6 结果与可视化分析", 1)
    add_table_from_rows(
        doc,
        ["场景", "推荐容量/kWh", "能量密度/(Wh/kg)", "轻量化/kg", "场景续航/km", "续航裕度/km"],
        [
            [
                "城市通勤",
                f"{city['capacity_kwh']:.1f}",
                f"{city['energy_density_wh_per_kg']:.2f}",
                f"{city['lightweight_kg']:.0f}",
                f"{city['scenario_range_km']:.1f}",
                f"{city['scenario_range_margin_km']:.1f}",
            ],
            [
                "长途出行",
                f"{long['capacity_kwh']:.1f}",
                f"{long['energy_density_wh_per_kg']:.2f}",
                f"{long['lightweight_kg']:.0f}",
                f"{long['scenario_range_km']:.1f}",
                f"{long['scenario_range_margin_km']:.1f}",
            ],
        ],
        "表 3  问题一分场景推荐容量与续航结果",
    )
    add_table_from_rows(
        doc,
        ["场景", "相对合规裕度", "综合裕度H", "直接成本/元", "整备质量/kg", "认证电耗/(kWh/100 km)"],
        [
            [
                "城市通勤",
                f"{city['relative_compliance_margin']:.4f}",
                f"{city['H']:.4f}",
                f"{city['total_cost_yuan']:.0f}",
                f"{city['curb_mass_kg']:.1f}",
                f"{city['cert_consumption_kwh_100km']:.2f}",
            ],
            [
                "长途出行",
                f"{long['relative_compliance_margin']:.4f}",
                f"{long['H']:.4f}",
                f"{long['total_cost_yuan']:.0f}",
                f"{long['curb_mass_kg']:.1f}",
                f"{long['cert_consumption_kwh_100km']:.2f}",
            ],
        ],
        "表 4  推荐方案的合规裕度、综合裕度与成本指标",
    )
    add_body_paragraph(
        doc,
        f"由表 3 和表 4 可见，城市通勤场景推荐容量为 {city['capacity_kwh']:.1f} kWh，对应续航 {city['scenario_range_km']:.1f} km，略高于 350 km 需求；长途出行场景推荐容量为 {long['capacity_kwh']:.1f} kWh，对应续航 {long['scenario_range_km']:.1f} km，略高于 600 km 需求。两类场景容量差异明显，说明若不引入第二问中的联合产品策略或额外偏好约束，不宜用单一容量同时代表城市通勤和长途出行的最优选择。",
    )

    add_picture_with_caption(
        doc,
        FIG_DIR / "q1_v3_fig1_gb_compliance_boundary.png",
        "图 1  GB 36980.1-2025 能耗限值边界与合规候选方案分布",
    )
    add_body_paragraph(
        doc,
        "图 1 展示了不同整备质量下的法规限值和合规候选方案分布。候选点均位于法规限值曲线允许区域内，说明后续场景优化是在政策合规基础上进行的。随着整备质量变化，认证电耗和法规限值同时变化，因此合规判断不能只看容量，还必须同时考虑整备质量区间。",
    )

    add_picture_with_caption(
        doc,
        FIG_DIR / "q1_v3_fig2_coupling_heatmap.png",
        "图 2  容量--能量密度--轻量化对相对合规裕度的耦合影响",
    )
    add_body_paragraph(
        doc,
        "图 2 对比了无轻量化和 200 kg 轻量化情景下容量与能量密度对合规裕度的影响。容量增加通常会压缩合规裕度，而更高能量密度可以降低单位容量质量，轻量化则进一步降低整备质量，从而恢复部分合规空间。这一结果与模型中的 x/e_b 非线性项和 E_lim(CM) 分段函数一致。",
    )

    add_picture_with_caption(
        doc,
        FIG_DIR / "q1_v3_fig3_scenario_pareto.png",
        "图 3  城市通勤与长途出行场景下的成本--续航--综合裕度 Pareto 权衡",
    )
    add_body_paragraph(
        doc,
        "图 3 表明，城市通勤场景需求较低，可行方案数量更多，低成本容量包即可满足续航要求；长途出行场景由于需求达到 600 km 且电耗修正系数较高，可行域明显收缩，推荐方案需要更高容量并采用更强轻量化方案。颜色所示综合裕度 H 进一步说明，高续航并不必然对应最低成本，二者需要通过 Pareto 集共同解释。",
    )

    add_picture_with_caption(
        doc,
        FIG_DIR / "q1_v3_fig4_recommended_capacity.png",
        "图 4  两类场景推荐容量、续航裕度与合规裕度对比",
    )
    add_body_paragraph(
        doc,
        "图 4 汇总了两类场景的推荐容量和裕度结果。城市通勤方案以较小容量满足基本里程需求，成本较低；长途方案容量和轻量化水平更高，以获得足够续航和综合裕度。两者的相对合规裕度均保持在约 0.16，说明推荐方案并非贴边合规，而保留了一定政策安全边界。",
    )

    add_heading(doc, "7 小结与模型局限", 1)
    add_body_paragraph(
        doc,
        "问题一建立了以 GB 36980.1-2025 为硬约束的容量包合规优化模型。模型显示，在当前参数设定下，城市通勤场景基础推荐容量为 44.0 kWh，长途出行场景基础推荐容量为 87.5 kWh。该结果由合规候选集、场景续航约束、Pareto 筛选和可复现评分规则共同得到，可作为第二问进一步改进目标函数的基础输入。",
    )
    add_body_paragraph(
        doc,
        "需要说明的是，本文未编造单项轻量化技术的减重和成本数据，数值结果采用包级轻量化情景；安全、体验和性能指标均为代理指标；rho_city 和 rho_long 为场景参数而非实测数据。因此，后续应在敏感性分析中检查电耗修正系数、单位容量质量、质量电耗系数和权重变化对推荐容量的影响。",
    )

    doc.save(OUTPUT_DOCX)
    print(f"Saved {OUTPUT_DOCX}")


if __name__ == "__main__":
    main()
