"""Export Question 2 clean paper section to Word with native OMML equations.

The script uses the same MathML -> OMML route as the Question 1 exporter,
so formulas in the generated Word file are editable Word equation objects
rather than screenshots or plain text.
"""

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
OUTPUT_DOCX = PAPER_DIR / "q2_clean_paper_section_visual_revised.docx"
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


def add_rich_text(paragraph, text: str, size: float = 10.5) -> None:
    """Add text with plain academic font style."""

    run = paragraph.add_run(str(text))
    set_run_font(run, size=size)


def add_para(doc: Document, text: str) -> None:
    p = doc.add_paragraph()
    set_paragraph(p)
    add_rich_text(p, text)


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
    for j, h in enumerate(headers):
        p = table.rows[0].cells[j].paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        add_rich_text(p, h, size=8.5)
    for row in rows:
        cells = table.add_row().cells
        for j, value in enumerate(row):
            p = cells[j].paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_after = Pt(0)
            add_rich_text(p, value, size=8.5)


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
    table.columns[1].width = Cm(1.8)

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
    return f"{float(value):.{digits}f}"


def main() -> None:
    PAPER_DIR.mkdir(parents=True, exist_ok=True)
    AUDIT_DIR.mkdir(parents=True, exist_ok=True)
    transformer = build_transformer()
    failures: list[tuple[int, str, str]] = []

    opt = pd.read_csv(TABLE_DIR / "q2_clean_optimal_capacities.csv")
    intervals = pd.read_csv(TABLE_DIR / "q2_clean_suv_capacity_intervals.csv")
    opt_city = opt[opt["scenario"] == "city"].iloc[0]
    opt_long = opt[opt["scenario"] == "long"].iloc[0]
    interval_all = intervals[intervals["lightweight_level"] == "all"].copy()
    interval_lookup = interval_all.set_index("interval_type")

    add_equation.counter = 0
    doc = Document()
    style_doc(doc)

    title = doc.add_paragraph()
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    title.paragraph_format.space_after = Pt(8)
    run = title.add_run("第二问：分场景电池容量优化与中型 SUV 合规容量区间")
    set_run_font(run, east_asia="黑体", size=16)

    add_heading(doc, "1 问题分析", 1)
    add_para(
        doc,
        "第二问要求在城市通勤和长途出行两类使用场景下确定最优电池容量，并进一步给出中型 SUV 样车的合规电池容量区间。与第一问相比，第二问不应替代第一问的成本、续航和综合合规裕度目标，而是在第一问得到的合规候选集中进一步考虑用户续航适配、政策合规要求和整车轻量化需求。因此，第二问实质上是在第一问三目标基础上扩展出的分场景六目标容量选择问题。",
    )
    add_para(
        doc,
        "城市通勤场景的主要矛盾是容量过小会导致续航不足，而容量过大又会增加电池包质量和成本；长途出行场景的续航需求更高，因此可行域会明显收缩。为避免把“容量越大越好”作为隐含准则，本文将续航目标设计为“满足需求并保留适度冗余”的适配型目标，而不是简单最大化续航里程。",
    )

    add_heading(doc, "2 模型假设与符号", 1)
    add_para(
        doc,
        "为保证第二问与第一问模型接口一致，第二问不另设车辆基础假设，而完全继承第一问假设。第二问只在第一问合规候选集上增加场景目标函数和代表性方案排序规则。",
    )
    assumptions = [
        "研究对象仍为普通 M1 类纯电动乘用车，不考虑高性能、越野及其他特殊车型修正，整车整备质量满足 CM<3500 kg。",
        "基础整备质量取 1800 kg，基础认证电耗取 12.0 kWh/100 km，基准容量取 60 kWh；其中 60 kWh 为与第一问一致的主情景基准容量，用于相对质量模型。",
        "题目给出的 5--7 kg/kWh 解释为包级单位容量质量系数，对应包级能量密度范围 142.86--200 Wh/kg。",
        "电池容量上下限由包级能量密度范围和电池质量范围共同推出，不再人为固定为 40--130 kWh。",
        "由于题目未给出 CTP、CTB、CTC 和全铝车身单项减重实测值，数值计算采用 L=0、100、150、200 kg 的包级轻量化情景。",
        "城市通勤续航需求取 350 km，长途出行续航需求取 600 km；城市场景电耗修正系数取 1.00，长途取 1.15；场景可达折减系数沿用第一问设置，城市取 0.99，长途取 0.98。",
        "安全、体验和性能指标采用第一问中的可解释代理变量表示，不直接等同于碰撞安全、热安全或动力学实测结果。",
        "第二问新增的续航目标冗余率、综合目标权重和 Pareto 排序规则仅用于合规候选集内的代表性方案选择，不改变第一问政策合规判定和三者耦合模型。",
    ]
    for item in assumptions:
        add_para(doc, item)

    symbol_rows = [
        ["e_b", "电池包能量密度", "Wh/kg"],
        ["m_b", "动力电池质量", "kg"],
        ["L", "轻量化减重", "kg"],
        ["x", "电池容量", "kWh"],
        ["CM", "整车整备质量", "kg"],
        ["E_cert", "法规认证口径电耗", "kWh/100 km"],
        ["E_lim", "电耗限值", "kWh/100 km"],
        ["chi_s", "场景可达折减系数", "-"],
        ["R_s", "场景修正续航", "km"],
        ["F_C,F_R0,F_H", "第一问继承的成本、续航和综合合规裕度目标", "-"],
        ["F_R,F_E,F_L", "第二问新增的续航适配、政策合规和轻量化目标", "-"],
    ]
    add_table(doc, ["符号", "含义", "单位"], symbol_rows, "表 1  第二问主要符号说明")

    add_heading(doc, "3 模型建立", 1)
    add_heading(doc, "3.1 第一问合规候选集继承", 2)
    add_para(doc, "由第一问可知，电池容量由电池包能量密度和动力电池质量共同决定：")
    add_equation(doc, r"x=\frac{e_bm_b}{1000}", transformer, failures)
    add_para(doc, "整备质量由基准整备质量、电池质量变化和轻量化减重共同决定：")
    add_equation(doc, r"CM=CM_b+m_b-m_{b0}-L", transformer, failures)
    add_para(doc, "第二问继承第一问的车型质量边界，所有候选方案还需满足：")
    add_equation(doc, r"CM<3500", transformer, failures)
    add_para(doc, "认证电耗随整备质量变化而变化：")
    add_equation(doc, r"E_{cert}=E_{cert,b}+\gamma\frac{CM-CM_b}{100}", transformer, failures)
    add_para(doc, "政策合规裕度定义为电耗限值与认证电耗之差：")
    add_equation(doc, r"m_E=E_{lim}-E_{cert}", transformer, failures)

    add_heading(doc, "3.2 分场景续航模型", 2)
    add_para(doc, "令 rho_s 表示场景电耗修正系数，则场景电耗为：")
    add_equation(doc, r"E_s=\rho_sE_{cert}", transformer, failures)
    add_para(doc, "在考虑可用电量比例 eta 和场景可达折减系数 chi_s 后，场景续航为：")
    add_equation(doc, r"R_s=\frac{100\chi_s\eta x}{E_s}", transformer, failures)
    add_para(doc, "其中 eta 由第一问中的电池容量和能量密度工程代理模型给出，可记为：")
    add_equation(doc, r"\eta=\eta(x,e_b)", transformer, failures)
    add_para(doc, "城市通勤和长途出行的续航约束分别写为：")
    add_equation(doc, r"R_{city}\geq350,\quad R_{long}\geq600", transformer, failures)

    add_heading(doc, "3.3 第二问六目标函数", 2)
    add_para(doc, "为避免简单最大化续航导致容量过度配置，首先定义续航冗余率：")
    add_equation(doc, r"u_s=\frac{R_s-D_s}{D_s}", transformer, failures)
    add_para(doc, "当续航冗余率接近目标冗余时，续航需求适配目标取得较高得分。为避免 Word 中 exp 函数与嵌套括号排版不稳定，采用等价的指数形式：")
    add_equation(doc, r"F_R=\mathrm{e}^{-\left(\frac{u_s-u_s^{0}}{\sigma_s}\right)^2}", transformer, failures)
    add_para(doc, "政策合规目标采用法规相对裕度标准化表示：")
    add_equation(doc, r"g_E=\frac{E_{lim}-E_{cert}}{E_{lim}}", transformer, failures)
    add_equation(doc, r"F_E=\frac{g_E-g_E^{min}}{g_E^{max}-g_E^{min}}", transformer, failures)
    add_para(doc, "整车轻量化需求由轻量化减重比例表示：")
    add_equation(doc, r"F_L=\frac{L}{L_{max}}", transformer, failures)
    add_para(doc, "第二问还继承第一问中的成本、续航和综合合规裕度三个目标。容量与轻量化代理成本为：")
    add_equation(doc, r"C=c_bx+c_LL", transformer, failures)
    add_para(doc, "经济性目标采用负向指标标准化：")
    add_equation(doc, r"F_C=\frac{C^{max}-C}{C^{max}-C^{min}}", transformer, failures)
    add_para(doc, "场景续航最大化目标和综合合规裕度目标分别写为：")
    add_equation(doc, r"F_{R0}=\frac{R_s-R_s^{min}}{R_s^{max}-R_s^{min}}", transformer, failures)
    add_equation(doc, r"F_H=\frac{H-H^{min}}{H^{max}-H^{min}}", transformer, failures)
    add_para(doc, "第二问以六目标 Pareto 筛选保留备选方案，并用综合得分选取代表性方案：")
    add_equation(doc, r"\max_{e_b,m_b,L}\ \mathbf{F}=\left(F_C,F_{R0},F_H,F_R,F_E,F_L\right)", transformer, failures)
    add_equation(doc, r"CM<3500", transformer, failures)
    add_equation(doc, r"E_{lim}=E_{lim}(CM)", transformer, failures)
    add_equation(doc, r"R_s=\frac{100\chi_s\eta x}{\rho_sE_{cert}}\geq D_s", transformer, failures)
    add_equation(doc, r"S=w_CF_C+w_{R0}F_{R0}+w_HF_H+w_RF_R+w_EF_E+w_LF_L", transformer, failures)

    add_heading(doc, "4 模型求解", 1)
    add_para(
        doc,
        "由于轻量化水平为离散变量，电池包能量密度和电池质量采用有限网格枚举，且每个候选方案均可由显式公式计算目标函数，因此本文采用“网格枚举、Pareto 筛选、加权排序”的求解方法。代码入口为 05_code/q2_clean_solver.py，主要输出包括最优容量表、SUV 容量区间表和三张论文图。",
    )

    add_heading(doc, "5 结果分析", 1)
    opt_rows = [
        [
            "城市通勤",
            fmt(opt_city["capacity_kwh"]),
            fmt(opt_city["density_wh_per_kg"]),
            fmt(opt_city["battery_mass_kg"]),
            "减重200 kg",
            fmt(opt_city["scenario_range_km"]),
            fmt(opt_city["q2_score"], 3),
        ],
        [
            "长途出行",
            fmt(opt_long["capacity_kwh"]),
            fmt(opt_long["density_wh_per_kg"]),
            fmt(opt_long["battery_mass_kg"]),
            "减重200 kg",
            fmt(opt_long["scenario_range_km"]),
            fmt(opt_long["q2_score"], 3),
        ],
    ]
    add_table(
        doc,
        ["场景", "最优容量/kWh", "能量密度/(Wh/kg)", "电池质量/kg", "轻量化水平", "场景续航/km", "综合得分"],
        opt_rows,
        "表 2  两种场景下的代表性最优容量",
    )
    add_para(
        doc,
        f"结果显示，城市通勤场景的最优容量为 {fmt(opt_city['capacity_kwh'])} kWh，对应续航约 {fmt(opt_city['scenario_range_km'])} km；长途出行场景的最优容量为 {fmt(opt_long['capacity_kwh'])} kWh，对应续航约 {fmt(opt_long['scenario_range_km'])} km。两者差异主要来自长途出行 600 km 需求对容量下界的抬升。",
    )

    interval_map = {
        "policy_only": "仅政策合规",
        "city": "城市通勤",
        "long": "长途出行",
        "joint_city_long": "双场景联合",
    }
    interval_rows = []
    for _, row in interval_all.iterrows():
        interval_rows.append(
            [
                interval_map.get(row["interval_type"], row["interval_type"]),
                int(row["n"]),
                fmt(row["capacity_min_kwh"]),
                fmt(row["capacity_max_kwh"]),
                fmt(row["min_cost_yuan"]),
                fmt(row["max_policy_margin"]),
            ]
        )
    add_table(
        doc,
        ["区间类型", "可行解数", "容量下界/kWh", "容量上界/kWh", "最低代理成本/元", "最大电耗裕度"],
        interval_rows,
        "表 3  中型 SUV 样车合规容量区间",
    )
    add_para(
        doc,
        f"由容量区间可知，仅从政策合规角度看，样车容量在 {fmt(interval_lookup.loc['policy_only', 'capacity_min_kwh'])}--{fmt(interval_lookup.loc['policy_only', 'capacity_max_kwh'])} kWh 的理论推导范围内均存在合规方案；该上界由最高包级能量密度和最大电池质量共同给出，即 200 Wh/kg × 760 kg / 1000 = 152 kWh，而不是人为给定的 40--130 kWh 搜索窗。加入城市通勤需求后，容量下界提高到 {fmt(interval_lookup.loc['city', 'capacity_min_kwh'])} kWh；加入长途出行需求后，容量下界进一步提高到 {fmt(interval_lookup.loc['long', 'capacity_min_kwh'])} kWh。因此，若企业希望同一车型同时覆盖城市通勤和长途出行，则中型 SUV 样车的合规容量区间应取 {fmt(interval_lookup.loc['joint_city_long', 'capacity_min_kwh'])}--{fmt(interval_lookup.loc['joint_city_long', 'capacity_max_kwh'])} kWh。",
    )

    add_picture(doc, FIG_DIR / "q2_clean_fig1_three_objective_pareto.png", "图 1  续航需求、政策合规与整车轻量化三目标 Pareto 解空间", width_cm=14.8)
    add_picture(doc, FIG_DIR / "q2_clean_fig2_capacity_feasibility_map.png", "图 2  中型 SUV 容量可行域的约束叠加收缩", width_cm=14.2)
    add_picture(doc, FIG_DIR / "q2_clean_fig3_optimum_engineering_profile.png", "图 3  两种场景推荐方案的关键工程量对照", width_cm=12.8)
    add_para(
        doc,
        "图 1 展示六目标模型中第二问新增三目标的三维投影；实际 Pareto 筛选同时包含成本、续航和综合合规裕度三个第一问继承目标。图 2 以容量区间收缩展示政策合规、城市通勤、长途出行和双场景联合约束对可行域的逐步影响；图 3 不再比较目标函数得分，而是对照长途出行相对城市通勤的关键工程量变化率，用容量、续航、质量、电耗和裕度解释两类场景容量差异。"
    )

    add_heading(doc, "6 小结", 1)
    add_para(
        doc,
        f"第二问在第一问政策合规候选集基础上，继承成本、续航和综合合规裕度三个目标，并增加续航需求适配、政策合规要求和整车轻量化三个目标，形成六目标分场景容量优化模型。计算结果表明，城市通勤场景推荐容量约为 {fmt(opt_city['capacity_kwh'])} kWh，长途出行场景推荐容量约为 {fmt(opt_long['capacity_kwh'])} kWh。对于题面中型 SUV 样车，若要求兼顾长途出行，则合规容量区间为 {fmt(interval_lookup.loc['joint_city_long', 'capacity_min_kwh'])}--{fmt(interval_lookup.loc['joint_city_long', 'capacity_max_kwh'])} kWh。当前结果依赖题面给定参数和基准容量情景，应理解为情景优化结论，而非真实车型认证结论。",
    )

    doc.save(OUTPUT_DOCX)

    report = [
        "# 第二问 Word 导出报告",
        "",
        f"- 输出文件：`{OUTPUT_DOCX.relative_to(PROJECT_ROOT)}`",
        f"- Word 原生公式对象请求数：{add_equation.counter}",
        f"- 公式转换失败数：{len(failures)}",
        "- 嵌入图片数：3",
        "- 嵌入结果表：3",
    ]
    if failures:
        report.append("")
        report.append("## 转换失败公式")
        for idx, latex, message in failures:
            report.append(f"- {idx}: `{latex}`；{message}")
    (AUDIT_DIR / "q2_clean_word_export_report.md").write_text("\n".join(report), encoding="utf-8")

    print(f"Saved {OUTPUT_DOCX}")
    print(f"Structured OMML equations requested: {add_equation.counter}")
    print(f"Conversion failures: {len(failures)}")


if __name__ == "__main__":
    main()
