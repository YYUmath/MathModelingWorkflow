from pathlib import Path

from latex2mathml.converter import convert as latex_to_mathml
from lxml import etree
from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_ALIGN_VERTICAL, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Inches, Pt, RGBColor


PROJECT = Path(__file__).resolve().parents[1]
OUTPUT = PROJECT / "08_paper" / "问题一_机理数学模型与参数影响规律.docx"
FIGURE = PROJECT / "06_figures" / "q1_mechanism_pathway.png"

BLUE = "1F4E79"
LIGHT_BLUE = "D9EAF7"
LIGHT_GRAY = "F2F4F7"
BODY_FONT = "宋体"
HEAD_FONT = "黑体"
MATH_FONT = "Cambria Math"
MML2OMML = Path(r"C:\Program Files\Microsoft Office\root\Office16\MML2OMML.XSL")
OMML_TRANSFORM = etree.XSLT(etree.parse(str(MML2OMML)))


def set_cell_shading(cell, fill):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = tc_pr.find(qn("w:shd"))
    if shd is None:
        shd = OxmlElement("w:shd")
        tc_pr.append(shd)
    shd.set(qn("w:fill"), fill)


def set_cell_margins(cell, top=100, start=120, bottom=100, end=120):
    tc = cell._tc
    tc_pr = tc.get_or_add_tcPr()
    tc_mar = tc_pr.first_child_found_in("w:tcMar")
    if tc_mar is None:
        tc_mar = OxmlElement("w:tcMar")
        tc_pr.append(tc_mar)
    for margin, value in (("top", top), ("start", start), ("bottom", bottom), ("end", end)):
        node = tc_mar.find(qn(f"w:{margin}"))
        if node is None:
            node = OxmlElement(f"w:{margin}")
            tc_mar.append(node)
        node.set(qn("w:w"), str(value))
        node.set(qn("w:type"), "dxa")


def mark_header_row(row):
    tr_pr = row._tr.get_or_add_trPr()
    tbl_header = tr_pr.find(qn("w:tblHeader"))
    if tbl_header is None:
        tbl_header = OxmlElement("w:tblHeader")
        tr_pr.append(tbl_header)
    tbl_header.set(qn("w:val"), "true")


def set_run_font(run, name=BODY_FONT, size=10.5, bold=False, color=None, italic=False):
    run.font.name = name
    run._element.get_or_add_rPr().rFonts.set(qn("w:eastAsia"), name)
    run._element.get_or_add_rPr().rFonts.set(qn("w:ascii"), name)
    run._element.get_or_add_rPr().rFonts.set(qn("w:hAnsi"), name)
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic
    if color:
        run.font.color.rgb = RGBColor.from_string(color)


def add_text(doc, text, bold_prefix=None):
    p = doc.add_paragraph()
    p.paragraph_format.first_line_indent = Cm(0.74)
    p.paragraph_format.line_spacing = 1.45
    p.paragraph_format.space_after = Pt(5)
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    if bold_prefix and text.startswith(bold_prefix):
        r1 = p.add_run(bold_prefix)
        set_run_font(r1, bold=True)
        r2 = p.add_run(text[len(bold_prefix):])
        set_run_font(r2)
    else:
        r = p.add_run(text)
        set_run_font(r)
    return p


def add_formula(doc, lines):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(3)
    p.paragraph_format.space_after = Pt(5)
    p.paragraph_format.line_spacing = 1.2
    for index, line in enumerate(lines):
        if index:
            p.add_run("\n")
        r = p.add_run(line)
        set_run_font(r, name=MATH_FONT, size=10.5)
    return p


def add_native_formula(doc, latex):
    """Insert a real editable Word equation (OMML), not a plain-text formula."""
    mathml = latex_to_mathml(latex)
    omml = OMML_TRANSFORM(etree.fromstring(mathml.encode("utf-8")))
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(3)
    p.paragraph_format.space_after = Pt(5)
    p._p.append(etree.fromstring(etree.tostring(omml)))
    return p


def add_heading(doc, text, level):
    p = doc.add_paragraph(style=f"Heading {level}")
    p.paragraph_format.keep_with_next = True
    r = p.add_run(text)
    set_run_font(r, name=HEAD_FONT, size=15 if level == 1 else 12, bold=True, color=BLUE)
    return p


def add_caption(doc, text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(3)
    p.paragraph_format.space_after = Pt(6)
    r = p.add_run(text)
    set_run_font(r, size=9.5, bold=True)


def add_table(doc, headers, rows, widths):
    table = doc.add_table(rows=1, cols=len(headers))
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    table.style = "Table Grid"
    mark_header_row(table.rows[0])
    for i, header in enumerate(headers):
        cell = table.rows[0].cells[i]
        cell.width = widths[i]
        cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        set_cell_shading(cell, LIGHT_BLUE)
        set_cell_margins(cell)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(header)
        set_run_font(r, size=9, bold=True)
    for row in rows:
        cells = table.add_row().cells
        for i, value in enumerate(row):
            cells[i].width = widths[i]
            cells[i].vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            set_cell_margins(cells[i])
            p = cells[i].paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT if i else WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.line_spacing = 1.15
            r = p.add_run(str(value))
            set_run_font(r, size=8.8)
    doc.add_paragraph().paragraph_format.space_after = Pt(1)
    return table


def configure_styles(doc):
    section = doc.sections[0]
    section.top_margin = Cm(2.2)
    section.bottom_margin = Cm(2.2)
    section.left_margin = Cm(2.5)
    section.right_margin = Cm(2.5)
    section.header_distance = Cm(1.2)
    section.footer_distance = Cm(1.2)

    normal = doc.styles["Normal"]
    normal.font.name = BODY_FONT
    normal._element.rPr.rFonts.set(qn("w:eastAsia"), BODY_FONT)
    normal.font.size = Pt(10.5)

    for level, size in ((1, 15), (2, 12), (3, 11)):
        style = doc.styles[f"Heading {level}"]
        style.font.name = HEAD_FONT
        style._element.rPr.rFonts.set(qn("w:eastAsia"), HEAD_FONT)
        style.font.size = Pt(size)
        style.font.bold = True
        style.font.color.rgb = RGBColor.from_string(BLUE)
        style.paragraph_format.space_before = Pt(12 if level == 1 else 8)
        style.paragraph_format.space_after = Pt(5)

    header = section.header.paragraphs[0]
    header.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    r = header.add_run("APMCM 2026 B题｜问题一")
    set_run_font(r, size=8.5, color="666666")

    footer = section.footer.paragraphs[0]
    footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = footer.add_run("高性能芯片热管理系统的优化问题")
    set_run_font(r, size=8, color="777777")


def build():
    doc = Document()
    configure_styles(doc)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(3)
    r = p.add_run("问题一：结构参数—性能指标机理数学模型")
    set_run_font(r, name=HEAD_FONT, size=20, bold=True, color=BLUE)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(14)
    r = p.add_run("基于等效几何、流动换热状态与性能指标函数的闭合降阶模型")
    set_run_font(r, size=10.5, color="555555")

    note = doc.add_table(rows=1, cols=1)
    note.alignment = WD_TABLE_ALIGNMENT.CENTER
    note.autofit = False
    cell = note.cell(0, 0)
    mark_header_row(note.rows[0])
    cell.width = Cm(15.5)
    set_cell_shading(cell, LIGHT_GRAY)
    set_cell_margins(cell, 140, 180, 140, 180)
    p = cell.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    r = p.add_run("证据边界：本问仅使用传热与流动基本机理、附件1的结构和工况条件建立模型，不调用问题二代理模型的拟合曲线、预测数值或极值位置。")
    set_run_font(r, size=9.5, bold=True, color="7A5A00")

    add_heading(doc, "1 问题分析", 1)
    add_text(doc, "歧管式微通道热管理系统同时包含芯片与封装材料中的固体导热、冷却液在微通道和针肋区域内的对流换热，以及歧管、转弯、收缩扩张和针肋绕流产生的流动损失。针肋宽度比、歧管深高比和针肋排数并不直接决定热阻、压降和温度非均匀性，而是先改变几何域、有效换热面积、流通面积、水力直径、局部阻力和支路流量分配，再通过速度场、压力场与温度场共同作用于三项指标。")
    add_text(doc, "因此，本问先用流固共轭控制方程建立物理母模型，再构造“结构参数—等效几何量—流动与换热状态量—性能指标”的三层闭合降阶函数。该方法不仅解释作用路径，而且能够将三项性能指标明确写成 a、b、n 的复合函数。")

    if FIGURE.exists():
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.keep_with_next = True
        p.add_run().add_picture(str(FIGURE), width=Inches(6.1))
        doc_pr = doc.inline_shapes[-1]._inline.docPr
        doc_pr.set("title", "问题一机理作用路径图")
        doc_pr.set("descr", "结构参数通过几何换热、阻力与流量分配改变流固耦合场，最终影响热阻、压降和温度非均匀性。")
        add_caption(doc, "图1 结构参数—流固耦合场—性能指标机理链")

    add_heading(doc, "2 模型假设与符号说明", 1)
    add_heading(doc, "2.1 模型假设", 2)
    assumptions = [
        ("稳态不可压缩单相流", "题面给定固定质量流量和去离子水冷却介质", "不能描述启动瞬态和相变"),
        ("材料物性近似恒定", "题面给出固定物性参数，且缺少物性随温度变化函数", "温差过大时误差增加"),
        ("流固界面无滑移且温度、热流连续", "符合共轭传热界面条件", "忽略界面接触热阻"),
        ("芯片体热源均匀分布", "与题面给定体热源强度相匹配", "不描述工作负载热点迁移"),
        ("温度非均匀性采用可标定物理代理", "题包未明确其精确统计定义，以流量失配和热扩散刻画形成机制", "获得官方定义后需替换指标层"),
    ]
    add_table(doc, ["假设", "采用理由", "违反时风险"], assumptions, [Cm(4.2), Cm(6.4), Cm(4.4)])

    add_heading(doc, "2.2 主要符号", 2)
    symbols = [
        ("a=dₚ/wc", "针肋宽度比", "1"),
        ("b=Hm/Hc", "歧管深高比", "1"),
        ("n", "单个歧管单元内沿流向的针肋排数", "排，整数"),
        ("u, p, Tf, Ts", "速度、压力、流体温度和固体温度场", "m/s，Pa，K，K"),
        ("Aht, Af, Dh", "有效换热面积、流通面积和水力直径", "m²，m²，m"),
        ("R*, Δp*, U*", "无量纲热阻、压降和温度非均匀性", "1"),
    ]
    add_table(doc, ["符号", "含义", "单位"], symbols, [Cm(4.2), Cm(7.5), Cm(3.3)])

    add_heading(doc, "3 流固共轭传热母模型", 1)
    add_text(doc, "令结构参数向量为 x=(a,b,n)。不同结构参数对应不同流体域 Ωf(x)、固体域 Ωs(x) 和流固界面 Γfs(x)。在稳态、不可压缩条件下，流体域满足质量守恒、动量守恒和能量守恒。")
    add_formula(doc, [
        "∇·u = 0",
        "ρf(u·∇)u = −∇p + μf∇²u",
        "ρfcp,f(u·∇Tf) = kf∇²Tf",
    ])
    add_text(doc, "芯片热源区域中的固体温度场满足含体热源的稳态导热方程，其他无体热源固体区域令 q'''=0。")
    add_formula(doc, ["∇·(ks∇Ts) + q''' = 0"])
    add_text(doc, "流固界面采用无滑移条件，并要求温度与法向热流连续：")
    add_formula(doc, [
        "u = 0,    Tf = Ts",
        "kf ∂Tf/∂n = ks ∂Ts/∂n",
    ])
    add_text(doc, "由此，结构参数通过几何域改变控制方程的解，并进一步形成三项性能输出。为获得可直接计算的结构—性能关系，下面将该母模型降阶并闭合为显式复合函数：")
    add_formula(doc, [
        "(u, p, Tf, Ts) = S(a,b,n)",
        "(R*, Δp*, U*) = F(a,b,n; θ)",
    ])
    add_text(doc, "其中，θ 包含固定几何尺寸、材料物性、工况参数和需要标定的经验系数。控制方程确定模型的守恒基础，以下三层函数负责把 a、b、n 逐层传递到三项性能指标。")

    add_heading(doc, "4 第一层：结构参数到等效几何量", 1)
    add_text(doc, "设微通道特征宽度为 wc、针肋高度为 Hₚ、每排横向针肋数为 m。采用保持体积、湿周和阻塞作用的等效方柱表示，则针肋宽度、歧管高度和针肋总数为：")
    add_formula(doc, ["dₚ(a) = awc,    Hm(b) = bHc,    Nₚ(n) = mn"])
    add_text(doc, "由针肋总体积和侧壁面积，可将针肋区孔隙率、有效流通面积与总换热面积写为：")
    add_formula(doc, [
        "ε(a,n) = 1 − Cvna²",
        "Af(a,n) = Af,0(1 − Cvna²)",
        "Aht(a,n) = A0(1 + CAna)",
    ])
    add_text(doc, "利用水力直径 Dh=4Vf/Aw，将针肋区等效水力直径参数化为：")
    add_formula(doc, ["Dh,p(a,n) = Dh,0(1 − Cvna²)/(1 + Cwna)"])
    add_text(doc, "该式表明，增大 a 或 n 会增加湿周和阻塞程度、降低孔隙率与水力直径。歧管截面积和水力直径则为：")
    add_formula(doc, [
        "Am(b) = Am,0b",
        "Dh,m(b) = 2WmHcb/(Wm + Hcb)",
    ])
    add_text(doc, "Cv、CA 和 Cw 由固定结构尺寸确定。上述等效关系不是对具体三维几何的逐点重建，而是将结构参数连接到控制方程中关键物理量的降阶函数。")

    add_heading(doc, "5 第二层：等效几何量到流动与换热状态量", 1)
    add_heading(doc, "5.1 流速、Reynolds 数与分段压降", 2)
    add_text(doc, "固定体积流量 Qv 时，针肋区与歧管区平均速度及 Reynolds 数为：")
    add_formula(doc, [
        "up(a,n) = Qv/[Af,0(1 − Cvna²)],    um(b) = Qv/(Am,0b)",
        "Rep(a,n) = ρupDh,p/μ,    Rem(b) = ρumDh,m/μ",
    ])
    add_text(doc, "将总压降分解为歧管段、无针肋微通道段和针肋阵列段：")
    add_formula(doc, [
        "Δp(a,b,n) = Δpm(b) + Δpc(a,n) + Δpp(a,n)",
        "Δpm = [fm(Rem)Lm/Dh,m + Km]ρum²/2",
        "Δpc = fc(Rep)Lcρup²/(2Dh,p)",
        "Δpp = mnKp(a,Rep)ρup²/2",
    ])
    add_text(doc, "为体现针肋宽度增加带来的阻塞增强，单个针肋等效阻力系数写为：")
    add_formula(doc, ["Kp(a,Rep) = CK aʳᴷ(1−a)⁻ˢᴷ Rep⁻ᵗᴷ"])

    add_heading(doc, "5.2 流量分配与有效换热", 2)
    add_text(doc, "歧管轴向压差相对于支路压降越大，支路流量越不均匀。定义流量分配失配数和流量不均匀度：")
    add_formula(doc, [
        "Λ(a,b,n) = Δpm(b)/[Δpc(a,n)+Δpp(a,n)]",
        "Mq(a,b,n) = CqΛ/(1+Λ)",
    ])
    add_text(doc, "针肋重复扰动、Reynolds 数和孔隙率共同决定局部换热强度。采用满足上述机理的参数化 Nusselt 数关联式：")
    add_formula(doc, [
        "Nu(a,n) = Nu0 + ChRepʳʰPrˢʰ[na/(1−Cvna²)]ᵗʰ",
        "h̄(a,n) = kfNu/Dh,p",
        "ηq(a,b,n) = 1/[1+CηMq²],    heff(a,b,n) = ηqh̄",
    ])
    add_text(doc, "ηq 表示流量不均匀对换热面积利用率的折减；当各支路供液趋于均匀时，Mq 减小，ηq 趋近于 1。")

    add_heading(doc, "6 第三层：状态量到三项性能指标", 1)
    add_heading(doc, "6.1 无量纲热阻与压降", 2)
    add_formula(doc, [
        "Rth(a,b,n) = Rcond + Rspread + 1/[ηfheff(a,b,n)Aht(a,n)]",
        "R*(a,b,n) = Rth(a,b,n)/Rref",
        "Δp*(a,b,n) = [Δpm(b)+Δpc(a,n)+Δpp(a,n)]/Δpref",
    ])
    add_text(doc, "上述表达式已将热阻和压降明确写成 a、b、n 的复合函数。")

    add_heading(doc, "6.2 无量纲温度非均匀性", 2)
    add_text(doc, "支路流量失配会造成局部换热系数差异，而固体热扩散会平滑温差。定义对流热阻占总热阻的比例 βT=Rconv/Rth，并构造可标定的温度非均匀性物理代理：")
    add_formula(doc, [
        "Rconv(a,b,n) = 1/[ηfheff(a,b,n)Aht(a,n)]",
        "βT(a,b,n) = Rconv(a,b,n)/Rth(a,b,n)",
        "U*(a,b,n) = [U0 + CTβT(a,b,n)rhMq(a,b,n) + CsRspread]/Uref",
    ])
    add_text(doc, "该表达式不声称等同于附件未公开的精确统计定义，而是以明确物理机制建立可标定关系；若获得官方定义，仅需替换指标层，不改变前两层结构。")

    add_heading(doc, "6.3 最终闭合模型", 2)
    add_text(doc, "为避免将最终模型停留在抽象映射，下列公式将结构参数到状态量、再到三项性能指标的函数完整展开。以下均为可在 Word 中编辑的原生数学公式。")

    add_heading(doc, "6.3.1 结构参数—等效几何函数", 3)
    add_native_formula(doc, r"\varepsilon(a,n)=1-C_vna^2")
    add_native_formula(doc, r"A_f(a,n)=A_{f,0}\left(1-C_vna^2\right)")
    add_native_formula(doc, r"A_{\mathrm{ht}}(a,n)=A_0\left(1+C_Ana\right)")
    add_native_formula(doc, r"D_{h,p}(a,n)=D_{h,0}\frac{1-C_vna^2}{1+C_wna}")
    add_native_formula(doc, r"A_m(b)=A_{m,0}b")
    add_native_formula(doc, r"D_{h,m}(b)=\frac{2W_mH_cb}{W_m+H_cb}")

    add_heading(doc, "6.3.2 等效几何—流动换热状态函数", 3)
    add_native_formula(doc, r"u_p(a,n)=\frac{Q_v}{A_{f,0}(1-C_vna^2)}")
    add_native_formula(doc, r"u_m(b)=\frac{Q_v}{A_{m,0}b}")
    add_native_formula(doc, r"Re_p(a,n)=\frac{\rho u_p(a,n)D_{h,p}(a,n)}{\mu}")
    add_native_formula(doc, r"Re_m(b)=\frac{\rho u_m(b)D_{h,m}(b)}{\mu}")
    add_native_formula(doc, r"\Delta p_m(b)=\left[f_m(Re_m)\frac{L_m}{D_{h,m}(b)}+K_m\right]\frac{\rho u_m^2(b)}{2}")
    add_native_formula(doc, r"\Delta p_c(a,n)=f_c(Re_p)\frac{L_c}{D_{h,p}(a,n)}\frac{\rho u_p^2(a,n)}{2}")
    add_native_formula(doc, r"K_p(a,Re_p)=C_K\frac{a^{r_K}}{(1-a)^{s_K}}Re_p^{-t_K}")
    add_native_formula(doc, r"\Delta p_p(a,n)=mnK_p(a,Re_p)\frac{\rho u_p^2(a,n)}{2}")
    add_native_formula(doc, r"\Lambda(a,b,n)=\frac{\Delta p_m(b)}{\Delta p_c(a,n)+\Delta p_p(a,n)}")
    add_native_formula(doc, r"M_q(a,b,n)=C_q\frac{\Lambda(a,b,n)}{1+\Lambda(a,b,n)}")
    add_native_formula(doc, r"Nu(a,n)=Nu_0+C_hRe_p^{r_h}Pr^{s_h}\left(\frac{na}{1-C_vna^2}\right)^{t_h}")
    add_native_formula(doc, r"\bar h(a,n)=\frac{k_fNu(a,n)}{D_{h,p}(a,n)}")
    add_native_formula(doc, r"\eta_q(a,b,n)=\frac{1}{1+C_\eta M_q^2(a,b,n)}")
    add_native_formula(doc, r"h_{\mathrm{eff}}(a,b,n)=\eta_q(a,b,n)\bar h(a,n)")

    add_heading(doc, "6.3.3 结构参数—性能指标最终函数", 3)
    add_text(doc, "将上述中间函数代入性能指标定义，得到问题一最终数学模型：")
    add_native_formula(doc, r"R^*(a,b,n)=\frac{R_{\mathrm{cond}}+R_{\mathrm{spread}}+\frac{1}{\eta_fA_{\mathrm{ht}}(a,n)h_{\mathrm{eff}}(a,b,n)}}{R_{\mathrm{ref}}}")
    add_native_formula(doc, r"\Delta p^*(a,b,n)=\frac{\Delta p_m(b)+\Delta p_c(a,n)+\Delta p_p(a,n)}{\Delta p_{\mathrm{ref}}}")
    add_native_formula(doc, r"R_{\mathrm{conv}}(a,b,n)=\frac{1}{\eta_fA_{\mathrm{ht}}(a,n)h_{\mathrm{eff}}(a,b,n)}")
    add_native_formula(doc, r"\beta_T(a,b,n)=\frac{R_{\mathrm{conv}}(a,b,n)}{R_{\mathrm{th}}(a,b,n)}")
    add_native_formula(doc, r"U^*(a,b,n)=\frac{U_0+C_T\beta_T(a,b,n)r_hM_q(a,b,n)+C_sR_{\mathrm{spread}}}{U_{\mathrm{ref}}}")
    add_native_formula(doc, r"\boxed{\left(R^*,\Delta p^*,U^*\right)=\mathbf F(a,b,n;\boldsymbol\theta)}")
    add_text(doc, "以上模型不是符号占位：给定结构参数 a、b、n 及参数向量 θ 后，可按 6.3.1、6.3.2、6.3.3 的顺序计算三项性能指标。θ 中的固定尺寸由附件 1 给定或量取，关联式系数需由独立文献、CFD 或实验标定。")

    add_heading(doc, "7 三个结构参数的影响规律", 1)
    directions = [
        ("针肋宽度比 a", "换热面积、导热截面增加", "流通面积减小，局部阻塞增强", "具有上升倾向", "可能存在折中或非单调变化"),
        ("歧管深高比 b", "通过流量分配间接影响换热", "歧管速度降低，水力直径增大", "歧管段具有下降倾向；系统总方向待求解", "取决于支路流量分配"),
        ("针肋排数 n", "总换热面积与重复扰动增加", "累计局部阻力增加", "通常上升", "可能存在最佳整数排数"),
    ]
    add_table(doc, ["参数", "传热作用", "流动作用", "压降规律", "热阻与均匀性规律"], directions,
              [Cm(2.6), Cm(3.4), Cm(3.4), Cm(3.0), Cm(3.8)])
    add_text(doc, "三个参数之间还存在显著交互：a×n 共同决定总针肋面积、阻塞程度与累计局部阻力；b×a 和 b×n 则通过歧管供液能力调节不同针肋结构中的实际流速。因此，单因素机理规律用于解释主要作用路径，最终定量响应仍需在后续模型中综合求解。")

    add_heading(doc, "8 三项指标作为综合评价依据的合理性", 1)
    indicators = [
        ("热阻", "整体散热能力和单位热负荷温升", "不能反映泵功代价，也可能掩盖局部热点"),
        ("压降", "固定流量下的泵功代价和供液难度", "只追求低压降可能牺牲换热能力"),
        ("温度非均匀性", "局部热点、热应力差异和可靠性风险", "温度均匀不代表整体温度足够低"),
    ]
    add_table(doc, ["指标", "工程意义", "单独使用的不足"], indicators, [Cm(3), Cm(6), Cm(7.2)])
    add_text(doc, "三项指标分别覆盖散热效率、流动能耗与热点可靠性，且彼此存在天然冲突，因此将其共同作为后续多目标优化的评价指标具有工程合理性。")

    add_heading(doc, "9 本问结论与适用边界", 1)
    add_text(doc, "本问先由传热与流动守恒方程建立物理母模型，再通过等效几何函数、流动换热状态函数和性能指标函数，将针肋宽度比、歧管深高比和整数针肋排数逐层传递至无量纲热阻、压降和温度非均匀性，最终形成闭合关系 (R*,Δp*,U*)=F(a,b,n;θ)。")
    add_text(doc, "当前缺少的固定尺寸、关联式系数和归一化基准只影响模型参数的标定值，不影响已建立的函数结构。温度非均匀性采用可标定物理代理，获得官方定义后可替换指标层。问题二可用于数据代理与独立验证，但其拟合结果不能反向定义或证明本问模型。")

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    doc.save(OUTPUT)
    print(OUTPUT)


if __name__ == "__main__":
    build()
