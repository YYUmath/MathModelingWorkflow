"""Export a polished Question 1 Word source for MathType conversion.

The document uses plain TeX placeholders in numbered equation rows. After this
script runs, use convert_tex_docx_to_mathtype.ps1 to convert the placeholders
into editable MathType Equation.DSMT4 objects.
"""

from __future__ import annotations

from pathlib import Path

import pandas as pd
from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.section import WD_SECTION
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt
import re


PROJECT_ROOT = Path(__file__).resolve().parents[1]
PAPER_DIR = PROJECT_ROOT / "08_paper"
FIG_DIR = PROJECT_ROOT / "06_figures"
TABLE_DIR = PROJECT_ROOT / "07_tables"
OUTPUT_DOCX = PAPER_DIR / "q1_problem1_mathtype_final_source.docx"


def set_run_font(run, east_asia: str = "宋体", latin: str = "Times New Roman", size: float = 10.5) -> None:
    run.font.name = latin
    run.font.size = Pt(size)
    run._element.rPr.rFonts.set(qn("w:eastAsia"), east_asia)


def set_paragraph(paragraph, first_line: bool = True) -> None:
    paragraph.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    paragraph.paragraph_format.line_spacing = 1.25
    paragraph.paragraph_format.space_after = Pt(4)
    if first_line:
        paragraph.paragraph_format.first_line_indent = Pt(21)


def add_para(doc: Document, text: str) -> None:
    p = doc.add_paragraph()
    set_paragraph(p)
    add_rich_text(p, text)


def add_rich_text(paragraph, text: str, east_asia: str = "宋体", latin: str = "Times New Roman", size: float = 10.5) -> None:
    """Add text while rendering tokens like E_cert and e_b with true subscripts."""
    pattern = re.compile(r"([A-Za-z]+)_([A-Za-z0-9]+)")
    pos = 0
    for match in pattern.finditer(str(text)):
        if match.start() > pos:
            run = paragraph.add_run(str(text)[pos:match.start()])
            set_run_font(run, east_asia=east_asia, latin=latin, size=size)
        base, sub = match.group(1), match.group(2)
        run_base = paragraph.add_run(base)
        set_run_font(run_base, east_asia=east_asia, latin=latin, size=size)
        run_sub = paragraph.add_run(sub)
        set_run_font(run_sub, east_asia=east_asia, latin=latin, size=size)
        run_sub.font.subscript = True
        pos = match.end()
    if pos < len(str(text)):
        run = paragraph.add_run(str(text)[pos:])
        set_run_font(run, east_asia=east_asia, latin=latin, size=size)


def add_heading(doc: Document, text: str, level: int) -> None:
    p = doc.add_heading(text, level=level)
    p.paragraph_format.space_before = Pt(6 if level == 1 else 3)
    p.paragraph_format.space_after = Pt(4)
    for run in p.runs:
        set_run_font(run, east_asia="黑体", latin="Times New Roman", size=14 if level == 1 else 12)


def remove_table_borders(table) -> None:
    tbl_pr = table._tbl.tblPr
    borders = tbl_pr.first_child_found_in("w:tblBorders")
    if borders is None:
        borders = OxmlElement("w:tblBorders")
        tbl_pr.append(borders)
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        tag = qn("w:" + edge)
        element = borders.find(tag)
        if element is None:
            element = OxmlElement("w:" + edge)
            borders.append(element)
        element.set(qn("w:val"), "nil")


def add_equation(doc: Document, latex: str) -> None:
    """Add one TeX placeholder equation with right-aligned numbering."""
    add_equation.counter += 1
    table = doc.add_table(rows=1, cols=2)
    remove_table_borders(table)
    table.autofit = False
    table.columns[0].width = Cm(14.0)
    table.columns[1].width = Cm(1.6)

    left = table.cell(0, 0)
    right = table.cell(0, 1)
    p = left.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(2)
    run = p.add_run(f"${latex}$")
    set_run_font(run, east_asia="Times New Roman", latin="Times New Roman", size=10.5)

    pn = right.paragraphs[0]
    pn.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    pn.paragraph_format.space_before = Pt(2)
    pn.paragraph_format.space_after = Pt(2)
    rn = pn.add_run(f"({add_equation.counter})")
    set_run_font(rn, east_asia="Times New Roman", latin="Times New Roman", size=10.5)


add_equation.counter = 0


def add_caption(doc: Document, text: str) -> None:
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(4)
    run = p.add_run(text)
    set_run_font(run, size=9)


def add_table(doc: Document, headers: list[str], rows: list[list[object]], caption: str) -> None:
    add_caption(doc, caption)
    table = doc.add_table(rows=1, cols=len(headers))
    table.style = "Table Grid"
    for j, h in enumerate(headers):
        p = table.rows[0].cells[j].paragraphs[0]
        add_rich_text(p, h, size=9)
    for row in rows:
        cells = table.add_row().cells
        for j, value in enumerate(row):
            p = cells[j].paragraphs[0]
            add_rich_text(p, str(value), size=9)
    for row in table.rows:
        for cell in row.cells:
            for p in cell.paragraphs:
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                p.paragraph_format.space_after = Pt(0)


def add_picture(doc: Document, path: Path, caption: str, width_cm: float = 14.4) -> None:
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.add_run().add_picture(str(path), width=Cm(width_cm))
    add_caption(doc, caption)


def add_algorithm(doc: Document, lines: list[str]) -> None:
    add_caption(doc, "算法 1  问题一容量包优化求解流程")
    for line in lines:
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Cm(1.0)
        p.paragraph_format.space_after = Pt(1)
        add_rich_text(p, line, east_asia="Consolas", latin="Consolas", size=9.5)


def add_page_number(section) -> None:
    p = section.footer.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run()
    begin = OxmlElement("w:fldChar")
    begin.set(qn("w:fldCharType"), "begin")
    instr = OxmlElement("w:instrText")
    instr.set(qn("xml:space"), "preserve")
    instr.text = "PAGE"
    end = OxmlElement("w:fldChar")
    end.set(qn("w:fldCharType"), "end")
    run._r.append(begin)
    run._r.append(instr)
    run._r.append(end)


def style_doc(doc: Document) -> None:
    section = doc.sections[0]
    section.top_margin = Cm(2.54)
    section.bottom_margin = Cm(2.54)
    section.left_margin = Cm(2.8)
    section.right_margin = Cm(2.8)
    add_page_number(section)
    normal = doc.styles["Normal"]
    normal.font.name = "Times New Roman"
    normal.font.size = Pt(10.5)
    normal._element.rPr.rFonts.set(qn("w:eastAsia"), "宋体")


def main() -> None:
    PAPER_DIR.mkdir(parents=True, exist_ok=True)
    rec = pd.read_csv(TABLE_DIR / "q1_v3_recommended_capacity.csv")
    city = rec[rec["scenario"] == "city"].iloc[0]
    long = rec[rec["scenario"] == "long"].iloc[0]

    add_equation.counter = 0
    doc = Document()
    style_doc(doc)

    title = doc.add_paragraph()
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    title.paragraph_format.space_after = Pt(8)
    run = title.add_run("问题一：电池容量合规判定与分场景优化")
    set_run_font(run, east_asia="黑体", latin="Times New Roman", size=16)

    add_para(
        doc,
        "针对纯电动乘用车电池容量包设置问题，本问在给定车辆基础参数和场景需求的条件下，首先依据 GB 36980.1-2025 构造电耗限值合规判定式；随后围绕包级能量密度、整备质量和电耗限值建立质量—电耗耦合关系；最后分别对城市通勤和长途出行两类场景进行容量方案筛选，得到满足法规约束和续航约束的代表性推荐容量。",
    )

    add_heading(doc, "1 问题一分析", 1)
    add_para(
        doc,
        "问题一是后续容量包优化的基础情形。电池容量增大可以提高车辆可用电量和续航能力，但也会增加电池包质量，使整车整备质量和认证电耗随之上升。GB 36980.1-2025 对不同整备质量车辆给出了强制电耗限值，因此容量包设置不能仅从续航角度确定，还需要判断其是否满足法规限值要求。",
    )
    add_para(
        doc,
        "根据题目要求，本问需要重点考虑电池能量密度、整车重量和电耗限值之间的非线性耦合关系。具体而言，容量包方案先由电池包质量和包级能量密度确定，随后通过整备质量影响认证电耗和法规电耗限值。基于这一逻辑，本文先建立法规合规判定模型，再构造能量密度—整备质量—电耗限值耦合模型，最后在城市通勤和长途出行两类场景下求解容量方案。",
    )

    add_heading(doc, "2 模型假设", 1)
    assumptions = [
        "研究对象为普通 M1 类纯电动乘用车，不考虑高性能、越野及其他特殊车型修正，整车整备质量满足 CM<3500 kg。",
        "基础整备质量取 1800 kg，基础认证电耗取 12.0 kWh/100 km，基准容量取 60 kWh。",
        "根据题目给出的 5--7 kg/kWh，将其解释为包级单位容量质量系数，对应包级能量密度范围 142.86--200 Wh/kg。",
        "由于题目未给出 CTP、CTB、CTC 和全铝车身单项减重实测值，数值计算采用 L=0、100、150、200 kg 的包级轻量化情景。",
        "城市通勤续航需求取 350 km，长途出行续航需求取 600 km；城市场景电耗修正系数取 1.00，长途取 1.15。",
        "安全、体验和性能指标采用可解释代理变量表示，不直接等同于碰撞安全、热安全或动力学实测结果。",
    ]
    for item in assumptions:
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Pt(21)
        p.paragraph_format.space_after = Pt(2)
        r = p.add_run("• " + item)
        set_run_font(r)

    add_heading(doc, "3 符号说明", 1)
    add_table(
        doc,
        ["符号", "含义", "单位"],
        [
            ["x", "电池容量", "kWh"],
            ["e_b", "电池包能量密度", "Wh/kg"],
            ["m_b", "电池包质量", "kg"],
            ["L", "轻量化总减重", "kg"],
            ["CM", "整车整备质量", "kg"],
            ["E_cert", "认证口径电耗", "kWh/100 km"],
            ["E_lim", "GB 36980.1-2025 修正能耗限值", "kWh/100 km"],
            ["m_E, r_E", "绝对与相对合规裕度", "kWh/100 km, /"],
            ["R_s", "场景 s 下的续航", "km"],
            ["H", "综合合规裕度", "/"],
            ["C_total", "容量包与轻量化直接成本", "元"],
        ],
        "表 1  问题一主要符号说明",
    )

    add_heading(doc, "4 问题一模型建立", 1)
    add_heading(doc, "4.1 政策合规性判定模型", 2)
    add_para(doc, "GB 36980.1-2025 将普通纯电动乘用车的电耗限值与整备质量直接联系起来，因此先建立基础电耗限值。")
    add_equation(doc, r"E_0=\begin{cases}10.1,&CM\leq1090\\0.00556CM+4.0232,&1090<CM\leq2710\\19.1,&CM>2710\end{cases}")
    add_para(doc, "上式中 E0 为未取整的基础电耗限值，单位为 kWh/100 km。")
    add_para(doc, "标准限值按一位小数给出，因此定义一位小数取整算子。")
    add_equation(doc, r"[y]_1=\frac{\lfloor 10y+0.5\rfloor}{10}")
    add_para(doc, "在未给出其他车型修正信息时，将取整后的基础限值作为法规电耗限值。")
    add_equation(doc, r"E_{\mathrm{lim}}=[E_0]_1")
    add_para(doc, "容量包方案只有在认证电耗不超过法规限值时才具有政策可行性。")
    add_equation(doc, r"E_{\mathrm{cert}}\leq E_{\mathrm{lim}}")
    add_para(doc, "为度量合规空间，定义绝对合规裕度。")
    add_equation(doc, r"m_E=E_{\mathrm{lim}}-E_{\mathrm{cert}}")
    add_para(doc, "绝对裕度越大，候选方案距离法规边界越远。")
    add_para(doc, "为便于不同整备质量车型之间横向比较，进一步定义相对合规裕度。")
    add_equation(doc, r"r_E=\frac{m_E}{E_{\mathrm{lim}}}")
    add_para(doc, "相对合规裕度消除了不同限值水平造成的尺度差异。")
    add_para(doc, "仅用电耗裕度不能反映容量包在续航、安全、体验和性能之间的权衡。题目第三段提到的底盘布置、整车重量、操控性能、电池耐久性、电芯一致性、热管理和三电系统适配等因素，在题目数据不足时更适合作为综合合规裕度中各项指标的建模依据。")
    add_para(doc, "电池耐久性、电芯一致性和热管理会影响名义容量中可安全释放的比例，因此先定义可用系数。")
    add_equation(doc, r"q_e=\frac{e_b-e_{b,\min}}{e_{b,\max}-e_{b,\min}},\quad q_x=\frac{x-x_b}{x_{\max}-x_b}")
    add_equation(doc, r"\eta=\eta_{\max}-a_eq_e^2-a_x(q_x)_+^2")
    add_para(doc, "实际计算中，将 eta 截断在 eta_min 与 eta_max 之间，避免可用系数脱离工程合理范围。")
    add_equation(doc, r"\eta_{\min}\leq\eta\leq\eta_{\max}")
    add_para(doc, "可用电量为容量与可用系数的乘积。")
    add_equation(doc, r"W=\eta x")
    add_para(doc, "在电耗以 kWh/100 km 计量时，理论续航由可用电量与认证电耗共同决定。")
    add_equation(doc, r"R=\frac{100W}{E_{\mathrm{cert}}}")
    add_para(doc, "上式中的系数 100 来自电耗单位中的每 100 km 口径。")
    add_para(doc, "续航指标关注候选方案相对于基准车型的续航提升。")
    add_equation(doc, r"G_R=\frac{R-R_b}{R_b}")
    add_para(doc, "安全冗余不能只由电量大小决定。高能量密度和大容量包会带来更高的热管理、耐久性和电芯一致性压力，因此定义工程压力代理指标。")
    add_equation(doc, r"I_{\mathrm{th}}=\frac{x}{x_b}\left(\frac{e_b}{e_{b,b}}\right)^{\lambda_e}\left[1+\lambda_m(m_b-m_{b,b})_+\right]")
    add_para(doc, "安全冗余用可用电量相对于基准出行电量需求的剩余比例扣除工程压力惩罚表示。")
    add_equation(doc, r"W_{\mathrm{ref}}=\frac{R_bE_{\mathrm{cert},b}}{100}")
    add_para(doc, "该基准需求表示基准车型完成基准续航所需的电量。")
    add_equation(doc, r"G_S=\frac{W-W_{\mathrm{ref}}}{W_{\mathrm{ref}}}-\lambda_I(I_{\mathrm{th}}-1)_+")
    add_para(doc, "题目未给出充电频率、补能时间和用户主观评分数据，本文用容量相对增量代理体验改善，并将底盘布置空间风险作为后续解释因素。")
    add_equation(doc, r"G_X=\frac{x-x_b}{x_b}")
    add_para(doc, "质量增加会影响加速、制动和操稳等性能表现，本文用整备质量增幅刻画性能惩罚。")
    add_equation(doc, r"G_P=\frac{CM-CM_b}{CM_b}")
    add_para(doc, "法规合规、续航、安全和体验均为正向指标，统一采用极差归一化。")
    add_equation(doc, r"h_j=\frac{G_j-G_j^{\min}}{G_j^{\max}-G_j^{\min}},\quad j\in\{E,R,S,X\}")
    add_para(doc, "其中 G_E 取相对合规裕度 r_E，归一化后得到法规合规指标 h_E。")
    add_equation(doc, r"G_E=r_E")
    add_para(doc, "性能惩罚为负向指标，数值越小越有利。")
    add_equation(doc, r"h_P=\frac{G_P^{\max}-G_P}{G_P^{\max}-G_P^{\min}}")
    add_para(doc, "权重按政策合规、续航、安全、体验和性能的顺序给定。")
    add_equation(doc, r"\boldsymbol{w}=(0.30,0.25,0.20,0.15,0.10)")
    add_para(doc, "由上述单项指标和权重得到综合合规裕度。")
    add_equation(doc, r"H=w_E h_E+w_R h_R+w_S h_S+w_X h_X+w_P h_P")
    add_para(doc, "至此，硬性约束 CM<3500、E_cert<=E_lim 与综合合规裕度 H 共同构成电动乘用车电池容量政策合规性判定模型。")

    add_heading(doc, "4.2 能量密度--整备质量--电耗限值耦合模型", 2)
    add_para(doc, "为突出题目所述非线性耦合关系，本文将电池包质量 m_b 和包级能量密度 e_b 作为基础设计变量，并由二者派生容量包方案。")
    add_equation(doc, r"x=\frac{e_bm_b}{1000}")
    add_para(doc, "上式说明在电池包质量一定时，提高能量密度可以增加容量；在容量一定时，提高能量密度可以降低电池包质量。")
    add_para(doc, "题目给出的 5--7 kg/kWh 可转化为包级能量密度约束。")
    add_equation(doc, r"e_b\in[142.86,200]")
    add_para(doc, "相对于基准车型，整备质量变化首先由电池包质量变化决定。")
    add_equation(doc, r"\Delta CM=m_b-m_{b,b}")
    add_para(doc, "不考虑轻量化时，候选方案的整备质量为基准整备质量加上电池包质量变化。")
    add_equation(doc, r"CM=CM_b+\Delta CM")
    add_para(doc, "由于研究对象为普通 M1 类纯电动乘用车，整车整备质量还需满足车型质量边界。")
    add_equation(doc, r"CM<3500")
    add_para(doc, "认证电耗随整备质量增加而上升。")
    add_equation(doc, r"E_{\mathrm{cert}}=E_{\mathrm{cert},b}+\frac{\gamma}{100}\Delta CM")
    add_para(doc, "同时，整备质量又通过分段限值函数改变法规电耗限值。")
    add_equation(doc, r"E_{\mathrm{lim}}=[E_0]_1")
    add_para(doc, "因此，能量密度、整备质量和电耗限值通过 m_E 形成合规可行域。")
    add_equation(doc, r"m_E=E_{\mathrm{lim}}-E_{\mathrm{cert}}")
    add_para(doc, "由此可见，在容量相同的条件下，提高 e_b 会降低电池包质量，从而缓解整备质量增加导致的电耗限值压力。")
    add_para(doc, "图 1 给出了不同容量扫描水平下，能量密度和轻量化情景对相对合规裕度的影响，可视化展示了整备质量变化如何改变电耗边界与合规裕度。")
    add_picture(doc, FIG_DIR / "q1_v3_fig2_coupling_heatmap.png", "图 1  能量密度--整备质量--电耗限值对合规裕度的耦合影响")
    add_para(doc, "由图 1 可见，容量增大会压缩合规裕度；提高能量密度或引入轻量化可降低整备质量压力，从而恢复部分合规空间。这说明耦合模型为后续优化中计算电耗边界和合规裕度提供了基础。")

    add_heading(doc, "4.3 轻量化技术 0-1 选择模型", 2)
    add_para(doc, "轻量化技术的作用不是直接改变用户需求，而是通过减轻整备质量改善电耗和合规裕度，同时增加制造成本。")
    add_equation(doc, r"z_i\in\{0,1\},\quad i=1,2,\ldots,n")
    add_para(doc, "不同技术存在结构重叠时，组合减重不能按单项减重简单相加。")
    add_equation(doc, r"L=\sum_{i=1}^{n}l_iz_i-\sum_{1\leq i<j\leq n}\kappa_{ij}z_iz_j,\quad \kappa_{ij}\geq0")
    add_para(doc, "轻量化带来的附加成本由被选技术的成本叠加表示。")
    add_equation(doc, r"C_L=\sum_{i=1}^{n}c_iz_i")
    add_para(doc, "由于题目未给出各技术单项减重和成本，数值计算采用包级减重情景。")
    add_equation(doc, r"L\in\{0,100,150,200\}")
    add_para(doc, "引入轻量化后，整备质量变化量修正为：")
    add_equation(doc, r"\Delta CM=m_b-m_{b,b}-L")
    add_para(doc, "该式体现轻量化对整备质量项的修正作用，进而影响认证电耗和法规裕度。")

    add_heading(doc, "4.4 分场景多目标规划模型", 2)
    add_para(doc, "城市通勤与长途出行的本质差异在于续航需求 Ds 不同，因此二者的可行域不同。")
    add_equation(doc, r"D_{\mathrm{city}}<D_{\mathrm{long}}")
    add_para(doc, "设 rho_s 为场景电耗修正系数，则场景电耗为：")
    add_equation(doc, r"E_s=\rho_sE_{\mathrm{cert}}")
    add_para(doc, "场景续航由可用电量和场景电耗共同决定。")
    add_equation(doc, r"R_s=\frac{100\eta x}{E_s}")
    add_para(doc, "为避免续航只停留在理想工况下，引入场景折减系数得到实际可达续航，并将其用于分场景容量筛选。")
    add_equation(doc, r"\widetilde{R}_s=\chi_sR_s,\quad 0<\chi_s\leq1")
    add_para(doc, "问题一的规划决策变量取为电池包能量密度、电池包质量和轻量化水平。")
    add_equation(doc, r"\boldsymbol{u}_s=(e_b,m_b,L)")
    add_para(doc, "容量由决策变量派生得到。")
    add_equation(doc, r"x=\frac{e_bm_b}{1000}")
    add_para(doc, "第一类目标为降低容量包与轻量化直接成本。")
    add_equation(doc, r"C_{\mathrm{total}}\to\min")
    add_para(doc, "第二类目标为提高场景续航能力。")
    add_equation(doc, r"R_s\to\max")
    add_para(doc, "第三类目标为提高综合合规裕度。")
    add_equation(doc, r"H\to\max")
    add_para(doc, "总成本由电池容量成本和轻量化成本组成，其中电池单价采用题目给出的平均参数。")
    add_equation(doc, r"C_{\mathrm{total}}=c_bx+C_L")
    add_para(doc, "场景续航约束决定了不同出行情景下的可行域。")
    add_equation(doc, r"\widetilde{R}_s\geq D_s")
    add_para(doc, "车型质量边界和法规合规约束保证所有候选方案满足 M1 类乘用车质量范围和强制电耗标准。")
    add_equation(doc, r"CM<3500")
    add_equation(doc, r"E_{\mathrm{cert}}\leq E_{\mathrm{lim}}")
    add_para(doc, "底盘布置、整车重量、操控性能、电池耐久性和热管理等工程因素已在综合合规裕度的安全、体验和性能指标中体现，此处不再重复列为可行域条件。")
    add_para(doc, "容量需落在可选容量区间内。")
    add_equation(doc, r"x_{\min}\leq x\leq x_{\max}")
    add_para(doc, "包级能量密度需落在题目给出的可行范围内。")
    add_equation(doc, r"e_{b,\min}\leq e_b\leq e_{b,\max}")
    add_para(doc, "电池包质量需满足由容量和能量密度区间共同决定的质量边界。")
    add_equation(doc, r"m_{b,\min}\leq m_b\leq m_{b,\max}")
    add_para(doc, "轻量化水平采用包级离散情景。")
    add_equation(doc, r"L\in\{0,100,150,200\}")
    add_para(doc, "按运筹学模型格式，场景 s 下的问题一多目标规划可写为：")
    add_equation(doc, r"\begin{array}{ll}\min& C_{\mathrm{total}}\\\max& R_s\\\max& H\\\mathrm{s.t.}&x=e_bm_b/1000\\&CM=CM_b+m_b-m_{b,b}-L\\&CM<3500\\&E_s=\rho_sE_{\mathrm{cert}}\\&\widetilde{R}_s=\chi_sR_s,\ \widetilde{R}_s\geq D_s\\&E_{\mathrm{cert}}\leq E_{\mathrm{lim}}\\&x_{\min}\leq x\leq x_{\max}\\&e_{b,\min}\leq e_b\leq e_{b,\max}\\&m_{b,\min}\leq m_b\leq m_{b,\max}\\&L\in\{0,100,150,200\}\end{array}")

    add_heading(doc, "5 模型求解", 1)
    add_para(
        doc,
        "上述模型包含离散轻量化情景、连续能量密度网格、电池包质量网格以及分段限值函数。考虑到问题一变量维度较低，本文采用网格枚举和 Pareto 非支配筛选相结合的方法求解。其基本思路是先枚举全部候选方案并剔除不合规方案，再在各场景可行集中筛选 Pareto 非支配解，最后根据综合评分选取代表方案。",
    )
    add_algorithm(
        doc,
        [
            "Input  电池包质量网格、能量密度网格、轻量化情景、场景需求 D_s。",
            "Step 1  枚举 m_b、e_b、L，并由 x=e_b m_b/1000 得到容量。",
            "Step 2  计算 CM、E_cert、E_lim、m_E、r_E。",
            "Step 3  删除不满足 CM < 3500 或 E_cert <= E_lim 的候选方案，得到政策合规集 F。",
            "Step 4  计算可用系数、工程压力指标和各单项裕度，并在 F 内归一化得到综合合规裕度 H。",
            "Step 5  分别计算城市通勤和长途出行场景续航及实际可达续航，筛选满足需求 D_s 的场景可行集。",
            "Step 6  以 min C_total、max R_s、max H 为准则进行 Pareto 非支配筛选。",
            "Step 7  在 Pareto 集内按综合评分选择代表性推荐容量。",
            "Output  城市通勤和长途出行场景下的推荐容量及对应方案。",
        ],
    )
    add_para(
        doc,
        "上一步得到的是场景 Pareto 非支配集。为从中给出便于比较的代表方案，设 P_s 为场景 s 的 Pareto 非支配集，并对成本和场景续航再次标准化。标准化后，成本越低 h_C 越大，续航越高 h_Rs 越大。",
    )
    add_equation(doc, r"h_C=\frac{C_{\max}-C_{\mathrm{total}}}{C_{\max}-C_{\min}}")
    add_equation(doc, r"h_{R_s}=\frac{R_s-R_s^{\min}}{R_s^{\max}-R_s^{\min}}")
    add_equation(doc, r"S_s=0.45h_C+0.25h_{R_s}+0.30H")
    add_para(doc, "最终推荐方案取 Pareto 集中综合评分最大的候选容量包：")
    add_equation(doc, r"S_s^*=\mathop{\max}\limits_{\boldsymbol{u}_s\in P_s}S_s")

    add_heading(doc, "6 结果展示与分析", 1)
    add_heading(doc, "6.1 结果展示", 2)
    add_table(
        doc,
        ["场景", "推荐容量/kWh", "能量密度/(Wh/kg)", "轻量化/kg", "场景续航/km", "续航裕度/km"],
        [
            ["城市通勤", f"{city['capacity_kwh']:.1f}", f"{city['energy_density_wh_per_kg']:.2f}", f"{city['lightweight_kg']:.0f}", f"{city['scenario_range_km']:.1f}", f"{city['scenario_range_margin_km']:.1f}"],
            ["长途出行", f"{long['capacity_kwh']:.1f}", f"{long['energy_density_wh_per_kg']:.2f}", f"{long['lightweight_kg']:.0f}", f"{long['scenario_range_km']:.1f}", f"{long['scenario_range_margin_km']:.1f}"],
        ],
        "表 2  分场景推荐容量与续航结果",
    )
    add_table(
        doc,
        ["场景", "相对合规裕度", "综合合规裕度 H", "直接成本/元", "整备质量/kg", "认证电耗/(kWh/100 km)"],
        [
            ["城市通勤", f"{city['relative_compliance_margin']:.4f}", f"{city['H']:.4f}", f"{city['total_cost_yuan']:.0f}", f"{city['curb_mass_kg']:.1f}", f"{city['cert_consumption_kwh_100km']:.2f}"],
            ["长途出行", f"{long['relative_compliance_margin']:.4f}", f"{long['H']:.4f}", f"{long['total_cost_yuan']:.0f}", f"{long['curb_mass_kg']:.1f}", f"{long['cert_consumption_kwh_100km']:.2f}"],
        ],
        "表 3  推荐方案合规裕度、综合合规裕度与成本指标",
    )
    add_para(
        doc,
        f"根据前述求解流程，得到城市通勤与长途出行两类场景下的代表性推荐方案，如表 2 和表 3 所示。由表 2 可知，城市通勤场景推荐容量为 {city['capacity_kwh']:.1f} kWh，对应场景续航 {city['scenario_range_km']:.1f} km；长途出行场景推荐容量为 {long['capacity_kwh']:.1f} kWh，对应场景续航 {long['scenario_range_km']:.1f} km。两类推荐容量差异较大，说明不同出行场景的续航需求会改变候选方案的筛选结果。",
    )
    add_heading(doc, "6.2 结果分析与验证", 2)
    add_picture(doc, FIG_DIR / "q1_v3_fig1_gb_compliance_boundary.png", "图 2  GB 36980.1-2025 能耗限值边界与合规候选方案分布")
    add_para(doc, "由图 2 可见，筛选后的候选方案均位于法规允许区域内，说明本文后续优化建立在满足强制合规要求的基础之上。同时，整备质量变化会同时影响认证电耗和法规限值，因而合规性判定应在整备质量维度上进行，而不能仅依据电池容量大小进行判断。")
    add_picture(doc, FIG_DIR / "q1_v3_fig3_scenario_pareto.png", "图 3  城市通勤与长途出行场景下的 Pareto 权衡", width_cm=15.6)
    add_para(doc, "由图 3 可知，成本、续航和综合合规裕度之间存在明显权衡关系。城市通勤场景的续航约束相对较弱，因此低成本方案即可进入可行集；长途出行场景的续航约束更强，候选方案需要通过更大容量或更高轻量化水平满足续航要求。")
    add_picture(doc, FIG_DIR / "q1_v3_fig4_recommended_capacity.png", "图 4  推荐容量、续航裕度与合规裕度对比")
    add_para(doc, f"由图 4 可见，城市通勤与长途出行推荐方案的相对合规裕度分别为 {city['relative_compliance_margin']:.3f} 和 {long['relative_compliance_margin']:.3f}，说明推荐方案在满足续航需求的同时仍保留法规安全余量。综上，城市通勤方案主要以较低容量满足基本续航需求，长途出行方案则需要通过更高容量并配合轻量化水平来满足较高续航要求。")

    add_heading(doc, "7 小结与模型局限", 1)
    add_para(
        doc,
        f"本问围绕电池容量政策合规性判定与分场景容量选择建立了基础模型。模型以 GB 36980.1-2025 为硬性合规判定，将题目第三段涉及的续航、安全、体验和性能因素纳入综合合规裕度指标，并用能量密度--整备质量--电耗限值耦合模型刻画可行方案的物理联系。当前参数下，城市通勤场景推荐容量为 {city['capacity_kwh']:.1f} kWh，长途出行场景推荐容量为 {long['capacity_kwh']:.1f} kWh。上述结果可作为第二问进一步引入用户需求和企业偏好的基础。",
    )
    add_para(
        doc,
        "需要说明的是，题目未给出单项轻量化技术的减重和成本实测数据，因此本文数值计算采用包级轻量化情景；安全、体验和性能指标采用代理变量，尚不能完全替代实车测试指标；场景电耗修正系数也并非实测标定值。后续应进一步开展参数敏感性分析，检验能量密度、质量电耗系数、权重和场景电耗修正对推荐容量的影响。",
    )

    doc.save(OUTPUT_DOCX)
    print(f"Saved {OUTPUT_DOCX}")
    print(f"Equations prepared: {add_equation.counter}")


if __name__ == "__main__":
    main()
