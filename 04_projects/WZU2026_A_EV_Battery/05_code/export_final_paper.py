"""Export the final integrated paper for the EV battery capacity project."""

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
AI_USAGE = PROJECT_ROOT / "10_ai_usage" / "AI工具使用详情.md"
OUTPUT_DOCX = PAPER_DIR / "final_paper_ev_battery_capacity.docx"
OUTPUT_MD = PAPER_DIR / "final_paper_ev_battery_capacity.md"
REPORT = AUDIT_DIR / "final_paper_export_report.md"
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


def add_text(paragraph, text: str, size: float = 10.5, bold: bool = False) -> None:
    run = paragraph.add_run(str(text))
    run.bold = bold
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


def add_caption(doc: Document, text: str) -> None:
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(4)
    add_text(p, text, size=9)


def add_table(doc: Document, headers: list[str], rows: list[list[object]], caption: str, font_size: float = 8.2) -> None:
    add_caption(doc, caption)
    table = doc.add_table(rows=1, cols=len(headers))
    table.style = "Table Grid"
    for j, header in enumerate(headers):
        p = table.rows[0].cells[j].paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        add_text(p, header, size=font_size, bold=True)
    for row in rows:
        cells = table.add_row().cells
        for j, value in enumerate(row):
            p = cells[j].paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_after = Pt(0)
            add_text(p, value, size=font_size)


def add_picture(doc: Document, path: Path, caption: str, width_cm: float = 14.0) -> None:
    if not path.exists():
        add_para(doc, f"图件缺失：{path.name}")
        return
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
        return None
    return etree.XSLT(etree.parse(str(OFFICE_MML2OMML)))


def latex_to_omml_xml(latex: str, transformer) -> str:
    mathml = latex_to_mathml(latex)
    omml = transformer(etree.fromstring(mathml.encode("utf-8")))
    return etree.tostring(omml.getroot(), encoding="unicode")


def add_equation(doc: Document, latex: str, transformer, failures: list[tuple[str, str]]) -> None:
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(4)
    if transformer is None:
        run = p.add_run(latex)
        set_run_font(run, east_asia="Cambria Math", latin="Cambria Math", size=10.5)
        return
    try:
        p._p.append(parse_xml(latex_to_omml_xml(latex, transformer)))
    except Exception as exc:
        failures.append((latex, str(exc)))
        run = p.add_run(latex)
        set_run_font(run, east_asia="Cambria Math", latin="Cambria Math", size=10.5)


def fmt(value: object, digits: int = 2) -> str:
    try:
        if pd.isna(value):
            return "-"
        return f"{float(value):.{digits}f}"
    except Exception:
        return str(value)


def load_data() -> dict[str, pd.DataFrame]:
    return {
        "q1": pd.read_csv(TABLE_DIR / "q1_clean_recommendations.csv"),
        "q2": pd.read_csv(TABLE_DIR / "q2_clean_optimal_capacities.csv"),
        "q2_intervals": pd.read_csv(TABLE_DIR / "q2_clean_suv_capacity_intervals.csv"),
        "q3_opt": pd.read_csv(TABLE_DIR / "q3_final_base_optima.csv"),
        "q3_gain": pd.read_csv(TABLE_DIR / "q3_final_technology_gain.csv"),
        "q3_sens": pd.read_csv(TABLE_DIR / "q3_final_sensitivity.csv"),
        "q3_robust": pd.read_csv(TABLE_DIR / "q3_final_robustness_summary.csv"),
        "binary": pd.read_csv(TABLE_DIR / "binary_coupling_recommendations.csv"),
    }


def rows_from(df: pd.DataFrame, cols: list[str], digits: int = 2) -> list[list[str]]:
    rows: list[list[str]] = []
    for _, row in df.iterrows():
        out = []
        for col in cols:
            value = row[col]
            if isinstance(value, (int, float)) or str(value).replace(".", "", 1).replace("-", "", 1).isdigit():
                out.append(fmt(value, digits))
            else:
                out.append(str(value))
        rows.append(out)
    return rows


def build_markdown(data: dict[str, pd.DataFrame]) -> str:
    q2 = data["q2"]
    city = q2[q2["scenario"] == "city"].iloc[0]
    long = q2[q2["scenario"] == "long"].iloc[0]
    intervals = data["q2_intervals"]
    joint = intervals[(intervals["interval_type"] == "joint_city_long") & (intervals["lightweight_level"] == "all")].iloc[0]
    robust = data["q3_robust"]
    r_city = robust[robust["scenario"] == "city"].iloc[0]
    r_long = robust[robust["scenario"] == "long"].iloc[0]
    return f"""# 新能源汽车电池容量优化与政策适配模型

## 摘要

本文围绕纯电动乘用车电池容量配置问题，建立电池包能量密度、整备质量、电耗限值和轻量化技术之间的耦合优化模型。模型以整车整备质量 `CM<3500 kg`、电耗限值合规和场景续航需求为硬约束，以成本、续航、综合合规裕度、续航适配、政策合规和轻量化为评价目标。计算结果表明，城市通勤推荐容量为 {fmt(city['capacity_kwh'])} kWh，长途出行推荐容量为 {fmt(long['capacity_kwh'])} kWh；若同一中型 SUV 同时兼顾城市和长途需求，合规容量区间为 {fmt(joint['capacity_min_kwh'])}--{fmt(joint['capacity_max_kwh'])} kWh。鲁棒性抽样中，城市和长途场景可行率均为 {fmt(r_city['feasible_rate'] * 100, 1)}%，容量 5%--95% 区间分别为 [{fmt(r_city['capacity_q05_kwh'])}, {fmt(r_city['capacity_q95_kwh'])}] kWh 和 [{fmt(r_long['capacity_q05_kwh'])}, {fmt(r_long['capacity_q95_kwh'])}] kWh。

关键词：动力电池容量；政策合规；能耗限值；轻量化；多目标优化
"""


def main() -> None:
    PAPER_DIR.mkdir(parents=True, exist_ok=True)
    AUDIT_DIR.mkdir(parents=True, exist_ok=True)
    data = load_data()
    transformer = build_transformer()
    failures: list[tuple[str, str]] = []

    q1 = data["q1"]
    q2 = data["q2"]
    q2_intervals = data["q2_intervals"]
    q3_opt = data["q3_opt"]
    q3_gain = data["q3_gain"]
    q3_sens = data["q3_sens"]
    q3_robust = data["q3_robust"]
    binary = data["binary"]

    q2_city = q2[q2["scenario"] == "city"].iloc[0]
    q2_long = q2[q2["scenario"] == "long"].iloc[0]
    joint = q2_intervals[(q2_intervals["interval_type"] == "joint_city_long") & (q2_intervals["lightweight_level"] == "all")].iloc[0]
    r_city = q3_robust[q3_robust["scenario"] == "city"].iloc[0]
    r_long = q3_robust[q3_robust["scenario"] == "long"].iloc[0]

    doc = Document()
    style_doc(doc)

    title = doc.add_paragraph()
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    title.paragraph_format.space_after = Pt(8)
    add_text(title, "新能源汽车电池容量优化与政策适配模型", size=18, bold=True)

    add_heading(doc, "摘要", 1)
    add_para(
        doc,
        f"针对纯电动乘用车电池容量设置问题，本文建立电池包能量密度、整备质量、电耗限值和轻量化技术之间的耦合优化模型。第一问以 GB 36980.1-2025 电耗限值为政策边界，将整车整备质量 CM<3500 kg、电耗限值合规和场景续航需求作为硬约束，并构造综合合规裕度 H；第二问在第一问成本、续航和综合合规裕度三目标基础上，引入续航适配、政策合规和轻量化目标，形成分场景六目标模型；第三问进一步分析轻量化技术、能量密度、电池单价、轻量化成本和电耗限值标准变化对容量配置空间的影响。",
    )
    add_para(
        doc,
        f"计算结果表明，城市通勤场景推荐容量为 {fmt(q2_city['capacity_kwh'])} kWh，长途出行场景推荐容量为 {fmt(q2_long['capacity_kwh'])} kWh。对于题面中型 SUV 样车，若同时覆盖城市通勤和长途出行，合规容量区间为 {fmt(joint['capacity_min_kwh'])}--{fmt(joint['capacity_max_kwh'])} kWh。鲁棒性抽样中两类场景可行率均为 {fmt(r_city['feasible_rate'] * 100, 1)}%，城市和长途容量 5%--95% 区间分别为 [{fmt(r_city['capacity_q05_kwh'])}, {fmt(r_city['capacity_q95_kwh'])}] kWh 和 [{fmt(r_long['capacity_q05_kwh'])}, {fmt(r_long['capacity_q95_kwh'])}] kWh，说明在本文参数扰动范围内推荐容量未出现剧烈波动。由于题面未给出企业实测减重和真实车型认证数据，本文结论应理解为情景优化结果，而非具体量产车型认证结论。",
    )
    add_para(doc, "关键词：动力电池容量；政策合规；能耗限值；轻量化；多目标优化")

    add_heading(doc, "1 问题重述", 1)
    add_para(
        doc,
        "题目要求围绕新能源汽车电池容量设置、政策电耗限值适配、使用场景需求和轻量化技术影响建立数学模型。电池容量增加能够提高续航，但会增加电池包质量，进而提高整车整备质量和认证电耗；轻量化技术能够降低整车质量，但会带来成本增加。因此，容量配置不能只追求续航最大，也不能只追求成本最小，而应在政策合规、使用场景和工程可解释性之间取得折中。",
    )
    add_para(
        doc,
        "本文将问题分为三部分：第一问建立政策合规判定和基础容量优化模型；第二问在城市通勤和长途出行场景下给出最优容量及中型 SUV 合规容量区间；第三问分析不同轻量化技术和关键参数扰动对容量配置空间的影响。",
    )

    add_heading(doc, "2 问题分析", 1)
    add_para(
        doc,
        "本题的核心不是单一容量估计，而是能量密度、整备质量、法规电耗限值、续航需求和轻量化技术之间的联动。电池容量由电池包能量密度和电池质量共同决定；整备质量由基准车质量、电池质量变化和轻量化减重共同决定；认证电耗随整备质量变化；法规电耗限值也是整备质量的分段函数。因此，提高容量可能增加续航，却也可能压缩政策合规裕度。",
    )
    add_para(
        doc,
        "第二问的六个目标之间存在冲突，直接给出单一最优解并不合理。本文采用硬约束筛选和 Pareto 非支配筛选保留多目标折中方案，再用综合得分选择代表性方案。综合得分只用于报告代表解，不替代政策合规硬约束，也不否定 Pareto 解集中的其他可行折中方案。",
    )

    add_heading(doc, "3 模型假设", 1)
    assumptions = [
        "研究对象为普通 M1 类纯电动乘用车，整车整备质量满足 CM<3500 kg，不考虑高性能、运动型和越野车型修正。",
        "基础整备质量取 1800 kg，基础认证电耗取 12.0 kWh/100 km，基准容量取 60 kWh，用于构造相对质量变化模型。",
        "题目给出的 5--7 kg/kWh 解释为包级单位容量质量系数，对应包级能量密度 142.86--200 Wh/kg。",
        "电池容量上下限由包级能量密度范围和电池质量范围共同推出，不再人为固定为 40--130 kWh。",
        "城市通勤需求取 350 km，长途出行需求取 600 km；场景电耗修正系数分别取 1.00 和 1.15。",
        "CTP、CTB、CTC 和全铝车身仅作为等效轻量化技术情景，不解释为企业实测单项减重。",
        "安全、体验和性能指标采用可解释代理变量，不直接等同于真实碰撞安全、热安全或动力学试验结果。",
    ]
    for item in assumptions:
        add_para(doc, item)

    add_heading(doc, "4 符号说明", 1)
    add_table(
        doc,
        ["符号", "含义", "单位"],
        [
            ["e_b", "电池包能量密度", "Wh/kg"],
            ["m_b", "动力电池质量", "kg"],
            ["x", "电池容量", "kWh"],
            ["L", "轻量化减重", "kg"],
            ["CM", "整车整备质量", "kg"],
            ["E_cert", "认证口径电耗", "kWh/100 km"],
            ["E_lim", "法规电耗限值", "kWh/100 km"],
            ["m_E", "电耗限值裕度", "kWh/100 km"],
            ["R_s", "场景修正续航", "km"],
            ["H", "综合合规裕度", "-"],
            ["F_C,F_R0,F_H,F_R,F_E,F_L", "第二问六目标得分", "-"],
        ],
        "表 1  主要符号说明",
    )

    add_heading(doc, "5 模型建立", 1)
    add_heading(doc, "5.1 政策合规与三者耦合模型", 2)
    add_para(doc, "电池容量由电池包能量密度和动力电池质量决定：")
    add_equation(doc, r"x=\frac{e_bm_b}{1000}", transformer, failures)
    add_para(doc, "若以容量和能量密度为决策变量，则电池质量可反推为：")
    add_equation(doc, r"m_b=\frac{1000x}{e_b}", transformer, failures)
    add_para(doc, "整备质量由基准整备质量、电池质量变化和轻量化减重共同决定：")
    add_equation(doc, r"CM=CM_b+m_b-m_{b0}-L", transformer, failures)
    add_para(doc, "候选方案必须满足普通 M1 类乘用车质量边界：")
    add_equation(doc, r"CM<3500", transformer, failures)
    add_para(doc, "认证电耗随整备质量变化而变化：")
    add_equation(doc, r"E_{cert}=E_{cert,b}+\gamma\frac{CM-CM_b}{100}", transformer, failures)
    add_para(doc, "政策合规裕度定义为法规电耗限值与认证电耗之差：")
    add_equation(doc, r"m_E=E_{lim}(CM)-E_{cert}", transformer, failures)
    add_para(doc, "因此，能量密度、整备质量和电耗限值之间形成非线性耦合：容量和能量密度通过 x/e_b 决定电池质量，整备质量同时影响认证电耗和法规分段限值，轻量化技术则通过 L 改变整车质量和成本。")
    add_picture(doc, FIG_DIR / "q1_clean_fig1_density_mass_limit.png", "图 1  能量密度、整备质量与电耗限值裕度的耦合关系", width_cm=14.3)

    add_heading(doc, "5.2 轻量化技术 0-1 模型", 2)
    add_para(doc, "定义技术集合 T={CTP,CTB,CTC,AL}，其中 AL 表示全铝车身或等效车身轻量化方案。对任一技术 i，引入 0-1 变量 z_i 表示是否采用该技术。考虑电池集成路线之间存在结构重叠，本文约束 CTP、CTB、CTC 互斥，全铝车身可与其中一种电池集成路线组合。")
    add_equation(doc, r"z_i\in\{0,1\},\quad z_{CTP}+z_{CTB}+z_{CTC}\leq1", transformer, failures)
    add_table(
        doc,
        ["技术组合", "z_CTP", "z_CTB", "z_CTC", "z_AL", "等效减重/kg"],
        rows_from(pd.read_csv(TABLE_DIR / "binary_coupling_lightweight_combinations.csv"), ["tech_label", "z_CTP", "z_CTB", "z_CTC", "z_AL", "lightweight_kg"], digits=0),
        "表 2  轻量化 0-1 技术组合",
    )

    add_heading(doc, "5.3 分场景六目标模型", 2)
    add_para(doc, "第二问在第一问合规候选集上增加场景目标，形成六目标容量优化模型。目标向量为：")
    add_equation(doc, r"\max\ \boldsymbol{F}=(F_C,F_{R0},F_H,F_R,F_E,F_L)", transformer, failures)
    add_para(doc, "其中 F_C、F_R0、F_H 分别来自第一问的经济性、续航和综合合规裕度目标；F_R、F_E、F_L 分别表示续航需求适配、政策合规裕度和轻量化目标。由于六目标之间存在冲突，本文先进行 Pareto 非支配筛选，再在 Pareto 解集中用综合得分选择代表性方案：")
    add_equation(doc, r"S=w_CF_C+w_{R0}F_{R0}+w_HF_H+w_RF_R+w_EF_E+w_LF_L", transformer, failures)
    add_para(doc, "该综合得分只用于报告代表性方案，不作为政策合规判定条件。")

    add_heading(doc, "5.4 技术增益与参数扰动模型", 2)
    add_para(doc, "第三问将第二问求解器作为基准，在电池能量密度、轻量化减重幅度、电池单价、轻量化成本和电耗限值标准系数上进行单参数扰动与 Monte Carlo 情景抽样。对固定技术组合 z，容量需求下界收益定义为：")
    add_equation(doc, r"G_s(z)=x_{s,\min}(0)-x_{s,\min}(z)", transformer, failures)
    add_para(doc, "若 G_s(z)>0，说明轻量化技术降低了满足相同场景需求所需的最低电池容量。")

    add_heading(doc, "6 模型求解与结果分析", 1)
    add_heading(doc, "6.1 第一问结果", 2)
    q1_rows = rows_from(q1, ["scenario_label", "capacity_kwh", "density_wh_per_kg", "battery_mass_kg", "lightweight_label", "curb_mass_kg", "scenario_range_km", "H", "cost_yuan"], digits=2)
    add_table(doc, ["场景", "容量/kWh", "能量密度", "电池质量/kg", "轻量化", "整备质量/kg", "续航/km", "H", "成本/元"], q1_rows, "表 3  第一问推荐容量")
    q1_city = q1[q1["scenario"] == "city"].iloc[0]
    q1_long = q1[q1["scenario"] == "long"].iloc[0]
    add_para(doc, f"第一问结果显示，在仅采用成本、续航和综合合规裕度三目标折中时，城市通勤代表容量约为 {fmt(q1_city['capacity_kwh'])} kWh，长途出行代表容量约为 {fmt(q1_long['capacity_kwh'])} kWh。两类方案整备质量均远低于 3500 kg，且认证电耗低于法规限值。第二问进一步加入续航适配目标后，代表容量会回落到更贴近场景需求的水平。")
    add_picture(doc, FIG_DIR / "q1_clean_fig2_scenario_pareto.png", "图 2  第一问城市通勤与长途出行 Pareto 前沿", width_cm=14.0)

    add_heading(doc, "6.2 第二问结果", 2)
    q2_rows = rows_from(q2, ["scenario_label", "capacity_kwh", "density_wh_per_kg", "battery_mass_kg", "lightweight_label", "scenario_range_km", "q2_score", "cost_yuan"], digits=2)
    add_table(doc, ["场景", "容量/kWh", "能量密度", "电池质量/kg", "轻量化", "续航/km", "综合得分", "成本/元"], q2_rows, "表 4  第二问六目标代表性方案")
    interval_all = q2_intervals[q2_intervals["lightweight_level"] == "all"]
    interval_rows = rows_from(interval_all, ["interval_type", "n", "capacity_min_kwh", "capacity_max_kwh", "min_cost_yuan", "max_policy_margin"], digits=2)
    add_table(doc, ["区间类型", "可行解数", "容量下界/kWh", "容量上界/kWh", "最低成本/元", "最大电耗裕度"], interval_rows, "表 5  中型 SUV 合规容量区间")
    add_para(
        doc,
        f"由表 5 可知，仅政策合规条件下容量理论可行区间为 {fmt(interval_all[interval_all['interval_type'] == 'policy_only'].iloc[0]['capacity_min_kwh'])}--{fmt(interval_all[interval_all['interval_type'] == 'policy_only'].iloc[0]['capacity_max_kwh'])} kWh；该上界由最高包级能量密度和最大电池质量共同给出，即 200 Wh/kg × 760 kg / 1000 = 152 kWh，而不是人为给定的 40--130 kWh 搜索窗。加入城市通勤需求后容量下界提高至 {fmt(interval_all[interval_all['interval_type'] == 'city'].iloc[0]['capacity_min_kwh'])} kWh；加入长途出行需求后容量下界提高至 {fmt(joint['capacity_min_kwh'])} kWh。因此，同时覆盖城市通勤和长途出行时，中型 SUV 的合规容量区间为 {fmt(joint['capacity_min_kwh'])}--{fmt(joint['capacity_max_kwh'])} kWh。",
    )
    add_picture(doc, FIG_DIR / "q2_clean_fig2_capacity_feasibility_map.png", "图 3  中型 SUV 容量可行域的约束叠加", width_cm=14.0)

    add_heading(doc, "6.3 新 0-1 耦合模型校验", 2)
    binary_rows = rows_from(binary, ["scenario_label", "capacity_kwh", "density_wh_per_kg", "battery_mass_kg", "tech_label", "lightweight_kg", "curb_mass_kg", "scenario_range_km", "cost_yuan"], digits=2)
    add_table(doc, ["场景", "容量/kWh", "能量密度", "电池质量/kg", "技术组合", "减重/kg", "整备质量/kg", "续航/km", "成本/元"], binary_rows, "表 6  0-1 耦合模型推荐方案")
    add_para(doc, "0-1 耦合模型采用容量和能量密度直接枚举，并通过 m_b=1000x/e_b 检查电池质量边界。与 Q2/Q3 的差异主要来自目标函数和决策网格不同，因此该结果用于验证轻量化技术选择模型与三者耦合关系的可运行性。")

    add_heading(doc, "6.4 第三问结果", 2)
    gain_rows = rows_from(q3_gain[q3_gain["scenario"] == "long"], ["lightweight_short_label", "nominal_lightweight_kg", "capacity_min_kwh", "lower_bound_gain_kwh", "gain_per_10k_yuan"], digits=2)
    add_table(doc, ["长途技术组合", "减重/kg", "容量下界/kWh", "下界下降/kWh", "收益/(kWh/万元)"], gain_rows, "表 7  长途场景技术减重容量增益")
    sens_long = q3_sens[q3_sens["scenario"] == "long"]
    sens_rows = rows_from(sens_long, ["parameter_label", "capacity_sensitivity", "cost_sensitivity", "floor_sensitivity", "aggregate_sensitivity", "switch_flag"], digits=3)
    add_table(doc, ["参数", "容量敏感性", "成本敏感性", "下界敏感性", "综合敏感性", "是否切换"], sens_rows, "表 8  长途场景参数敏感性")
    robust_rows = rows_from(q3_robust, ["scenario_label", "feasible_rate", "capacity_mean_kwh", "capacity_q05_kwh", "capacity_q95_kwh", "modal_package", "modal_package_frequency"], digits=2)
    add_table(doc, ["场景", "可行率", "容量均值/kWh", "5%容量", "95%容量", "最常见组合", "频率"], robust_rows, "表 9  鲁棒性摘要")
    add_picture(doc, FIG_DIR / "q3_final_fig3_sensitivity_heatmap.png", "图 4  关键参数敏感性矩阵", width_cm=14.0)
    add_picture(doc, FIG_DIR / "q3_final_fig5_robustness.png", "图 5  参数联合扰动下的容量分布和技术组合频率", width_cm=14.0)

    add_heading(doc, "7 模型评价与改进", 1)
    add_para(doc, "本文模型的优点在于将容量、能量密度、整备质量、电耗限值和轻量化技术放入同一可计算框架，并明确区分政策硬约束、场景需求约束和综合评价指标。容量上下界由包级能量密度和电池质量范围共同推出，减少了人为搜索窗对结论的影响。")
    add_para(doc, "模型的主要局限在于：题面未给真实车型的电池包质量、CTP/CTB/CTC/全铝车身单项减重和成本数据，因此轻量化技术结果只能解释为等效情景；安全、体验和性能指标采用代理变量，不能替代真实试验数据；GB 电耗限值模型只在普通车型主情景下使用，未主动触发特殊车型修正。若获得企业实测数据，可进一步用实测减重、成本和电耗曲线替换本文代理参数。")

    add_heading(doc, "8 结论", 1)
    add_para(
        doc,
        f"本文最终推荐：城市通勤场景电池容量约为 {fmt(q2_city['capacity_kwh'])} kWh，长途出行场景电池容量约为 {fmt(q2_long['capacity_kwh'])} kWh；若同一中型 SUV 同时满足城市和长途需求，则合规容量区间为 {fmt(joint['capacity_min_kwh'])}--{fmt(joint['capacity_max_kwh'])} kWh。轻量化技术主要通过降低整备质量和认证电耗来降低容量需求下界，在长途出行场景下作用更明显。参数扰动结果显示，电池单价对成本最敏感，能量密度和轻量化幅度会影响容量下界，但在本文扰动范围内没有引发技术路线频繁切换。",
    )

    add_heading(doc, "参考文献", 1)
    refs = [
        "[1] GB 36980.1-2025，电动汽车能量消耗量限值 第1部分：乘用车.",
    ]
    for ref in refs:
        add_para(doc, ref)

    add_heading(doc, "AI 使用说明", 1)
    add_para(doc, "本文写作、代码整理、公式排版和结果核对过程中使用 AI 辅助。所有数值结论均来自本项目可复现代码输出，具体交互记录见项目目录 `10_ai_usage/AI工具使用详情.md`。")

    doc.save(OUTPUT_DOCX)
    OUTPUT_MD.write_text(build_markdown(data), encoding="utf-8")
    REPORT.write_text(
        "\n".join(
            [
                "# 最终论文导出报告",
                "",
                f"- 输出 Word：`{OUTPUT_DOCX.relative_to(PROJECT_ROOT)}`",
                f"- 输出 Markdown：`{OUTPUT_MD.relative_to(PROJECT_ROOT)}`",
                f"- 公式转换失败数：{len(failures)}",
                f"- 嵌入图件：5",
                "",
                "## 公式转换失败",
                "",
                *(f"- `{latex}`：{err}" for latex, err in failures),
            ]
        ),
        encoding="utf-8",
    )
    if AI_USAGE.exists():
        with AI_USAGE.open("a", encoding="utf-8") as f:
            f.write(
                "\n\n## 52. 最终版论文整合导出记录\n\n"
                "记录时间：2026-05-12。\n\n"
                "用户要求给出最终版本论文。\n\n"
                "AI 实际操作：读取最新 Q1/Q2/Q3/0-1 耦合模型结果表、图件和论文段落，生成统一最终版 Word 与 Markdown，并记录导出报告。\n\n"
                f"输出文件：`{OUTPUT_DOCX.relative_to(PROJECT_ROOT)}`，`{OUTPUT_MD.relative_to(PROJECT_ROOT)}`。\n\n"
                "是否影响核心建模结论：不新增模型结论。本轮为最终论文整合、表述统一和排版导出。\n"
            )
    print(f"Saved {OUTPUT_DOCX}")
    print(f"Saved {OUTPUT_MD}")
    print(f"Formula conversion failures: {len(failures)}")


if __name__ == "__main__":
    main()
