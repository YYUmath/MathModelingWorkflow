"""Export Question 3 final paper section to Word with native OMML equations."""

from __future__ import annotations

from pathlib import Path

import pandas as pd
from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import qn
from docx.shared import Cm, Pt
from latex2mathml.converter import convert as latex_to_mathml
from lxml import etree


PROJECT_ROOT = Path(__file__).resolve().parents[1]
PAPER_DIR = PROJECT_ROOT / "08_paper"
FIG_DIR = PROJECT_ROOT / "06_figures"
TABLE_DIR = PROJECT_ROOT / "07_tables"
AUDIT_DIR = PROJECT_ROOT / "09_audit"
OUTPUT_DOCX = PAPER_DIR / "q3_final_paper_section.docx"
OUTPUT_MD = PAPER_DIR / "q3_final_paper_section.md"
OFFICE_MML2OMML = Path(r"C:\Program Files\Microsoft Office\root\Office16\MML2OMML.XSL")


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


def add_text(paragraph, text: str, size: float = 10.5) -> None:
    run = paragraph.add_run(str(text))
    set_run_font(run, size=size)


def add_para(doc: Document, text: str) -> None:
    p = doc.add_paragraph()
    set_paragraph(p)
    add_text(p, text)


def add_heading(doc: Document, text: str, level: int = 1) -> None:
    p = doc.add_heading(text, level=level)
    p.paragraph_format.space_before = Pt(6 if level == 1 else 3)
    p.paragraph_format.space_after = Pt(4)
    for run in p.runs:
        set_run_font(run, east_asia="黑体", size=14 if level == 1 else 12)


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
    for j, header in enumerate(headers):
        p = table.rows[0].cells[j].paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        add_text(p, header, size=8.2)
    for row in rows:
        cells = table.add_row().cells
        for j, value in enumerate(row):
            p = cells[j].paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_after = Pt(0)
            add_text(p, value, size=8.2)


def add_picture(doc: Document, path: Path, caption: str, width_cm: float = 14.2) -> None:
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.add_run().add_picture(str(path), width=Cm(width_cm))
    add_caption(doc, caption)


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


def build_transformer():
    if not OFFICE_MML2OMML.exists():
        raise FileNotFoundError(f"Office MathML transformer not found: {OFFICE_MML2OMML}")
    return etree.XSLT(etree.parse(str(OFFICE_MML2OMML)))


def latex_to_omml_xml(latex: str, transformer) -> str:
    mathml = latex_to_mathml(latex)
    omml = transformer(etree.fromstring(mathml.encode("utf-8")))
    return etree.tostring(omml.getroot(), encoding="unicode")


def add_equation(doc: Document, latex: str, transformer, failures: list[tuple[int, str, str]]) -> None:
    add_equation.counter += 1
    table = doc.add_table(rows=1, cols=2)
    remove_table_borders(table)
    table.autofit = False
    table.columns[0].width = Cm(13.8)
    table.columns[1].width = Cm(1.6)

    p = table.cell(0, 0).paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(2)
    try:
        p._p.append(parse_xml(latex_to_omml_xml(latex, transformer)))
    except Exception as exc:
        failures.append((add_equation.counter, latex, str(exc)))
        run = p.add_run(latex)
        set_run_font(run, east_asia="Cambria Math", latin="Cambria Math", size=10.5)

    pn = table.cell(0, 1).paragraphs[0]
    pn.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    rn = pn.add_run(f"({add_equation.counter})")
    set_run_font(rn, size=10.5)


add_equation.counter = 0


def fmt(value: float, digits: int = 2) -> str:
    if pd.isna(value):
        return "-"
    return f"{float(value):.{digits}f}"


def build_markdown(
    opt_city: pd.Series,
    opt_long: pd.Series,
    gain: pd.DataFrame,
    sens: pd.DataFrame,
    robust: pd.DataFrame,
    decision: pd.DataFrame,
) -> str:
    """Write a Markdown backup of the same paper section."""

    long_gain = gain[(gain["scenario"] == "long") & (gain["lightweight_level"] == "P_CTC_AL")].iloc[0]
    best_eff = gain[(gain["scenario"] == "long") & (gain["lightweight_level"] != "P0")].sort_values("gain_per_10k_yuan", ascending=False).iloc[0]
    dens = sens[(sens["scenario"] == "long") & (sens["parameter"] == "density_lambda")].iloc[0]
    cost = sens[(sens["scenario"] == "long") & (sens["parameter"] == "battery_cost_yuan_per_kwh")].iloc[0]
    tau = sens[(sens["scenario"] == "long") & (sens["parameter"] == "ecl_tau")].iloc[0]
    r_city = robust[robust["scenario"] == "city"].iloc[0]
    r_long = robust[robust["scenario"] == "long"].iloc[0]

    return f"""# 第三问：技术减重与关键参数扰动下的容量增益分析

第三问在第一问政策合规候选集和第二问分场景容量优化模型基础上展开。本文不重新定义容量、整备质量和认证电耗关系，而是把电池能量密度、轻量化减重幅度、电池单价、轻量化成本系数和电耗限值标准作为扰动参数，分析其对容量配置空间和代表性最优解的影响。第三问的代表性方案排序沿用第二问六目标口径，即在第一问成本、续航和综合合规裕度三目标基础上，同时考虑续航需求适配、政策合规和轻量化三个新增目标；所有扰动情景均继承第一问 `CM<3500 kg` 的整车质量约束。

题面只给出 CTP/CTC/CTB 电池集成技术和全铝车身轻量化技术可实现 100--200 kg 综合减重，未给出各单项技术实测减重量。因此，本文采用等效技术组合情景表示不同技术路线，不把情景值解释为真实企业测试数据。

基准情景下，城市通勤代表性最优容量为 {fmt(opt_city['capacity_kwh'])} kWh，长途出行代表性最优容量为 {fmt(opt_long['capacity_kwh'])} kWh，二者均选择 CTC+全铝深度轻量化组合。相对于无轻量化，长途场景下 CTC+全铝组合使容量需求下界下降 {fmt(long_gain['lower_bound_gain_kwh'])} kWh；单位成本容量收益最高的组合为 {best_eff['lightweight_short_label']}，达到 {fmt(best_eff['gain_per_10k_yuan'])} kWh/万元。

敏感性分析显示，长途场景下电池单价对成本最敏感，成本敏感性为 {fmt(cost['cost_sensitivity'], 3)}；能量密度技术水平对最优容量的敏感性为 {fmt(dens['capacity_sensitivity'], 3)}；电耗限值标准系数在当前基准可行域内没有引起代表性方案切换，其敏感性为 {fmt(tau['capacity_sensitivity'], 3)}。鲁棒性抽样中，城市和长途场景可行率均为 {fmt(r_city['feasible_rate'] * 100, 1)}%，容量 5%--95% 区间分别为 [{fmt(r_city['capacity_q05_kwh'])}, {fmt(r_city['capacity_q95_kwh'])}] kWh 和 [{fmt(r_long['capacity_q05_kwh'])}, {fmt(r_long['capacity_q95_kwh'])}] kWh。
"""


def main() -> None:
    PAPER_DIR.mkdir(parents=True, exist_ok=True)
    AUDIT_DIR.mkdir(parents=True, exist_ok=True)

    opt = pd.read_csv(TABLE_DIR / "q3_final_base_optima.csv")
    gain = pd.read_csv(TABLE_DIR / "q3_final_technology_gain.csv")
    sens = pd.read_csv(TABLE_DIR / "q3_final_sensitivity.csv")
    robust = pd.read_csv(TABLE_DIR / "q3_final_robustness_summary.csv")
    decision = pd.read_csv(TABLE_DIR / "q3_final_decision_mapping.csv")

    opt_city = opt[opt["scenario"] == "city"].iloc[0]
    opt_long = opt[opt["scenario"] == "long"].iloc[0]
    long_gain = gain[(gain["scenario"] == "long") & (gain["lightweight_level"] == "P_CTC_AL")].iloc[0]
    best_eff = gain[(gain["scenario"] == "long") & (gain["lightweight_level"] != "P0")].sort_values("gain_per_10k_yuan", ascending=False).iloc[0]
    dens_long = sens[(sens["scenario"] == "long") & (sens["parameter"] == "density_lambda")].iloc[0]
    cost_long = sens[(sens["scenario"] == "long") & (sens["parameter"] == "battery_cost_yuan_per_kwh")].iloc[0]
    tau_long = sens[(sens["scenario"] == "long") & (sens["parameter"] == "ecl_tau")].iloc[0]
    r_city = robust[robust["scenario"] == "city"].iloc[0]
    r_long = robust[robust["scenario"] == "long"].iloc[0]

    OUTPUT_MD.write_text(build_markdown(opt_city, opt_long, gain, sens, robust, decision), encoding="utf-8")

    transformer = build_transformer()
    failures: list[tuple[int, str, str]] = []
    add_equation.counter = 0

    doc = Document()
    style_doc(doc)

    title = doc.add_paragraph()
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    title.paragraph_format.space_after = Pt(8)
    run = title.add_run("第三问：技术减重与关键参数扰动下的容量增益分析")
    set_run_font(run, east_asia="黑体", size=16)

    add_heading(doc, "1 问题分析", 1)
    add_para(
        doc,
        "第三问要求选取电池能量密度、轻量化减重幅度、电池单价、轻量化成本系数和电耗限值标准等关键参数，构建技术减重与电池容量增益的量化模型，并进一步分析不同轻量化技术对容量配置空间的影响。该问与第二问的关系是递进关系：第二问在第一问成本、续航和综合合规裕度三目标基础上，加入续航适配、政策合规和轻量化目标，给出基准场景下的六目标容量优化结果；第三问则考察关键技术和经济参数变化时，该结果是否稳定、容量区间如何移动以及企业研发和成本控制应优先关注哪些因素。",
    )
    add_para(
        doc,
        "题面虽然点名 CTP、CTB、CTC 电池集成技术和全铝车身轻量化技术，但只给出综合轻量化可实现 100--200 kg 整车减重，没有给出单项技术的真实减重和成本。为避免引入无法核验的数据，本文将其处理为等效技术组合情景，用综合减重幅度刻画不同技术路线对整备质量和容量配置空间的影响。",
    )

    add_heading(doc, "2 模型假设", 1)
    assumptions = [
        "第三问沿用第一问和第二问的基准车型、容量定义、整备质量计算、认证电耗计算和 GB 36980.1-2025 电耗限值判定口径。",
        "所有扰动情景均继承第一问整车质量约束，即 CM<3500 kg。",
        "电池能量密度变化表示技术可达能量密度区间变化，不改变容量定义式。",
        "CTP、CTB、CTC 和全铝车身只作为等效技术组合情景，不解释为单项技术真实实测减重量。",
        "电池单价和轻量化成本系数只影响成本代理和经济性评价，不改变整车质量、电耗限值和续航计算公式。",
        "Monte Carlo 抽样表示情景鲁棒性分析，不表示真实市场概率预测。",
    ]
    for item in assumptions:
        add_para(doc, item)

    add_heading(doc, "3 符号说明", 1)
    symbol_rows = [
        ["符号", "含义"],
        ["s", "使用场景，取城市通勤或长途出行"],
        ["z_j", "是否采用轻量化技术 j 的 0-1 变量"],
        ["L", "等效轻量化减重幅度，单位 kg"],
        ["x", "电池容量，单位 kWh"],
        ["X_s", "场景 s 下的容量配置区间"],
        ["G_s", "技术减重带来的容量增益"],
        ["c_b", "电池单价，单位 元/kWh"],
        ["c_L", "轻量化成本系数，单位 元/kg"],
        ["tau", "电耗限值标准松紧系数"],
    ]
    add_table(doc, symbol_rows[0], symbol_rows[1:], "表 1  第三问主要符号")

    add_heading(doc, "4 模型建立", 1)
    add_para(
        doc,
        "第三问的模型建立围绕敏感性分析和鲁棒性分析展开。第一问和第二问已经建立了政策合规判定模型、容量配置空间和分场景最优容量模型，因此本问不再重复容量、整备质量、认证电耗和场景续航的推导，而是把前两问模型作为基准求解器，研究关键参数扰动后容量区间、代表性最优容量和技术组合选择的变化。",
    )
    add_para(doc, "为简化记号，记前两问形成的场景优化求解器为：")
    add_equation(doc, r"\mathcal{M}_s(\boldsymbol{\theta})\longrightarrow \{x_s^*,C_s^*,X_s,\boldsymbol{z}_s^*,I_s\}", transformer, failures)
    add_para(doc, "式中，x_s^* 为场景 s 下的代表性最优容量，C_s^* 为相应成本代理，X_s 为容量配置区间，z_s^* 为推荐技术组合，I_s 表示该参数情景下是否存在可行解。若需要单独考察某一技术组合 z 对容量配置空间的影响，则使用固定组合求解器 M_s(theta,z)，其输出为固定技术组合下的容量区间 X_s(theta,z)。")

    add_heading(doc, "4.1 关键参数选取与扰动参数体系", 2)
    add_para(doc, "根据题目要求，选取电池能量密度技术水平、轻量化减重幅度、电池单价、轻量化成本系数和电耗限值标准松紧程度作为第三问关键参数：")
    add_equation(doc, r"\boldsymbol{\theta}=(\lambda_e,\lambda_L,c_b,c_L,\tau)", transformer, failures)
    add_para(doc, "其中，lambda_e 表示电池能量密度技术水平系数，lambda_L 表示轻量化减重幅度系数，c_b 表示电池单价，c_L 表示轻量化成本系数，tau 表示电耗限值标准系数。")
    add_para(doc, "电池能量密度变化通过改变可达能量密度区间进入前两问模型：")
    add_equation(doc, r"e_b\in[\lambda_e e_{b,\min},\lambda_e e_{b,\max}]", transformer, failures)
    add_para(doc, "电耗限值标准变化通过系数 tau 作用于 GB 36980.1-2025 电耗限值：")
    add_equation(doc, r"E_{\lim}^{(\tau)}=\tau E_{\lim}", transformer, failures)
    add_para(doc, "电池单价和轻量化成本系数不改变可行域，而通过成本函数影响代表性最优解的经济性：")
    add_equation(doc, r"C=c_bx+c_LL", transformer, failures)
    add_para(doc, "以上参数分别对应题目中的技术进步、轻量化强度、成本变化和政策标准变化，是后续敏感性和鲁棒性分析的输入。")

    add_heading(doc, "4.2 技术减重与电池容量增益量化模型", 2)
    add_para(doc, "为刻画 CTP、CTB、CTC 电池集成技术和全铝车身技术的影响，设轻量化技术集合为：")
    add_equation(doc, r"\mathcal{T}=\{\mathrm{CTP},\mathrm{CTB},\mathrm{CTC},\mathrm{AL}\}", transformer, failures)
    add_para(doc, "对任一技术 j，引入 0-1 变量表示是否采用该技术：")
    add_equation(doc, r"z_j\in\{0,1\},\quad j\in\mathcal{T}", transformer, failures)
    add_para(doc, "考虑不同技术之间可能存在结构重叠，技术组合的等效减重写为：")
    add_equation(doc, r"L(\boldsymbol{z})=\sum_{j\in\mathcal{T}}d_jz_j-\sum_{i<j}\omega_{ij}z_iz_j", transformer, failures)
    add_para(doc, "题面未给出单项技术减重实测值，因此本文采用等效技术组合情景，将无轻量化、CTP、CTB、CTC、CTC+全铝分别对应不同综合减重水平。记等效技术组合集合为：")
    add_equation(doc, r"\mathcal{Z}=\{P_0,P_{\mathrm{CTP}},P_{\mathrm{CTB}},P_{\mathrm{CTC}},P_{\mathrm{CTC+AL}}\}", transformer, failures)
    add_para(doc, "其中 P0 是无轻量化对照，其他组合的综合减重落在题面给出的 100--200 kg 范围内。轻量化幅度扰动下的实际减重量为：")
    add_equation(doc, r"L(\boldsymbol{z},\lambda_L)=\lambda_LL(\boldsymbol{z})", transformer, failures)
    add_para(doc, "给定技术组合和参数向量后，调用固定组合求解器，得到场景 s 下容量配置区间：")
    add_equation(doc, r"X_s(\boldsymbol{\theta},\boldsymbol{z})=[x_{s,\min}(\boldsymbol{\theta},\boldsymbol{z}),x_{s,\max}(\boldsymbol{\theta},\boldsymbol{z})]", transformer, failures)
    add_para(doc, "以无轻量化方案为基准，技术减重带来的容量需求下界收益定义为：")
    add_equation(doc, r"G_s^{\mathrm{need}}(\boldsymbol{z})=x_{s,\min}(\boldsymbol{\theta}_0,\boldsymbol{0})-x_{s,\min}(\boldsymbol{\theta}_0,\boldsymbol{z})", transformer, failures)
    add_para(doc, "该指标表示采用技术组合后，为满足相同场景需求所需的最低电池容量下降了多少。若关注容量配置空间本身，则定义容量区间宽度增益：")
    add_equation(doc, r"G_s^{\mathrm{width}}(\boldsymbol{z})=\left[x_{s,\max}(\boldsymbol{\theta}_0,\boldsymbol{z})-x_{s,\min}(\boldsymbol{\theta}_0,\boldsymbol{z})\right]-\left[x_{s,\max}(\boldsymbol{\theta}_0,\boldsymbol{0})-x_{s,\min}(\boldsymbol{\theta}_0,\boldsymbol{0})\right]", transformer, failures)
    add_para(doc, "为比较技术路线的成本效率，定义单位轻量化成本带来的容量收益：")
    add_equation(doc, r"\eta_s(\boldsymbol{z})=\frac{G_s^{\mathrm{need}}(\boldsymbol{z})}{c_LL(\boldsymbol{z})/10000}", transformer, failures)
    add_para(doc, "该指标越大，说明单位成本释放容量需求下界的能力越强，更适合成本敏感车型平台。")

    add_heading(doc, "4.3 配置空间与能量密度影响分析模型", 2)
    add_para(doc, "不同轻量化技术对容量配置空间的影响，本质上体现为不同等效减重水平下容量区间的平移和扩张。因此，对每个场景和技术组合，计算容量区间变化量：")
    add_equation(doc, r"\Delta X_s(\boldsymbol{z})=\left(x_{s,\min}(\boldsymbol{\theta}_0,\boldsymbol{z})-x_{s,\min}(\boldsymbol{\theta}_0,\boldsymbol{0}),\ x_{s,\max}(\boldsymbol{\theta}_0,\boldsymbol{z})-x_{s,\max}(\boldsymbol{\theta}_0,\boldsymbol{0})\right)", transformer, failures)
    add_para(doc, "若容量下界下降明显，说明轻量化技术缓解了续航需求对容量的压力；若容量上界增加或区间宽度增加，说明轻量化技术扩大了车企可选择的容量配置空间。")
    add_para(doc, "电池能量密度变化对最优容量的影响通过能量密度技术水平系数 lambda_e 分析。对给定 lambda_e，不重新定义目标函数，而是直接调用全局求解器得到：")
    add_equation(doc, r"x_s^*(\lambda_e),\boldsymbol{z}_s^*(\lambda_e)=\mathcal{M}_s(\lambda_e,\lambda_L,c_b,c_L,\tau)", transformer, failures)
    add_para(doc, "比较不同 lambda_e 下的 x_s^* 和 z_s^*，即可判断能量密度提升是改变推荐容量、改变技术组合，还是主要体现为成本和质量余量变化。")

    add_heading(doc, "4.4 参数敏感性与鲁棒性模型", 2)
    add_para(doc, "第三问的核心是讨论参数变化对最优解的影响程度。设待分析参数为 p，基准值为 p_0，低扰动和高扰动分别为 p_- 与 p_+。每次只改变一个参数，其余参数保持基准值，并重新调用基准求解器。")
    add_para(doc, "最优容量敏感性定义为：")
    add_equation(doc, r"S_{x,s}(p)=\frac{[x_s^*(p_+)-x_s^*(p_-)]/x_s^*(p_0)}{(p_+-p_-)/p_0}", transformer, failures)
    add_para(doc, "该指标表示参数相对变化 1% 时，代表性最优容量的相对变化幅度；绝对值越大，说明容量推荐对该参数越敏感。")
    add_para(doc, "同理，定义最优成本敏感性：")
    add_equation(doc, r"S_{C,s}(p)=\frac{[C_s^*(p_+)-C_s^*(p_-)]/C_s^*(p_0)}{(p_+-p_-)/p_0}", transformer, failures)
    add_para(doc, "该指标用于判断企业成本压力主要来自电池单价、轻量化成本还是政策标准变化。")
    add_para(doc, "为评价参数变化是否抬高容量配置门槛，定义容量下界敏感性：")
    add_equation(doc, r"S_{a,s}(p)=\frac{[x_{s,\min}(p_+)-x_{s,\min}(p_-)]/x_{s,\min}(p_0)}{(p_+-p_-)/p_0}", transformer, failures)
    add_para(doc, "容量下界敏感性反映容量配置空间的收缩风险。若 S_a,s(p) 较大，则说明该参数变化会明显抬高满足政策和场景需求所需的最低容量。")
    add_para(doc, "为形成清晰的参数影响排序，定义综合敏感性强度：")
    add_equation(doc, r"A_s(p)=\alpha_x|S_{x,s}(p)|+\alpha_C|S_{C,s}(p)|+\alpha_a|S_{a,s}(p)|", transformer, failures)
    add_para(doc, "其中，alpha_x、alpha_C 和 alpha_a 为容量、成本和容量下界敏感性的比较权重。本文结果分析中同时给出三类单项敏感性，并结合 A_s(p) 判断参数重要性，避免只用单一指标作结论。")
    add_para(doc, "由于轻量化技术组合为离散选择，还需要识别参数扰动是否引起技术路线切换。定义参数扰动下的最优技术组合为：")
    add_equation(doc, r"\boldsymbol{z}_s^*(p)=\arg\max_{\boldsymbol{z}\in\mathcal{Z}}S_s(p,\boldsymbol{z})", transformer, failures)
    add_para(doc, "相应地，技术路线切换指示变量定义为：")
    add_equation(doc, r"I_{sw,s}(p)=\mathbf{1}\{\boldsymbol{z}_s^*(p_-)\neq\boldsymbol{z}_s^*(p_0)\ \mathrm{or}\ \boldsymbol{z}_s^*(p_+)\neq\boldsymbol{z}_s^*(p_0)\}", transformer, failures)
    add_para(doc, "若 I_sw,s(p)=1，则说明该参数不仅改变指标数值，还会改变企业应选择的轻量化技术路线。")
    add_para(doc, "局部敏感性只能反映单参数影响。为检验多个参数同时扰动时结论是否稳定，采用 Monte Carlo 情景鲁棒性分析。第 r 次抽样参数为：")
    add_equation(doc, r"\boldsymbol{\theta}^{(r)}=(\lambda_e^{(r)},\lambda_L^{(r)},c_b^{(r)},c_L^{(r)},\tau^{(r)}),\quad r=1,2,\ldots,N", transformer, failures)
    add_para(doc, "在缺少更精确概率分布资料时，采用围绕基准值的均匀扰动描述情景不确定性：")
    add_equation(doc, r"\lambda_e\sim U(0.95,1.05),\quad \lambda_L\sim U(0.90,1.10),\quad \tau\sim U(0.95,1.05)", transformer, failures)
    add_equation(doc, r"c_b\sim U(0.80c_{b0},1.20c_{b0}),\quad c_L\sim U(0.80c_{L0},1.20c_{L0})", transformer, failures)
    add_para(doc, "每次抽样均重新调用第二问模型，并记录是否存在可行解。场景 s 下可行率为：")
    add_equation(doc, r"P_s=\frac{1}{N}\sum_{r=1}^{N}I_s^{(r)}", transformer, failures)
    add_para(doc, "对所有可行情景，计算最优容量均值和分位区间：")
    add_equation(doc, r"\bar{x}_s=\frac{1}{N_s}\sum_{I_s^{(r)}=1}x_s^{*(r)},\quad Q_s=[Q_{0.05}(x_s^*),Q_{0.95}(x_s^*)]", transformer, failures)
    add_para(doc, "同时统计技术组合选择频率：")
    add_equation(doc, r"P_{z,s}(\boldsymbol{z})=\frac{1}{N_s}\sum_{I_s^{(r)}=1}\mathbf{1}\{\boldsymbol{z}_s^{*(r)}=\boldsymbol{z}\}", transformer, failures)
    add_para(doc, "若可行率较高、容量分位区间较窄且某一技术组合选择频率集中，则说明推荐容量和技术路线在参数不确定下具有较强情景鲁棒性；反之，则应向车企提供容量区间和多技术备选方案，而不宜给出单一确定值。")

    add_heading(doc, "5 模型求解", 1)
    add_para(
        doc,
        "模型采用枚举求解和参数扰动相结合的方法。首先枚举电池能量密度、电池质量和等效技术组合，生成政策合规候选集；然后在城市通勤和长途出行两类场景下调用第二问六目标综合得分选择代表性方案；最后分别进行技术组合比较、单参数敏感性分析和 Monte Carlo 情景鲁棒性分析。",
    )
    pseudo_rows = [
        ["步骤", "内容"],
        ["Step 1", "固定基准参数，枚举电池能量密度、电池质量和轻量化技术组合。"],
        ["Step 2", "计算容量、整备质量、认证电耗、电耗限值和场景续航，筛选满足 CM<3500 kg 和电耗限值的合规可行集。"],
        ["Step 3", "在城市通勤和长途出行场景下调用第二问六目标函数，得到代表性最优容量。"],
        ["Step 4", "相对于无轻量化方案计算容量下界下降量、配置区间宽度变化和单位成本容量收益。"],
        ["Step 5", "对能量密度、轻量化幅度、电池单价、轻量化成本和电耗限值标准分别做低高扰动，计算敏感性。"],
        ["Step 6", "固定随机种子进行情景抽样，统计容量分位区间和技术组合选择频率。"],
    ]
    add_table(doc, pseudo_rows[0], pseudo_rows[1:], "表 2  第三问求解流程")

    add_heading(doc, "6 结果分析", 1)
    add_heading(doc, "6.1 基准最优容量", 2)
    opt_rows = [
        ["城市通勤", fmt(opt_city["capacity_kwh"]), fmt(opt_city["density_wh_per_kg"]), fmt(opt_city["battery_mass_kg"]), opt_city["lightweight_short_label"], fmt(opt_city["scenario_range_km"]), fmt(opt_city["cost_yuan"], 0)],
        ["长途出行", fmt(opt_long["capacity_kwh"]), fmt(opt_long["density_wh_per_kg"]), fmt(opt_long["battery_mass_kg"]), opt_long["lightweight_short_label"], fmt(opt_long["scenario_range_km"]), fmt(opt_long["cost_yuan"], 0)],
    ]
    add_table(doc, ["场景", "最优容量/kWh", "能量密度/(Wh/kg)", "电池质量/kg", "技术组合", "场景续航/km", "成本代理/元"], opt_rows, "表 3  基准情景下的代表性最优方案")
    add_para(
        doc,
        f"由表 3 可知，城市通勤场景代表性最优容量为 {fmt(opt_city['capacity_kwh'])} kWh，长途出行场景代表性最优容量为 {fmt(opt_long['capacity_kwh'])} kWh。长途出行因续航需求达到 600 km，容量明显高于城市通勤场景。",
    )

    add_heading(doc, "6.2 轻量化技术对容量配置空间的影响", 2)
    gain_table = gain[
        ["scenario_label", "lightweight_short_label", "nominal_lightweight_kg", "capacity_min_kwh", "capacity_max_kwh", "lower_bound_gain_kwh", "gain_per_10k_yuan"]
    ].copy()
    gain_rows = [
        [
            row["scenario_label"],
            row["lightweight_short_label"],
            fmt(row["nominal_lightweight_kg"], 0),
            fmt(row["capacity_min_kwh"]),
            fmt(row["capacity_max_kwh"]),
            fmt(row["lower_bound_gain_kwh"]),
            fmt(row["gain_per_10k_yuan"]),
        ]
        for _, row in gain_table.iterrows()
    ]
    add_table(doc, ["场景", "技术组合", "等效减重/kg", "容量下界/kWh", "容量上界/kWh", "下界下降/kWh", "容量收益/(kWh/万元)"], gain_rows, "表 4  技术减重与容量增益结果")
    add_picture(doc, FIG_DIR / "q3_final_fig1_capacity_floor_gain.png", "图 1  不同等效轻量化技术组合下的容量下界变化", width_cm=14.6)
    add_picture(doc, FIG_DIR / "q3_final_fig2_gain_efficiency.png", "图 2  技术减重容量收益与轻量化成本效率", width_cm=13.2)
    add_para(
        doc,
        f"从表 4 和图 1 可见，轻量化主要通过降低容量需求下界来扩大配置空间。在长途出行场景下，CTC+全铝组合相对于无轻量化使容量下界由 {fmt(gain[(gain['scenario']=='long') & (gain['lightweight_level']=='P0')].iloc[0]['capacity_min_kwh'])} kWh 降至 {fmt(long_gain['capacity_min_kwh'])} kWh，下界下降 {fmt(long_gain['lower_bound_gain_kwh'])} kWh。图 2 进一步表明，若以单位成本容量收益衡量，长途场景中 {best_eff['lightweight_short_label']} 组合的效率最高，约为 {fmt(best_eff['gain_per_10k_yuan'])} kWh/万元。",
    )

    add_heading(doc, "6.3 参数敏感性分析", 2)
    sens_rows = [
        [
            row["scenario_label"],
            row["parameter_label"],
            fmt(row["capacity_sensitivity"], 3),
            fmt(row["cost_sensitivity"], 3),
            fmt(row["floor_sensitivity"], 3),
            fmt(row["aggregate_sensitivity"], 3),
            "是" if row["switch_flag"] else "否",
        ]
        for _, row in sens.iterrows()
    ]
    add_table(doc, ["场景", "参数", "容量敏感性", "成本敏感性", "下界敏感性", "综合敏感性", "方案切换"], sens_rows, "表 5  关键参数归一化敏感性")
    add_picture(doc, FIG_DIR / "q3_final_fig3_sensitivity_heatmap.png", "图 3  关键参数敏感性矩阵", width_cm=14.5)
    add_picture(doc, FIG_DIR / "q3_final_fig4_density_response.png", "图 4  电池能量密度技术水平变化对最优容量的影响", width_cm=13.2)
    add_para(
        doc,
        f"敏感性结果显示，长途场景下电池单价对成本影响最大，成本敏感性为 {fmt(cost_long['cost_sensitivity'], 3)}；轻量化减重幅度对最优容量的影响相对更明显。电池能量密度技术水平变化会改变容量选择，但在当前网格和目标函数口径下没有诱发技术组合切换，其长途容量敏感性为 {fmt(dens_long['capacity_sensitivity'], 3)}。电耗限值标准系数在 ±5% 情景下未改变代表性方案，说明基准可行解具有一定电耗合规裕度，但该结论只适用于当前样车和参数范围。",
    )

    add_heading(doc, "6.4 鲁棒性分析与企业决策含义", 2)
    robust_rows = [
        [
            row["scenario_label"],
            fmt(row["feasible_rate"] * 100, 1),
            fmt(row["capacity_mean_kwh"]),
            f"[{fmt(row['capacity_q05_kwh'])}, {fmt(row['capacity_q95_kwh'])}]",
            row["modal_package"],
            fmt(row["modal_package_frequency"] * 100, 1),
        ]
        for _, row in robust.iterrows()
    ]
    add_table(doc, ["场景", "可行率/%", "容量均值/kWh", "容量5%-95%区间/kWh", "最常见技术组合", "选择频率/%"], robust_rows, "表 6  情景鲁棒性分析结果")
    add_picture(doc, FIG_DIR / "q3_final_fig5_robustness.png", "图 5  参数联合扰动下的最优容量分布和技术组合频率", width_cm=14.2)
    decision_rows = [[row["evidence"], row["key_result"], row["decision_implication"]] for _, row in decision.iterrows()]
    add_table(doc, ["证据", "关键结果", "决策含义"], decision_rows, "表 7  参数影响与车企决策含义")
    add_para(
        doc,
        f"鲁棒性抽样结果显示，城市通勤和长途出行场景的可行率均为 {fmt(r_city['feasible_rate'] * 100, 1)}%。城市通勤容量 5%--95% 区间为 [{fmt(r_city['capacity_q05_kwh'])}, {fmt(r_city['capacity_q95_kwh'])}] kWh，长途出行对应区间为 [{fmt(r_long['capacity_q05_kwh'])}, {fmt(r_long['capacity_q95_kwh'])}] kWh，说明在本文设定的扰动范围内，容量推荐没有出现剧烈波动。技术组合选择频率均集中在 CTC+全铝组合，表明深度轻量化在长续航约束下具有稳定优势。",
    )

    add_heading(doc, "7 小结", 1)
    add_para(
        doc,
        "第三问结果表明，轻量化技术对容量配置空间的影响主要体现在降低容量需求下界，而不是在当前搜索边界内显著提高容量上界。长途出行场景对轻量化更敏感，深度轻量化能够显著缓解 600 km 续航需求带来的容量压力。成本控制方面，电池单价仍是最直接的成本敏感参数；技术研发方面，应优先比较不同轻量化组合的单位成本容量收益，而不是单纯追求最大减重。由于单项技术真实减重和成本未由题面给出，本文关于 CTP、CTB、CTC 和全铝车身的比较应理解为等效技术路线情景分析。",
    )

    doc.save(OUTPUT_DOCX)
    failure_report = "\n".join([f"{idx}: {latex} -> {err}" for idx, latex, err in failures]) or "无公式转换失败。"
    (AUDIT_DIR / "q3_final_word_export_report.md").write_text(
        f"# 第三问 Word 导出报告\n\n输出文件：`{OUTPUT_DOCX}`\n\n公式转换失败：\n\n{failure_report}\n",
        encoding="utf-8",
    )
    print(f"第三问论文 Word 已生成：{OUTPUT_DOCX}")
    print(f"第三问论文 Markdown 已生成：{OUTPUT_MD}")
    if failures:
        print(f"公式转换失败 {len(failures)} 个，详见 q3_final_word_export_report.md")


if __name__ == "__main__":
    main()
