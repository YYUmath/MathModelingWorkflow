"""Export a MathType-style visual Word document for Q1.

MathType is not installed on this machine, so this script renders equations
with Matplotlib mathtext into high-resolution transparent PNG assets and inserts
them into Word with right-aligned equation numbers. This gives paper-grade
visual equation layout while keeping the OMML version as the editable-equation
backup.
"""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt


PROJECT_ROOT = Path(__file__).resolve().parents[1]
PAPER_DIR = PROJECT_ROOT / "08_paper"
FIG_DIR = PROJECT_ROOT / "06_figures"
TABLE_DIR = PROJECT_ROOT / "07_tables"
AUDIT_DIR = PROJECT_ROOT / "09_audit"
FORMULA_DIR = FIG_DIR / "q1_v3_mathtype_style_formulas"
OUTPUT_DOCX = PAPER_DIR / "q1_v3_problem1_paper_level_mathtype_style.docx"


def set_run_font(run, east_asia: str = "宋体", latin: str = "Times New Roman", size: float = 10.5) -> None:
    run.font.name = latin
    run.font.size = Pt(size)
    run._element.rPr.rFonts.set(qn("w:eastAsia"), east_asia)


def style_doc(doc: Document) -> None:
    section = doc.sections[0]
    section.top_margin = Cm(2.54)
    section.bottom_margin = Cm(2.54)
    section.left_margin = Cm(2.8)
    section.right_margin = Cm(2.8)
    normal = doc.styles["Normal"]
    normal.font.name = "Times New Roman"
    normal.font.size = Pt(10.5)
    normal._element.rPr.rFonts.set(qn("w:eastAsia"), "宋体")


def add_heading(doc: Document, text: str, level: int) -> None:
    p = doc.add_heading(text, level=level)
    for run in p.runs:
        set_run_font(run, east_asia="黑体", size=14 if level == 1 else 12)


def add_para(doc: Document, text: str) -> None:
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.first_line_indent = Pt(21)
    p.paragraph_format.line_spacing = 1.25
    p.paragraph_format.space_after = Pt(4)
    run = p.add_run(text)
    set_run_font(run)


def remove_table_borders(table) -> None:
    tbl_pr = table._tbl.tblPr
    borders = tbl_pr.first_child_found_in("w:tblBorders")
    if borders is None:
        borders = OxmlElement("w:tblBorders")
        tbl_pr.append(borders)
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        element = borders.find(qn("w:" + edge))
        if element is None:
            element = OxmlElement("w:" + edge)
            borders.append(element)
        element.set(qn("w:val"), "nil")


def render_formula_png(latex: str, index: int) -> Path:
    """Render one display equation as a transparent high-resolution PNG."""
    FORMULA_DIR.mkdir(parents=True, exist_ok=True)
    path = FORMULA_DIR / f"eq_{index:02d}.png"
    fig = plt.figure(figsize=(10.5, 0.58), dpi=320)
    fig.patch.set_alpha(0)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.axis("off")
    ax.text(
        0.5,
        0.52,
        f"${latex}$",
        ha="center",
        va="center",
        fontsize=16,
        color="black",
    )
    fig.savefig(path, transparent=True, bbox_inches="tight", pad_inches=0.04)
    plt.close(fig)
    return path


def add_equation(doc: Document, latex: str, width_cm: float = 12.2) -> None:
    add_equation.counter += 1
    image_path = render_formula_png(latex, add_equation.counter)
    table = doc.add_table(rows=1, cols=2)
    remove_table_borders(table)
    left, right = table.cell(0, 0), table.cell(0, 1)
    p = left.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.add_run().add_picture(str(image_path), width=Cm(width_cm))
    pn = right.paragraphs[0]
    pn.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    rn = pn.add_run(f"({add_equation.counter})")
    set_run_font(rn, size=10.5)


add_equation.counter = 0


def add_caption(doc: Document, text: str) -> None:
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(text)
    set_run_font(run, size=9)


def add_table(doc: Document, headers: list[str], rows: list[list[object]], caption: str) -> None:
    add_caption(doc, caption)
    table = doc.add_table(rows=1, cols=len(headers))
    table.style = "Table Grid"
    for i, h in enumerate(headers):
        table.rows[0].cells[i].text = h
    for row in rows:
        cells = table.add_row().cells
        for i, value in enumerate(row):
            cells[i].text = str(value)
    for row in table.rows:
        for cell in row.cells:
            for p in cell.paragraphs:
                p.paragraph_format.space_after = Pt(0)
                for r in p.runs:
                    set_run_font(r, size=9)


def add_picture(doc: Document, path: Path, caption: str) -> None:
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.add_run().add_picture(str(path), width=Cm(14.4))
    add_caption(doc, caption)


def add_algorithm(doc: Document, lines: list[str]) -> None:
    for line in lines:
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Cm(1.0)
        p.paragraph_format.space_after = Pt(1)
        run = p.add_run(line)
        set_run_font(run, east_asia="Consolas", latin="Consolas", size=9.5)


def main() -> None:
    add_equation.counter = 0
    PAPER_DIR.mkdir(parents=True, exist_ok=True)
    FORMULA_DIR.mkdir(parents=True, exist_ok=True)
    rec = pd.read_csv(TABLE_DIR / "q1_v3_recommended_capacity.csv")
    city = rec[rec["scenario"] == "city"].iloc[0]
    long = rec[rec["scenario"] == "long"].iloc[0]

    doc = Document()
    style_doc(doc)

    title = doc.add_paragraph()
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = title.add_run("问题一：基于 GB 36980.1-2025 的纯电动乘用车电池容量合规优化模型")
    set_run_font(run, east_asia="黑体", size=16)

    add_para(doc, "本节依据 GB 36980.1-2025 建立纯电动乘用车电池容量政策合规判定模型，并将容量、包级能量密度、整备质量、电耗限值和轻量化技术纳入统一的非线性耦合框架。在此基础上，分别求解城市通勤与长途出行两类场景下的基础最优容量。")

    add_heading(doc, "1 问题分析", 1)
    add_para(doc, "电池容量增大可以提升续航，但也会增加电池包质量，从而提高整备质量和认证电耗。能量密度提升与轻量化技术能够降低质量惩罚，但其作用必须通过整备质量、电耗限值和成本共同评价。因此，问题一需要先建立法规合规边界，再在合规候选集中进行分场景优化。")

    add_heading(doc, "2 模型假设与符号", 1)
    add_para(doc, "基础整备质量取 1800 kg，基础认证电耗取 12.0 kWh/100 km，基准容量取 60 kWh。题面给出的 5--7 kg/kWh 作为包级单位容量质量系数，由此反推电池包能量密度范围。城市通勤需求取 350 km，长途出行需求取 600 km。")
    add_table(
        doc,
        ["符号", "含义", "单位"],
        [
            ["x", "电池容量", "kWh"],
            ["e_b", "电池包能量密度", "Wh/kg"],
            ["L", "轻量化总减重", "kg"],
            ["CM", "整车整备质量", "kg"],
            ["E_cert", "认证口径电耗", "kWh/100 km"],
            ["E_lim", "法规能耗限值", "kWh/100 km"],
            ["R_s", "场景续航", "km"],
            ["H", "综合裕度得分", "/"],
        ],
        "表 1  主要符号说明",
    )

    add_heading(doc, "3 模型建立", 1)
    add_heading(doc, "3.1 GB 36980.1-2025 合规判定", 2)
    add_para(doc, "普通纯电动乘用车的基础能耗限值是整备质量的分段函数。设修正系数为普通车型情景下的 1，则法规能耗限值和合规裕度定义如下。")
    add_equation(doc, r"ECL(CM)=\begin{cases}10.1,&CM\leq1090\\0.00556(CM-1780)+13.92,&1090<CM\leq2710\\19.1,&CM>2710\end{cases}")
    add_equation(doc, r"E_{\lim}(CM)=\operatorname{round}_{1}\!\left[k_{2}\operatorname{round}_{1}\!\left(k_{1}ECL(CM)\right)\right],\quad k_{1}=k_{2}=1")
    add_equation(doc, r"m_E(x,e_b,L)=E_{\lim}\!\left(CM(x,e_b,L)\right)-E_{\rm cert}(x,e_b,L)")
    add_equation(doc, r"r_E(x,e_b,L)=\frac{m_E(x,e_b,L)}{E_{\lim}\!\left(CM(x,e_b,L)\right)},\qquad q_E=1-r_E")
    add_equation(doc, r"E_{\rm cert}(x,e_b,L)\leq E_{\lim}\!\left(CM(x,e_b,L)\right)")
    add_para(doc, "进一步定义容量侧和质量侧临界裕度，用于刻画候选方案距离法规边界的剩余空间。由于法规限值为分段函数，临界容量和临界整备质量在代码中通过网格扫描求得。")
    add_equation(doc, r"m_E(x_{\rm crit},e_b,L)=0,\qquad m_x=x_{\rm crit}(e_b,L)-x")
    add_equation(doc, r"E_{\lim}(CM_{\rm crit})=E_{\rm cert}(CM_{\rm crit}),\qquad m_{CM}=CM_{\rm crit}-CM")
    add_equation(doc, r"I_{\rm comp}=\begin{cases}1,&m_E\geq0\\0,&m_E<0\end{cases}")

    add_heading(doc, "3.2 容量--能量密度--整备质量--轻量化耦合", 2)
    add_para(doc, "电池包质量由容量和包级能量密度共同决定。容量增加、能量密度提升和轻量化减重共同改变整备质量，整备质量又同时影响认证电耗和法规限值。")
    add_equation(doc, r"m_b(x,e_b)=\frac{1000x}{e_b},\qquad \alpha=\frac{1000}{e_b}")
    add_equation(doc, r"e_b\in\left[\frac{1000}{7},\frac{1000}{5}\right]=[142.86,200]\ {\rm Wh/kg}")
    add_equation(doc, r"L(z)=\sum_i l_i z_i-\sum_{i<j}\kappa_{ij}z_i z_j,\qquad \kappa_{ij}\geq0")
    add_equation(doc, r"L\in\{0,100,150,200\}")
    add_equation(doc, r"CM(x,e_b,L)=CM_b+\frac{1000x}{e_b}-\frac{1000x_b}{e_{b0}}-L")
    add_equation(doc, r"E_{\rm cert}(x,e_b,L)=E_{{\rm cert},b}+\frac{\gamma}{100}\left[CM(x,e_b,L)-CM_b\right]")
    add_equation(doc, r"m_E=E_{\lim}\!\left(CM_b+\frac{1000x}{e_b}-\frac{1000x_b}{e_{b0}}-L\right)-\left\{E_{{\rm cert},b}+\frac{\gamma}{100}\left(\frac{1000x}{e_b}-\frac{1000x_b}{e_{b0}}-L\right)\right\}")

    add_heading(doc, "3.3 综合裕度指标体系", 2)
    add_para(doc, "为体现续航、安全、体验、性能和法规合规的综合权衡，构造五类标准化指标并赋权得到综合裕度 H。安全、体验和性能由于缺少实测数据，采用代理指标表达。")
    add_equation(doc, r"R_0(x,e_b,L)=\frac{100\eta x}{E_{\rm cert}(x,e_b,L)},\qquad r_R=\frac{R_0-R_{0,b}}{R_{0,b}}")
    add_equation(doc, r"W_{\rm ref}=\frac{R_{0,b}E_{{\rm cert},b}}{100},\qquad r_B=\frac{\eta x-W_{\rm ref}}{W_{\rm ref}}")
    add_equation(doc, r"r_X=\frac{x-x_b}{x_b},\qquad p_M=\frac{CM-CM_b}{CM_b},\qquad r_P=-p_M")
    add_equation(doc, r"h_j=\frac{g_j-g_j^{\min}}{g_j^{\max}-g_j^{\min}}\quad({\rm positive}),\qquad h_j=\frac{g_j^{\max}-g_j}{g_j^{\max}-g_j^{\min}}\quad({\rm negative})")
    add_equation(doc, r"H=w_Eh_E+w_Rh_R+w_Sh_S+w_Xh_X+w_Ph_P")
    add_equation(doc, r"w_E=0.30,\quad w_R=0.25,\quad w_S=0.20,\quad w_X=0.15,\quad w_P=0.10")
    add_table(
        doc,
        ["指标", "原始变量", "方向", "含义"],
        [
            ["h_E", "r_E", "越大越好", "法规合规裕度"],
            ["h_R", "r_R", "越大越好", "续航潜力"],
            ["h_S", "r_B", "越大越好", "可用电量安全冗余"],
            ["h_X", "r_X", "越大越好", "体验代理"],
            ["h_P", "p_M", "越小越好", "性能惩罚代理"],
        ],
        "表 2  综合裕度指标体系",
    )

    add_heading(doc, "3.4 分场景多目标优化模型", 2)
    add_para(doc, "设 s∈{city,long}，rho_s 表示场景电耗修正系数。城市和长途场景在续航需求和电耗修正上不同，因此分别建立场景可行集并进行 Pareto 筛选。")
    add_equation(doc, r"E_s(x,e_b,L)=\rho_sE_{\rm cert}(x,e_b,L)")
    add_equation(doc, r"R_s(x,e_b,L)=\frac{100\eta x}{E_s(x,e_b,L)}")
    add_equation(doc, r"\min C_{\rm total}(x,L),\qquad \max R_s(x,e_b,L),\qquad \max H(x,e_b,L)")
    add_equation(doc, r"C_{\rm total}(x,L)=c_bx+c_LL")
    add_equation(doc, r"R_s(x,e_b,L)\geq D_s,\quad x_{\min}\leq x\leq x_{\max},\quad e_{b,\min}\leq e_b\leq e_{b,\max}")
    add_equation(doc, r"E_{\rm cert}(x,e_b,L)\leq E_{\lim}(CM(x,e_b,L)),\qquad L\in\{0,100,150,200\}")

    add_heading(doc, "4 模型求解", 1)
    add_para(doc, "该模型为混合整数非线性多目标规划。由于变量维度较低，采用网格枚举与 Pareto 非支配筛选可以保留多目标权衡关系，并使结果具有可复现性。")
    add_algorithm(
        doc,
        [
            "Step1  枚举 x、e_b、L，计算 CM、E_cert、E_lim、m_E、r_E。",
            "Step2  删除不满足 E_cert <= E_lim 的候选方案，得到合规集 F。",
            "Step3  标准化 r_E、r_R、r_B、r_X、p_M，计算综合裕度 H。",
            "Step4  分别计算 R_city 和 R_long，筛选 R_s >= D_s 的场景可行集。",
            "Step5  以 min C_total、max R_s、max H 进行 Pareto 非支配筛选。",
            "Step6  在 Pareto 集内按 S_s=0.45h_C+0.25h_Rs+0.30H 选代表推荐方案。",
        ],
    )
    add_equation(doc, r"S_s=0.45h_C+0.25h_{R_s}+0.30H,\qquad x_s^\ast=\arg\max S_s")

    add_heading(doc, "5 结果与可视化分析", 1)
    add_table(
        doc,
        ["场景", "容量/kWh", "能量密度/(Wh/kg)", "轻量化/kg", "场景续航/km", "续航裕度/km"],
        [
            ["城市通勤", f"{city['capacity_kwh']:.1f}", f"{city['energy_density_wh_per_kg']:.2f}", f"{city['lightweight_kg']:.0f}", f"{city['scenario_range_km']:.1f}", f"{city['scenario_range_margin_km']:.1f}"],
            ["长途出行", f"{long['capacity_kwh']:.1f}", f"{long['energy_density_wh_per_kg']:.2f}", f"{long['lightweight_kg']:.0f}", f"{long['scenario_range_km']:.1f}", f"{long['scenario_range_margin_km']:.1f}"],
        ],
        "表 3  分场景推荐容量与续航结果",
    )
    add_table(
        doc,
        ["场景", "相对合规裕度", "综合裕度H", "直接成本/元", "整备质量/kg", "认证电耗/(kWh/100 km)"],
        [
            ["城市通勤", f"{city['relative_compliance_margin']:.4f}", f"{city['H']:.4f}", f"{city['total_cost_yuan']:.0f}", f"{city['curb_mass_kg']:.1f}", f"{city['cert_consumption_kwh_100km']:.2f}"],
            ["长途出行", f"{long['relative_compliance_margin']:.4f}", f"{long['H']:.4f}", f"{long['total_cost_yuan']:.0f}", f"{long['curb_mass_kg']:.1f}", f"{long['cert_consumption_kwh_100km']:.2f}"],
        ],
        "表 4  推荐方案合规裕度、综合裕度与成本指标",
    )
    add_para(doc, f"城市通勤推荐容量为 {city['capacity_kwh']:.1f} kWh，对应续航 {city['scenario_range_km']:.1f} km；长途出行推荐容量为 {long['capacity_kwh']:.1f} kWh，对应续航 {long['scenario_range_km']:.1f} km。长途场景需要更高容量和更强轻量化，说明两类场景不宜直接共用同一基础容量建议。")
    add_picture(doc, FIG_DIR / "q1_v3_fig1_gb_compliance_boundary.png", "图 1  GB 36980.1-2025 合规边界与候选方案分布")
    add_picture(doc, FIG_DIR / "q1_v3_fig2_coupling_heatmap.png", "图 2  容量--能量密度--轻量化耦合热力图")
    add_picture(doc, FIG_DIR / "q1_v3_fig3_scenario_pareto.png", "图 3  城市/长途场景 Pareto 权衡")
    add_picture(doc, FIG_DIR / "q1_v3_fig4_recommended_capacity.png", "图 4  推荐容量、续航裕度与合规裕度对比")

    add_heading(doc, "6 小结", 1)
    add_para(doc, "问题一建立了以法规合规为硬约束、以容量--能量密度--整备质量--轻量化为核心耦合关系的分场景容量优化模型。当前参数下，城市通勤基础推荐容量为 44.0 kWh，长途出行基础推荐容量为 87.5 kWh。由于安全、体验和性能指标采用代理变量，后续仍需在敏感性分析中检查 rho_s、gamma、e_b 和权重变化对结果的影响。")

    doc.save(OUTPUT_DOCX)
    print(f"Saved {OUTPUT_DOCX}")
    print(f"Rendered equations: {add_equation.counter}")


if __name__ == "__main__":
    main()
