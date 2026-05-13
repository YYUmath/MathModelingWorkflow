"""Export two abstract versions for the final EV battery paper."""

from __future__ import annotations

from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt


PROJECT_ROOT = Path(__file__).resolve().parents[1]
SOURCE_DOCX = Path(r"C:\Users\ycy78\Documents\xwechat_files\wxid_sjaf0yr07ut312_34a3\msg\file\2026-05\A本科组(2).docx")
OUTPUT_DOCX = PROJECT_ROOT / "08_paper" / "最终论文摘要润色与重写.docx"

KEYWORDS = "关键词：电池容量优化；多目标优化；轻量化技术；敏感性分析；Pareto非支配筛选"


POLISHED_ABSTRACT = [
    (
        "针对问题一，首先，本文建立电池容量政策合规性判定模型，将合规性判定分为强制法规合规判定和综合合规裕度判定两个层次；"
        "其次，根据电池容量、包级能量密度、电池包质量、整车整备质量、认证电耗和法规电耗限值之间的传递关系，建立能量密度—整备质量—电耗限值非线性耦合模型；"
        "然后，采用 0-1 决策变量描述 CTP、CTB、CTC 电池集成技术和全铝车身轻量化技术是否被采用，建立轻量化技术 0-1 选择模型；"
        "最后，以成本最小化、续航能力最大化和综合合规裕度最大化为目标，结合场景续航、电耗限值、续航需求和整车质量限制等约束，构建分场景多目标规划模型，"
        "并采用网格枚举与 Pareto 非支配筛选方法求解城市通勤和长途出行两类场景下的推荐容量。"
    ),
    (
        "针对问题二，首先，本文将问题一建立的合规判定模型和容量优化模型代入题目给定的中型 SUV 样车参数，形成具体车型的参数化求解模型；"
        "其次，在问题一目标函数基础上加入续航适配、法规合规和轻量化水平三个目标，构建分场景六目标优化模型；"
        "然后，以强制法规合规和场景最低续航需求为筛选条件，构建城市通勤和长途出行两类场景的候选方案集合，并通过 Pareto 非支配筛选和综合评分选取代表性方案；"
        "最后，比较不同场景下的容量区间，确定同时满足城市通勤和长途出行需求的联合合规容量范围。结果表明，长途出行需求是决定该中型 SUV 样车容量下界的主要约束。"
    ),
    (
        "针对问题三，首先，本文沿用问题一中的轻量化技术 0-1 选择模型，固定不同技术组合，比较其对应的容量配置区间；"
        "其次，以无轻量化方案为基准，从容量下界收益、容量区间宽度增益和单位轻量化成本容量收益三个方面评价技术减重效果；"
        "然后，选取电池能量密度、轻量化减重幅度、电池单价、轻量化成本系数和电耗限值标准系数作为关键扰动参数，建立单因素敏感性分析模型，并设置技术路线切换指标；"
        "最后，通过 Monte Carlo 抽样进行鲁棒性分析，检验推荐容量和技术组合在多参数同时扰动下的稳定性。结果表明，CTC+全铝组合对容量配置空间的改善作用最明显，电池单价和轻量化减重幅度是影响结果的重要因素。"
    ),
    (
        "针对问题四，首先，本文基于问题一和问题二的容量优化结果，分析不同使用场景下电池容量配置和合规容量区间的差异；"
        "其次，结合问题三的轻量化技术收益和敏感性分析结果，讨论 GB 36980.1—2025 标准对车企容量设计、轻量化技术选择和成本控制策略的影响；"
        "然后，从市场角度分析标准实施后新能源汽车竞争方式由“续航竞争”向“效率竞争”转变的趋势；"
        "最后，分别从车企和政府部门角度提出建议：车企应按使用场景配置电池容量并重视轻量化技术，政府应继续完善能耗限值标准、支持轻量化和高效电驱技术研发，并加强真实续航与能耗信息披露。"
    ),
]


REWRITTEN_ABSTRACT = [
    (
        "针对问题一，首先，本文根据 GB 36980.1—2025 中能量消耗量限值与整车整备质量的关系，建立强制法规合规判定模型，并定义政策合规裕度；"
        "其次，在强制合规基础上，将法规合规、续航改善、安全冗余、用户体验和性能维持等指标进行归一化处理，构建综合合规裕度判定模型；"
        "然后，围绕电池容量、包级能量密度、整车整备质量和认证电耗之间的关系，建立能量密度—整备质量—电耗限值耦合模型，并引入轻量化技术 0-1 选择模型；"
        "最后，构建以成本、续航和综合合规裕度为目标的分场景多目标规划模型，采用网格枚举与 Pareto 非支配筛选方法求解。"
    ),
    (
        "针对问题二，首先，本文把问题一的通用模型转化为中型 SUV 样车的参数化模型，代入基础整备质量、基础电耗等已知参数；"
        "其次，在问题一三目标模型基础上增加续航适配、政策合规和轻量化三个目标，构建六目标优化模型；"
        "然后，按照强制法规合规、场景最低续航需求和容量可行区间逐层筛选候选方案，并利用 Pareto 非支配筛选和综合评价方法确定代表性容量方案；"
        "最后，对比仅政策合规、城市通勤、长途出行和双场景联合四类容量区间。结果表明，长途出行需求显著抬高容量下界，是双场景联合容量区间的主要决定因素。"
    ),
    (
        "针对问题三，首先，本文在前两问模型基础上引入电池能量密度、轻量化减重幅度、电池单价、轻量化成本系数和电耗限值标准系数等关键扰动参数；"
        "其次，从容量下界收益、容量区间宽度增益和单位轻量化成本容量收益三个方面，构建技术减重与电池容量增益的量化模型；"
        "然后，采用单因素扰动方法，选取最优容量、最优方案成本和容量下界作为敏感性分析指标，构建综合敏感性强度，并设置技术路线切换指示变量；"
        "最后，通过 Monte Carlo 抽样进行情景鲁棒性分析。结果表明，轻量化技术能够降低容量配置下界，其中 CTC+全铝组合改善效果最好，推荐容量和技术组合在设定扰动范围内较稳定。"
    ),
    (
        "针对问题四，首先，本文根据问题一的分场景推荐容量和问题二的中型 SUV 合规容量区间，分析新标准对电池容量配置的约束作用；"
        "其次，根据问题三的技术减重效果、敏感性分析和鲁棒性分析，分析轻量化技术和成本因素对车企研发决策的影响；"
        "然后，从车企、市场和用户角度讨论 GB 36980.1—2025 标准可能带来的产业影响，指出市场竞争将由“续航竞争”向“效率竞争”转变；"
        "最后，针对车企提出分场景容量配置和轻量化技术选择建议，针对政府部门提出完善能耗限值标准、支持轻量化和高效电驱技术研发、加强真实续航与能耗信息披露等建议。"
    ),
]


def set_run_font(run, size: float = 10.5, bold: bool = False, name: str = "宋体") -> None:
    run.bold = bold
    run.font.name = name
    run.font.size = Pt(size)
    r_pr = run._element.get_or_add_rPr()
    r_fonts = r_pr.rFonts
    if r_fonts is None:
        r_fonts = OxmlElement("w:rFonts")
        r_pr.append(r_fonts)
    r_fonts.set(qn("w:eastAsia"), name)


def add_center_heading(doc: Document, text: str, size: float = 14) -> None:
    paragraph = doc.add_paragraph()
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = paragraph.add_run(text)
    set_run_font(run, size=size, bold=True)


def add_paragraph(doc: Document, text: str, indent: bool = True, size: float = 10.5) -> None:
    paragraph = doc.add_paragraph()
    if indent:
        paragraph.paragraph_format.first_line_indent = Pt(21)
    paragraph.paragraph_format.line_spacing = 1.25
    paragraph.paragraph_format.space_after = Pt(3)
    run = paragraph.add_run(text)
    set_run_font(run, size=size)


def add_keywords(doc: Document) -> None:
    add_paragraph(doc, KEYWORDS)


def export_docx() -> None:
    OUTPUT_DOCX.parent.mkdir(parents=True, exist_ok=True)

    doc = Document()
    normal = doc.styles["Normal"]
    normal.font.name = "宋体"
    normal._element.get_or_add_rPr().get_or_add_rFonts().set(qn("w:eastAsia"), "宋体")
    normal.font.size = Pt(10.5)

    add_center_heading(doc, "最终论文摘要润色与重写", size=16)
    add_paragraph(doc, f"依据文件：{SOURCE_DOCX.name}", indent=False, size=9)

    add_center_heading(doc, "摘要润色版（保留原摘要结构）", size=14)
    for paragraph in POLISHED_ABSTRACT:
        add_paragraph(doc, paragraph)
    add_keywords(doc)

    doc.add_page_break()
    add_center_heading(doc, "摘要重写版（根据正文重写）", size=14)
    for paragraph in REWRITTEN_ABSTRACT:
        add_paragraph(doc, paragraph)
    add_keywords(doc)

    doc.save(OUTPUT_DOCX)


if __name__ == "__main__":
    export_docx()
    print(OUTPUT_DOCX)
