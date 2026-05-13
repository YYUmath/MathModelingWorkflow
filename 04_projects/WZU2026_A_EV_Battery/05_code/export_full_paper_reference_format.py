from __future__ import annotations

from datetime import date
from pathlib import Path

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt


ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = ROOT / "08_paper"
AUDIT_DIR = ROOT / "09_audit"
AI_DIR = ROOT / "10_ai_usage"
FIG_DIR = ROOT / "06_figures"

DOCX_OUT = OUT_DIR / "full_paper_reference_format_draft.docx"
MD_OUT = OUT_DIR / "full_paper_reference_format_draft.md"
REPORT_OUT = AUDIT_DIR / "full_paper_reference_format_generation_report.md"
AI_USAGE = AI_DIR / "AI工具使用详情.md"


TITLE = "基于多目标优化与情景鲁棒性分析的新能源汽车电池容量优化及政策适配研究"


def set_run_font(run, font_name="宋体", size=12, bold=False):
    run.font.name = font_name
    run._element.rPr.rFonts.set(qn("w:eastAsia"), font_name)
    run.font.size = Pt(size)
    run.bold = bold


def set_cell_shading(cell, fill="D9EAF7"):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:fill"), fill)
    tc_pr.append(shd)


def set_cell_text(cell, text, bold=False):
    cell.text = ""
    p = cell.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(str(text))
    set_run_font(r, size=10.5, bold=bold)


def format_table(table):
    table.style = "Table Grid"
    for i, row in enumerate(table.rows):
        for cell in row.cells:
            for p in cell.paragraphs:
                p.paragraph_format.space_before = Pt(0)
                p.paragraph_format.space_after = Pt(0)
                for r in p.runs:
                    set_run_font(r, size=10.5, bold=(i == 0))
            if i == 0:
                set_cell_shading(cell)


def add_para(doc, text="", first_line=True, align=None, size=12, bold=False):
    p = doc.add_paragraph()
    if align is not None:
        p.alignment = align
    p.paragraph_format.line_spacing = 1.25
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(3)
    if first_line:
        p.paragraph_format.first_line_indent = Cm(0.74)
    r = p.add_run(text)
    set_run_font(r, size=size, bold=bold)
    return p


def add_heading(doc, text, level=1):
    if level == 1:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.space_before = Pt(12)
        p.paragraph_format.space_after = Pt(6)
        r = p.add_run(text)
        set_run_font(r, font_name="黑体", size=15, bold=True)
    elif level == 2:
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(8)
        p.paragraph_format.space_after = Pt(4)
        r = p.add_run(text)
        set_run_font(r, font_name="黑体", size=13, bold=True)
    else:
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(6)
        p.paragraph_format.space_after = Pt(3)
        r = p.add_run(text)
        set_run_font(r, font_name="黑体", size=12, bold=True)
    return p


def add_formula(doc, text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(3)
    p.paragraph_format.space_after = Pt(3)
    r = p.add_run(text)
    set_run_font(r, font_name="Times New Roman", size=11)


def add_caption(doc, text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(6)
    r = p.add_run(text)
    set_run_font(r, size=10.5)


def add_picture(doc, path, caption, width_cm=14.5):
    if not path.exists():
        add_para(doc, f"（图件缺失：{path.name}）", first_line=False, align=WD_ALIGN_PARAGRAPH.CENTER)
        return
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run()
    run.add_picture(str(path), width=Cm(width_cm))
    add_caption(doc, caption)


def add_table(doc, headers, rows):
    table = doc.add_table(rows=1, cols=len(headers))
    for j, h in enumerate(headers):
        set_cell_text(table.rows[0].cells[j], h, bold=True)
    for row in rows:
        cells = table.add_row().cells
        for j, item in enumerate(row):
            set_cell_text(cells[j], item)
    format_table(table)
    return table


def setup_doc():
    doc = Document()
    section = doc.sections[0]
    section.page_width = Cm(21.59)
    section.page_height = Cm(27.94)
    section.top_margin = Cm(2.5)
    section.bottom_margin = Cm(2.5)
    section.left_margin = Cm(2.5)
    section.right_margin = Cm(2.5)

    styles = doc.styles
    normal = styles["Normal"]
    normal.font.name = "宋体"
    normal._element.rPr.rFonts.set(qn("w:eastAsia"), "宋体")
    normal.font.size = Pt(12)
    return doc


def add_cover(doc):
    for text, size, font in [
        ("温州大学", 36, "黑体"),
        ("2026年数学建模竞赛", 24, "黑体"),
    ]:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_after = Pt(12)
        r = p.add_run(text)
        set_run_font(r, font_name=font, size=size, bold=True)

    for text in [
        "参赛组别：    本科   （填写本科或研究生）",
        "选做题号：    A    （填写A或B）",
    ]:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_after = Pt(18)
        r = p.add_run(text)
        set_run_font(r, size=22)

    for _ in range(8):
        doc.add_paragraph()

    for text in ["温州大学教务处", "温州大学数理学院"]:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(text)
        set_run_font(r, font_name="黑体", size=18, bold=True)

    doc.add_page_break()


def build_docx():
    doc = setup_doc()
    add_cover(doc)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(TITLE)
    set_run_font(r, font_name="黑体", size=16, bold=True)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run("摘  要")
    set_run_font(r, font_name="黑体", size=14, bold=True)

    add_para(doc, "本文围绕新能源汽车电池容量优化与政策适配问题，依据 GB 36980.1-2025 纯电动乘用车能耗限值标准以及 2026--2027 年新能源汽车车辆购置税减免技术要求，构建了由政策合规判定、分场景容量优化、技术减重与参数扰动分析、产业政策建议组成的完整建模链。研究对象为题面给定的中型 SUV 样车，基础整备质量为 1800 kg，基础电耗为 12.0 kWh/100 km。考虑到题面未给出真实基准电池容量、车型分类细节和单项轻量化技术实测减重，本文将基准容量、可用电量比例、场景电耗修正和轻量化效果均作为情景参数处理。")
    add_para(doc, "针对问题一，建立政策合规性判定模型，将电池包能量密度、动力电池质量、整备质量、认证电耗和 GB 36980.1-2025 电耗限值连接起来，并通过 Pareto 筛选求得城市通勤和长途出行两类场景下的基础推荐容量。结果表明，城市通勤推荐容量为 43.10 kWh，长途出行推荐容量为 92.63 kWh，对应场景续航分别为 378.96 km 和 600.32 km，均满足政策合规和续航约束。")
    add_para(doc, "针对问题二，在第一问合规候选集基础上增加续航需求适配、政策合规要求、整车轻量化需求和经济性目标，建立分场景多目标容量优化模型。计算结果显示，城市通勤最优容量为 43.62 kWh，长途出行最优容量为 95.00 kWh。对于中型 SUV 样车，若同时满足城市通勤和长途出行，则合规容量区间为 92.63--130.00 kWh，其中 130.00 kWh 是本文枚举搜索范围内的上界，不代表车辆物理最大容量。")
    add_para(doc, "针对问题三，建立技术减重与电池容量增益量化模型，并对能量密度技术水平、轻量化减重幅度、电池单价、轻量化成本系数和电耗限值标准系数进行敏感性与鲁棒性分析。结果显示，长途场景下 CTC+全铝等效技术组合相对于无轻量化使容量下界下降 13.33 kWh；电池单价对成本最敏感，长途场景成本敏感性为 0.884；在 160 次鲁棒性抽样中，城市和长途场景可行率均为 100.0%。")
    add_para(doc, "针对问题四，结合模型结果和政策资料分析标准实施对车企研发方向、市场竞争格局和用户购车选择的影响。研究认为，能耗限值与购置税减免资格挂钩后，车企不宜单纯依靠堆高电池容量满足长续航需求，而应在电池系统效率、整车轻量化、长途能耗控制和成本之间进行协同优化。政府部门则应进一步明确标准执行口径，推动真实能耗与轻量化效果披露，并在政策实施中兼顾能效提升、消费者续航需求和企业成本压力。")
    add_para(doc, "关键词：新能源汽车；电池容量优化；GB 36980.1-2025；多目标优化；轻量化技术；敏感性分析；政策适配", first_line=False)

    add_heading(doc, "1 问题重述", 1)
    add_heading(doc, "1.1 问题背景", 2)
    add_para(doc, "新能源汽车电池容量直接影响车辆续航、整备质量、能耗、成本和政策合规性。较大容量有助于缓解用户里程焦虑，但会增加电池质量和整车质量，进而推高百公里电耗；轻量化技术能够缓解质量上升带来的电耗压力，却会增加制造成本。与此同时，2026 年起新能源汽车车辆购置税减免技术要求与纯电动乘用车能耗限值进一步衔接，车企容量设计必须同时满足用户需求和政策边界。")
    add_para(doc, "题目要求围绕某主流中型 SUV 样车，分析电池容量、能量密度、整车重量、能耗限值、轻量化技术和成本之间的关系，并给出城市通勤与长途出行两类场景下的容量配置建议。")
    add_heading(doc, "1.2 需要解决的问题", 2)
    for text in [
        "问题一：依据 GB 36980.1-2025 纯电动乘用车电耗限值强制标准，建立电池容量政策合规性判定模型，解释电池能量密度、整车重量、电耗限值和轻量化之间的耦合关系，并确定两类场景下的推荐容量。",
        "问题二：综合用户续航需求、政策合规要求和整车轻量化目标，建立多目标优化模型，求解城市通勤和长途出行场景下的最优电池容量，并给出中型 SUV 样车合规容量区间。",
        "问题三：选取电池能量密度、轻量化减重幅度、电池单价、轻量化成本系数和电耗限值标准等参数，分析不同参数变化和等效轻量化技术组合对容量配置空间和最优解的影响。",
        "问题四：结合模型结果和政策资料，分析 GB 36980.1-2025 标准对产业、车企研发、市场竞争和用户购车选择的影响，并提出车企容量设计建议和政府政策优化建议。",
    ]:
        add_para(doc, text)

    add_heading(doc, "2 问题分析", 1)
    add_para(doc, "本题的核心不是单纯寻找最大电池容量，而是在政策合规、用户续航、整车质量、轻量化成本和工程边界之间寻找可解释的折中。容量增加提升续航，但会增加整备质量；整备质量增加会改变认证电耗，并通过 GB 36980.1-2025 的分段函数影响法规限值；轻量化能降低质量和电耗，但其经济性取决于电池单价和轻量化成本。")
    add_para(doc, "因此，本文采用“政策合规可行域--分场景优化--参数扰动--政策建议”的路线。第一问给出可行域和基础推荐容量；第二问在第一问基础上加入场景目标函数并求解中型 SUV 合规容量区间；第三问将前两问模型作为基准求解器，分析参数变化、技术减重和鲁棒性；第四问把模型结果转化为产业影响判断和政策建议。")

    add_heading(doc, "3 模型假设", 1)
    assumptions = [
        "研究对象按题面纯电动乘用车主线处理，主情景采用普通 M1 类纯电动乘用车分支，不触发 GB 36980.1-2025 中 1.03 或 1.20 的限值修正。由于题面未给出最大设计总质量、座椅排数、驱动型式、PMR、TMR 和加速时间等字段，真实车型适用性仍需申报资料确认。",
        "基础整备质量 1800 kg 被视为已经包含某一未知基准电池包，因此整备质量采用相对容量或电池质量变化模型，避免重复计入基准电池质量。",
        "基础电耗 12.0 kWh/100 km 在主情景中作为法规认证口径电耗基准使用；若实际测试口径不同，应重新校准。",
        "题面未给出真实基准电池容量，第一问和第二问采用 60 kWh 主情景或情景参数进行相对计算，不将其写成真实车型参数。",
        "题面只给出 CTP、CTB、CTC 与全铝车身等综合轻量化可实现 100--200 kg 减重，未给单项技术实测减重。因此本文采用包级等效技术组合，不拆分单项真实贡献。",
        "城市通勤续航需求为 350 km，长途出行续航需求为 600 km；场景电耗修正、可用电量比例和可达折减均为情景参数。",
        "成本模型只考虑电池容量成本和轻量化直接成本，不包含研发、供应链、模具、制造节拍和规模效应等间接成本。",
    ]
    for i, text in enumerate(assumptions, start=1):
        add_para(doc, f"假设{i}：{text}")

    add_heading(doc, "4 符号说明", 1)
    add_table(doc, ["符号", "含义", "单位"], [
        ["x", "电池容量", "kWh"],
        ["e_b", "电池包能量密度", "Wh/kg"],
        ["m_b", "动力电池质量", "kg"],
        ["CM", "整车整备质量", "kg"],
        ["E_cert", "法规认证口径电耗", "kWh/100 km"],
        ["E_lim", "GB 36980.1-2025 对应电耗限值", "kWh/100 km"],
        ["m_E", "电耗限值裕度", "kWh/100 km"],
        ["L", "综合轻量化减重", "kg"],
        ["R_s", "场景 s 下的续航里程", "km"],
        ["D_s", "场景 s 下的续航需求", "km"],
        ["rho_s", "场景电耗修正系数", "-"],
        ["C", "代理直接成本", "元"],
    ])

    add_heading(doc, "5 问题一模型的建立与求解", 1)
    add_heading(doc, "5.1 政策合规性判定模型", 2)
    add_para(doc, "GB 36980.1-2025 将纯电动乘用车能量消耗量限值与整车整备质量直接关联。对于普通纯电动乘用车，基础限值函数可写为：")
    add_formula(doc, "ECL(CM)=10.1,  CM<=1090")
    add_formula(doc, "ECL(CM)=0.00556(CM-1780)+13.92,  1090<CM<=2710")
    add_formula(doc, "ECL(CM)=19.1,  CM>2710")
    add_para(doc, "计算结果按标准要求保留至小数点后一位。由于题面未提供车型特殊修正所需字段，本文主情景采用普通车型修正因子 1。候选方案的政策合规裕度定义为：")
    add_formula(doc, "m_E=E_lim(CM)-E_cert")
    add_para(doc, "当 m_E>=0 时，候选容量方案在当前情景下满足电耗限值要求；否则不具备政策可行性。该判定只表示模型情景下的合规，不等同于真实车型型式认证结论。")

    add_heading(doc, "5.2 能量密度--整备质量--电耗限值耦合模型", 2)
    add_para(doc, "第一问将决策变量设为电池包能量密度 e_b、动力电池质量 m_b 和轻量化水平 L，电池容量由二者派生：")
    add_formula(doc, "x=e_b m_b/1000")
    add_para(doc, "整备质量由基础整备质量、电池质量变化和轻量化减重共同决定；认证电耗则随整备质量变化而变化。容量、质量和电耗限值之间形成闭合链：电池容量影响整备质量，整备质量同时影响认证电耗和法规限值，因此合规裕度并非容量的单调函数。")
    add_picture(doc, FIG_DIR / "q1_clean_fig1_density_mass_limit.png", "图1 电池能量密度、整备质量与电耗限值裕度耦合关系")

    add_heading(doc, "5.3 分场景多目标规划与求解", 2)
    add_para(doc, "在政策合规候选集中，分别加入城市通勤和长途出行续航需求约束，并以成本最小、场景续航最大和综合合规裕度最大为主要优化方向。由于目标之间存在冲突，本文采用网格枚举和 Pareto 非支配筛选，而不是人为设定单一加权目标。")
    add_formula(doc, "min C,  max R_s,  max H")
    add_para(doc, "其中 H 为综合合规裕度指标，综合考虑法规合规、续航、安全、体验和性能等代理指标。安全、体验和性能因题面缺乏实测数据，不作真实安全或操控评价，只作为容量方案的工程解释性代理变量。")
    add_picture(doc, FIG_DIR / "q1_clean_fig2_scenario_pareto.png", "图2 城市通勤与长途出行情景 Pareto 前沿")

    add_heading(doc, "5.4 问题一结果分析", 2)
    add_table(doc, ["场景", "容量/kWh", "能量密度/(Wh/kg)", "电池质量/kg", "轻量化水平", "整备质量/kg", "场景续航/km", "综合裕度"], [
        ["城市通勤", "43.102", "179.592", "240.000", "200 kg", "1480.000", "378.961", "0.430"],
        ["长途出行", "92.633", "181.633", "510.000", "200 kg", "1750.000", "600.318", "0.601"],
    ])
    add_para(doc, "问题一结果表明，城市通勤场景因续航需求较低，推荐容量约为 43.10 kWh；长途出行场景受 600 km 需求约束，推荐容量提高至 92.63 kWh。两个推荐方案均采用 200 kg 等效轻量化情景，说明在当前题面参数和综合裕度评价下，轻量化有助于降低整备质量并改善合规裕度。")
    add_picture(doc, FIG_DIR / "q1_clean_fig3_recommendation.png", "图3 问题一两类场景推荐方案关键指标对比")

    add_heading(doc, "6 问题二模型的建立与求解", 1)
    add_heading(doc, "6.1 分场景容量优化模型", 2)
    add_para(doc, "问题二继承第一问政策合规候选集，并在此基础上新增续航需求适配、政策合规要求、整车轻量化需求和经济性目标。其多目标模型可写为：")
    add_formula(doc, "max F=(F_R,F_E,F_L,F_C)")
    add_para(doc, "其中 F_R 表示续航需求适配度，F_E 表示政策合规得分，F_L 表示轻量化得分，F_C 表示经济性得分。为从 Pareto 解集中给出代表方案，本文再用综合得分 S 对非支配解排序。")
    add_formula(doc, "S=w_R F_R+w_E F_E+w_L F_L+w_C F_C")
    add_picture(doc, FIG_DIR / "q2_clean_fig1_three_objective_pareto.png", "图4 续航需求、政策合规与轻量化三目标 Pareto 解空间")

    add_heading(doc, "6.2 中型 SUV 合规容量区间模型", 2)
    add_para(doc, "对题面中型 SUV 样车，在政策合规、城市通勤、长途出行以及双场景联合约束下分别统计容量可行区间。容量区间的下界体现刚好满足约束所需的最小容量，上界 130.00 kWh 为本文求解器枚举搜索边界内的上界，不代表工程物理最大容量。")
    add_picture(doc, FIG_DIR / "q2_clean_fig2_capacity_feasibility_map.png", "图5 中型 SUV 容量可行域在约束叠加下的收缩过程")

    add_heading(doc, "6.3 问题二结果分析", 2)
    add_table(doc, ["场景", "最优容量/kWh", "能量密度/(Wh/kg)", "电池质量/kg", "轻量化水平", "场景续航/km", "综合得分"], [
        ["城市通勤", "43.622", "193.878", "225.000", "200 kg", "377.034", "0.965"],
        ["长途出行", "95.000", "200.000", "475.000", "200 kg", "605.941", "0.957"],
    ])
    add_table(doc, ["区间类型", "可行解数", "容量下界/kWh", "容量上界/kWh", "最低代理成本/元", "最大电耗裕度"], [
        ["仅政策合规", "11496", "40.000", "130.000", "32000.000", "2.230"],
        ["城市通勤", "11225", "40.000", "130.000", "35657.143", "2.230"],
        ["长途出行", "3307", "92.633", "130.000", "84106.122", "2.110"],
        ["双场景联合", "3307", "92.633", "130.000", "84106.122", "2.110"],
    ])
    add_para(doc, "结果显示，城市通勤最优容量为 43.62 kWh，长途出行最优容量为 95.00 kWh。仅考虑政策合规或城市通勤时，可行容量区间较宽；加入长途 600 km 需求后，容量下界提高至 92.63 kWh，双场景联合区间与长途区间一致，说明长途出行需求是当前中型 SUV 容量配置的主约束。")
    add_picture(doc, FIG_DIR / "q2_clean_fig3_optimum_engineering_profile.png", "图6 长途方案相对城市方案的关键工程量变化")

    add_heading(doc, "7 问题三模型的建立与求解", 1)
    add_heading(doc, "7.1 技术减重与容量增益量化模型", 2)
    add_para(doc, "第三问以前两问模型为基准求解器，不重复展开底层容量--质量--电耗链，而是围绕关键参数扰动和等效技术组合展开。设 M_s(theta,z) 表示场景 s 下、参数向量 theta 和技术组合 z 给定时的固定组合求解器，输出容量下界、成本、合规裕度和推荐方案。")
    add_para(doc, "由于题面未给 CTP、CTB、CTC 和全铝车身单项真实减重，本文将其转化为无轻量化、CTP、CTB、CTC、CTC+全铝五类等效技术组合情景。容量增益定义为相对于无轻量化方案的容量下界下降量。")
    add_formula(doc, "G_x(s,z)=x_min(s,z_0)-x_min(s,z)")
    add_picture(doc, FIG_DIR / "q3_final_fig1_capacity_floor_gain.png", "图7 不同等效技术组合下的容量下界与容量增益")

    add_heading(doc, "7.2 参数敏感性与鲁棒性模型", 2)
    add_para(doc, "关键参数包括能量密度技术水平、轻量化减重幅度、电池单价、轻量化成本系数和电耗限值标准系数。单因素敏感性通过比较参数扰动前后的最优容量、成本、容量下界和技术路线是否切换来衡量；鲁棒性分析采用 Monte Carlo 情景抽样，统计可行率、容量分位区间和最常见技术组合。")
    add_picture(doc, FIG_DIR / "q3_final_fig3_sensitivity_heatmap.png", "图8 关键参数对容量、成本和容量下界的敏感性")
    add_picture(doc, FIG_DIR / "q3_final_fig4_density_response.png", "图9 能量密度技术水平变化下的容量响应")
    add_picture(doc, FIG_DIR / "q3_final_fig5_robustness.png", "图10 鲁棒性抽样下的容量分布与技术组合稳定性")

    add_heading(doc, "7.3 问题三结果分析", 2)
    add_table(doc, ["场景", "技术组合", "等效减重/kg", "容量下界/kWh", "下界下降/kWh", "容量收益/(kWh/万元)"], [
        ["城市通勤", "CTP", "100", "41.837", "2.735", "5.469"],
        ["城市通勤", "CTB", "125", "41.112", "3.459", "5.535"],
        ["城市通勤", "CTC", "150", "40.500", "4.071", "5.429"],
        ["城市通勤", "CTC+全铝", "200", "40.000", "4.571", "4.571"],
        ["长途出行", "CTP", "100", "99.357", "6.602", "13.204"],
        ["长途出行", "CTB", "125", "97.653", "8.306", "13.290"],
        ["长途出行", "CTC", "150", "95.878", "10.082", "13.442"],
        ["长途出行", "CTC+全铝", "200", "92.633", "13.327", "13.327"],
    ])
    add_para(doc, "技术减重结果显示，轻量化对长途出行场景的容量增益更明显。长途场景下，CTC+全铝组合使容量下界相对无轻量化下降 13.33 kWh；单位成本容量收益最高的是 CTC 组合，为 13.44 kWh/万元。该结论只表示当前等效技术组合情景下的容量空间变化，不表示各项技术的真实单项减重。")
    add_table(doc, ["场景", "可行率", "容量均值/kWh", "5%分位/kWh", "中位数/kWh", "95%分位/kWh", "最常见组合", "频率"], [
        ["城市通勤", "1.000", "43.420", "42.520", "43.325", "44.317", "CTC+全铝", "1.000"],
        ["长途出行", "1.000", "96.238", "94.113", "96.354", "98.041", "CTC+全铝", "1.000"],
    ])
    add_para(doc, "敏感性分析表明，电池单价对成本影响最大，长途场景成本敏感性为 0.884；轻量化减重幅度对容量下界也有较明显影响。电耗限值标准系数在当前扰动范围内未引起代表性方案切换，说明当前样车和参数范围下最优候选具有一定合规裕度，但不能据此认为法规标准不重要。鲁棒性抽样中两类场景可行率均为 1.000，表明当前参数范围内模型可行性较稳定。")

    add_heading(doc, "8 问题四政策影响与建议", 1)
    add_heading(doc, "8.1 产业影响分析", 2)
    add_para(doc, "从车企研发方向看，GB 36980.1-2025 将能耗限值与整备质量相联系，且 2026--2027 年减免车辆购置税技术要求将纯电动乘用车电耗与该标准对应限值挂钩。这意味着企业不能只通过增加电池容量满足长续航，而需要同步控制整备质量、认证电耗和长途场景能耗。")
    add_para(doc, "从市场竞争格局看，标准实施会提高高能耗、大质量车型进入减免税目录的技术门槛。具备电池系统效率、轻量化集成和能耗控制能力的企业，在满足长途续航需求时更可能保持成本优势。不过本文没有销量和真实竞品数据，因此该判断只能作为模型结果支持下的定性推论。")
    add_para(doc, "从用户购车选择看，城市通勤用户不必盲目追求过高容量；长途出行用户则应关注可用电量比例、长途能耗和合规裕度，而不仅看标称容量。模型结果显示，城市通勤最优容量约 43.6 kWh，长途出行最优容量约 95.0 kWh，场景差异明显。")

    add_heading(doc, "8.2 车企容量设计与选型建议", 2)
    add_table(doc, ["车型或市场情景", "容量配置策略", "轻量化策略", "模型依据"], [
        ["城市通勤导向车型", "围绕 43--45 kWh 满足 350 km 需求，避免过度容量", "可选择低强度或中强度轻量化", "城市通勤最优容量与容量区间"],
        ["长途续航导向车型", "围绕 93--95 kWh 形成基础方案，并保留场景裕度", "优先考虑较强轻量化和长途能耗控制", "长途最优容量与联合容量区间"],
        ["成本敏感市场", "在满足续航和合规后优先比较代理成本", "避免无效强轻量化，评估电池单价与轻量化成本边界", "经济性目标和敏感性分析"],
        ["合规裕度优先车型", "在最低成本候选外选择更高合规裕度 Pareto 方案", "可采用更强轻量化换取合规余量", "Pareto 解和电耗裕度"],
        ["电池价格较高环境", "减少对大容量电池堆叠的依赖", "轻量化和能效优化经济性提高", "电池单价成本敏感性"],
    ])
    add_para(doc, "总体建议是：车企应将容量设计从单一容量最大化转向容量、能量密度、轻量化、认证电耗和成本的协同优化。特别是长途车型，应优先降低长途场景电耗并提升电池系统可用效率。")

    add_heading(doc, "8.3 政府政策优化建议", 2)
    add_table(doc, ["建议对象", "建议内容", "支撑依据", "说明"], [
        ["政府部门", "明确 GB 36980.1-2025 与购置税减免目录的执行口径", "2025 年第 24 号公告；GB 条款", "降低企业申报不确定性"],
        ["政府部门", "鼓励披露真实能耗、轻量化效果和电池系统效率", "标准申报字段；模型情景参数边界", "减少消费者与企业之间的信息不对称"],
        ["政府部门", "标准实施兼顾长续航需求与企业成本压力", "长途容量区间；成本敏感性", "避免简单依赖大容量电池路线"],
        ["政府部门", "持续完善高性能、四驱、越野等特殊车型分类说明", "1.03 和 1.20 修正规则", "便于企业准确判断限值"],
    ])
    add_para(doc, "政策优化应以提高整车能效为主线，同时保留足够清晰的申报和解释机制。认证电耗和用户场景续航应严格区分：前者用于政策合规，后者受驾驶场景、气候、速度、辅助能耗和可用电量比例影响。")
    add_picture(doc, FIG_DIR / "question_logic_q4_evidence_chain.png", "图11 模型结果到产业建议的证据链")

    add_heading(doc, "9 模型检验与可复现性说明", 1)
    add_para(doc, "本文所有核心数值结果均来自项目内可运行脚本。第一问、第二问和第三问分别对应 q1_clean_solver.py、q2_clean_solver.py 和 q3_final_solver.py。输出表格保存在 07_tables 目录，图件保存在 06_figures 目录。三个求解器均采用显式网格枚举、Pareto 筛选、固定参数设置和固定输出规则，不依赖外部网络或随机优化器。第三问鲁棒性分析使用固定抽样规模和固定随机种子。")
    add_table(doc, ["问题", "代码入口", "主要输出"], [
        ["问题一", "05_code/q1_clean_solver.py", "q1_clean_recommendations.csv；q1_clean_fig1--fig3"],
        ["问题二", "05_code/q2_clean_solver.py", "q2_clean_optimal_capacities.csv；q2_clean_suv_capacity_intervals.csv"],
        ["问题三", "05_code/q3_final_solver.py", "q3_final_sensitivity.csv；q3_final_robustness_summary.csv"],
        ["完整论文", "05_code/export_full_paper_reference_format.py", "full_paper_reference_format_draft.docx"],
    ])

    add_heading(doc, "10 模型评价与改进", 1)
    add_heading(doc, "10.1 模型优点", 2)
    add_para(doc, "第一，模型区分法规认证电耗和用户场景电耗，避免用用户续航口径替代政策合规口径。第二，模型将电池容量、能量密度、整备质量、认证电耗、法规限值、续航、轻量化和成本连接成闭合链条。第三，对题面未给出的参数均采用情景设定并保留边界声明，降低了编造真实车型数据的风险。第四，结果表格和图件均由代码生成，可复现性较好。")
    add_heading(doc, "10.2 模型局限", 2)
    add_para(doc, "模型没有真实车型认证数据，不能直接判断某一量产车型是否满足购置税减免资格；基础电耗 12.0 kWh/100 km 的真实测试口径仍需核验；轻量化减重为等效包级情景，不能拆分为 CTP、CTB、CTC 或全铝车身单项实测贡献；能耗模型采用题面给出的近似关系，未显式考虑风阻、滚阻、热管理、低温、高速驾驶和驾驶行为等因素；成本模型也未包含研发和制造固定成本。")
    add_heading(doc, "10.3 改进方向", 2)
    add_para(doc, "后续可引入真实车型申报资料，补充最大设计总质量、驱动型式、座椅排数、加速性能、PMR、TMR 和型式认证电耗；可用真实道路或认证数据校准可用电量比例和场景电耗修正系数；也可建立更完整的车辆能耗机理模型和工程经济成本模型，以提高产业建议的可信度。")

    add_heading(doc, "参考文献", 1)
    refs = [
        "[1] 国家市场监督管理总局，国家标准化管理委员会. GB 36980.1-2025 电动汽车能量消耗量限值 第1部分：乘用车[S]. 2025.",
        "[2] 工业和信息化部，财政部，税务总局. 关于2026--2027年减免车辆购置税新能源汽车产品技术要求的公告[Z]. 2025年第24号，2025.",
        "[3] 财政部，税务总局，工业和信息化部. 关于延续和优化新能源汽车车辆购置税减免政策的公告[Z]. 2023年第10号，2023.",
        "[4] 国家市场监督管理总局，国家标准化管理委员会. GB/T 18386.1-2021 电动汽车能量消耗量和续驶里程试验方法 第1部分：轻型汽车[S]. 2021.",
        "[5] 市场监管总局. 全球首个电动汽车电耗限值强制性标准即将实施[EB/OL]. 2025.",
    ]
    for ref in refs:
        add_para(doc, ref, first_line=False)

    add_heading(doc, "附录 A 代码与结果文件", 1)
    add_para(doc, "主要可复现命令如下：", first_line=False)
    add_formula(doc, "python 04_projects/WZU2026_A_EV_Battery/05_code/q1_clean_solver.py")
    add_formula(doc, "python 04_projects/WZU2026_A_EV_Battery/05_code/q2_clean_solver.py")
    add_formula(doc, "python 04_projects/WZU2026_A_EV_Battery/05_code/q3_final_solver.py")
    add_para(doc, "主要结果表包括 q1_clean_recommendations.csv、q2_clean_optimal_capacities.csv、q2_clean_suv_capacity_intervals.csv、q3_final_technology_gain.csv、q3_final_sensitivity.csv 和 q3_final_robustness_summary.csv。")

    add_heading(doc, "附录 B 结论边界声明", 1)
    add_para(doc, "本文所有数值结果均基于题面参数、政策资料和本文设定的情景参数。基准容量、可用电量比例、场景电耗修正和等效轻量化技术组合均不是真实车型认证数据。本文结论用于解释容量配置与政策适配之间的相对关系，不直接作为真实车型购置税减免资格判定依据。")

    doc.save(DOCX_OUT)


MD_TEXT = f"""# {TITLE}

本文件由 `05_code/export_full_paper_reference_format.py` 生成，与同名 Word 版本内容一致。完整排版版见：

`08_paper/full_paper_reference_format_draft.docx`

## 摘要

本文围绕新能源汽车电池容量优化与政策适配问题，依据 GB 36980.1-2025 纯电动乘用车能耗限值标准以及 2026--2027 年新能源汽车车辆购置税减免技术要求，构建政策合规判定、分场景容量优化、技术减重与参数扰动分析、产业政策建议组成的建模链。

问题一推荐容量：城市通勤 43.10 kWh，长途出行 92.63 kWh。问题二最优容量：城市通勤 43.62 kWh，长途出行 95.00 kWh；中型 SUV 双场景合规容量区间为 92.63--130.00 kWh。问题三显示长途场景 CTC+全铝等效组合相对无轻量化使容量下界下降 13.33 kWh，电池单价对成本最敏感。问题四据此提出车企和政府政策建议。

关键词：新能源汽车；电池容量优化；GB 36980.1-2025；多目标优化；轻量化技术；敏感性分析；政策适配

> 注：Markdown 仅作快速审阅底稿，正式图表和页面格式以 Word 文件为准。
"""


def write_auxiliary_files():
    MD_OUT.write_text(MD_TEXT, encoding="utf-8")
    REPORT_OUT.write_text(
        "\n".join(
            [
                "# 完整论文生成报告",
                "",
                f"生成日期：{date.today().isoformat()}",
                "",
                "## 输出文件",
                "",
                f"- `{DOCX_OUT.relative_to(ROOT)}`",
                f"- `{MD_OUT.relative_to(ROOT)}`",
                "",
                "## 格式依据",
                "",
                "- 参考用户提供的 `A本科组.docx`：封面结构、摘要与关键词位置、标题层级、表格边框、正文页边距。",
                "- 页面边距采用 2.5 cm；页面尺寸按参考文件保持 21.59 cm × 27.94 cm。",
                "- 图题置于图下，表格采用三线倾向的网格表样式并统一宋体。",
                "",
                "## 内容依据",
                "",
                "- 第一问：`q1_clean_*` 运行报告、表格和图件。",
                "- 第二问：`q2_clean_*` 运行报告、表格和图件。",
                "- 第三问：`q3_final_*` 运行报告、表格和图件。",
                "- 第四问：政策资料、模型结果和题目要求审查文件。",
                "",
                "## 重要边界",
                "",
                "- 未修改模型代码、求解参数和 CSV 结果。",
                "- 未引入真实车型认证数据。",
                "- 轻量化技术仅作为等效组合情景，不拆分单项实测减重。",
                "- Word 中公式以排版文本呈现，后续如需正式公式对象，可再走 OMML 转换流程。",
            ]
        ),
        encoding="utf-8",
    )

    AI_DIR.mkdir(parents=True, exist_ok=True)
    with AI_USAGE.open("a", encoding="utf-8") as f:
        f.write(
            "\n\n## 45. 完整论文参考格式版生成记录\n\n"
            f"记录时间：{date.today().isoformat()}。\n\n"
            "用户提供 `A本科组.docx` 作为格式参考，要求开始写完整论文，特别参考其格式。\n\n"
            "AI 实际操作：\n\n"
            "1. 使用 `chinese-paper-writer` 规则控制中文数学建模论文结构、证据链和结论边界；\n"
            "2. 解析参考 Word 的封面、摘要、标题层级、表格和页面边距等格式特征；\n"
            "3. 读取第一问 `q1_clean_*`、第二问 `q2_clean_*`、第三问 `q3_final_*` 的运行报告、论文段落、结果表和图件；\n"
            "4. 基于最新结果生成完整论文 Word 与 Markdown 底稿：\n"
            f"   - `{DOCX_OUT.relative_to(ROOT)}`\n"
            f"   - `{MD_OUT.relative_to(ROOT)}`\n"
            "5. 生成完整论文导出脚本和生成报告。\n\n"
            "是否采纳：\n\n"
            "当前输出为完整论文格式化初稿，仍需人工检查封面信息、公式对象、图表跨页、参考文献格式和最终提交要求。\n\n"
            "是否影响核心建模结论：\n\n"
            "未影响。该轮只进行论文整合、格式化和写作表达，没有修改模型公式、代码参数、求解结果、图表数据或核心数值结论。\n"
        )


if __name__ == "__main__":
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    AUDIT_DIR.mkdir(parents=True, exist_ok=True)
    build_docx()
    write_auxiliary_files()
    print(f"Wrote {DOCX_OUT}")
    print(f"Wrote {MD_OUT}")
    print(f"Wrote {REPORT_OUT}")
