"""Export the coupling/lightweight model section with native Word equations."""

from __future__ import annotations

import re
from datetime import date
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import qn
from docx.shared import Cm, Pt
from latex2mathml.converter import convert as latex_to_mathml
from lxml import etree


PROJECT_ROOT = Path(__file__).resolve().parents[1]
PAPER_DIR = PROJECT_ROOT / "08_paper"
AUDIT_DIR = PROJECT_ROOT / "09_audit"
AI_USAGE = PROJECT_ROOT / "10_ai_usage" / "AI工具使用详情.md"
SOURCE_MD = PAPER_DIR / "coupling_lightweight_binary_model_section.md"
OUTPUT_DOCX = PAPER_DIR / "coupling_lightweight_binary_model_section_formula_optimized.docx"
REPORT = AUDIT_DIR / "coupling_lightweight_formula_optimized_report.md"
OFFICE_MML2OMML = Path(r"C:\Program Files\Microsoft Office\root\Office16\MML2OMML.XSL")


def set_run_font(run, east_asia: str = "宋体", latin: str = "Times New Roman", size: float = 10.5, bold: bool = False) -> None:
    run.font.name = latin
    run.font.size = Pt(size)
    run.bold = bold
    run._element.rPr.rFonts.set(qn("w:eastAsia"), east_asia)


def style_doc(doc: Document) -> None:
    section = doc.sections[0]
    section.top_margin = Cm(2.5)
    section.bottom_margin = Cm(2.5)
    section.left_margin = Cm(2.5)
    section.right_margin = Cm(2.5)
    normal = doc.styles["Normal"]
    normal.font.name = "Times New Roman"
    normal.font.size = Pt(10.5)
    normal._element.rPr.rFonts.set(qn("w:eastAsia"), "宋体")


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


def build_transformer():
    if not OFFICE_MML2OMML.exists():
        raise FileNotFoundError(f"Office MathML transformer not found: {OFFICE_MML2OMML}")
    return etree.XSLT(etree.parse(str(OFFICE_MML2OMML)))


def latex_to_omml_xml(latex: str, transformer) -> str:
    latex = normalize_latex(latex)
    mathml = latex_to_mathml(latex)
    omml = transformer(etree.fromstring(mathml.encode("utf-8")))
    return etree.tostring(omml.getroot(), encoding="unicode")


def normalize_latex(latex: str) -> str:
    """Normalize LaTeX constructs that convert poorly to Word OMML."""

    if r"\begin{aligned}" in latex:
        latex = latex.replace(r"\begin{aligned}", r"\left\{\begin{array}{ll}")
        latex = latex.replace(r"\end{aligned}", r"\end{array}\right.")
    return latex


def add_inline_text_with_math(paragraph, text: str, transformer, failures: list[tuple[str, str]]) -> None:
    """Add paragraph text and convert inline \\(...\\) formulas to OMML."""

    parts = re.split(r"(\\\(.*?\\\))", text)
    for part in parts:
        if not part:
            continue
        if part.startswith(r"\(") and part.endswith(r"\)"):
            latex = part[2:-2].strip()
            try:
                paragraph._p.append(parse_xml(latex_to_omml_xml(latex, transformer)))
            except Exception as exc:  # pragma: no cover - fallback for Word compatibility
                failures.append((latex, str(exc)))
                run = paragraph.add_run(latex)
                set_run_font(run, east_asia="Cambria Math", latin="Cambria Math", size=10.5)
        else:
            run = paragraph.add_run(part)
            set_run_font(run, size=10.5)


def add_para(doc: Document, text: str, transformer, failures: list[tuple[str, str]]) -> None:
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.first_line_indent = Pt(21)
    p.paragraph_format.line_spacing = 1.25
    p.paragraph_format.space_after = Pt(4)
    add_inline_text_with_math(p, text, transformer, failures)


def add_heading(doc: Document, text: str, level: int) -> None:
    if level == 0:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_after = Pt(10)
        run = p.add_run(text)
        set_run_font(run, east_asia="黑体", latin="Times New Roman", size=16, bold=True)
        return

    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(10 if level == 1 else 6)
    p.paragraph_format.space_after = Pt(5)
    run = p.add_run(text)
    set_run_font(run, east_asia="黑体", latin="Times New Roman", size=14 if level == 1 else 12, bold=True)


def add_equation(doc: Document, latex: str, transformer, failures: list[tuple[str, str]]) -> None:
    add_equation.counter += 1
    table = doc.add_table(rows=1, cols=2)
    remove_table_borders(table)
    table.autofit = False
    table.columns[0].width = Cm(14.2)
    table.columns[1].width = Cm(1.3)

    p = table.cell(0, 0).paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(2)
    try:
        p._p.append(parse_xml(latex_to_omml_xml(latex, transformer)))
    except Exception as exc:  # pragma: no cover - fallback for Word compatibility
        failures.append((latex, str(exc)))
        run = p.add_run(latex)
        set_run_font(run, east_asia="Cambria Math", latin="Cambria Math", size=10.5)

    pn = table.cell(0, 1).paragraphs[0]
    pn.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    rn = pn.add_run(f"({add_equation.counter})")
    set_run_font(rn, size=10.5)


add_equation.counter = 0


def flush_paragraph(doc: Document, paragraph_lines: list[str], transformer, failures: list[tuple[str, str]]) -> None:
    if not paragraph_lines:
        return
    text = "".join(paragraph_lines).strip()
    if text:
        add_para(doc, text, transformer, failures)
    paragraph_lines.clear()


def export() -> None:
    PAPER_DIR.mkdir(parents=True, exist_ok=True)
    AUDIT_DIR.mkdir(parents=True, exist_ok=True)
    text = SOURCE_MD.read_text(encoding="utf-8")
    transformer = build_transformer()
    failures: list[tuple[str, str]] = []

    doc = Document()
    style_doc(doc)

    in_equation = False
    equation_lines: list[str] = []
    paragraph_lines: list[str] = []

    for raw in text.splitlines():
        line = raw.rstrip()
        stripped = line.strip()

        if stripped == r"\[":
            flush_paragraph(doc, paragraph_lines, transformer, failures)
            in_equation = True
            equation_lines = []
            continue
        if stripped == r"\]":
            in_equation = False
            add_equation(doc, "\n".join(equation_lines).strip(), transformer, failures)
            equation_lines = []
            continue
        if in_equation:
            equation_lines.append(line)
            continue

        if stripped.startswith("# "):
            flush_paragraph(doc, paragraph_lines, transformer, failures)
            add_heading(doc, stripped[2:].strip(), 0)
            continue
        if stripped.startswith("## "):
            flush_paragraph(doc, paragraph_lines, transformer, failures)
            add_heading(doc, stripped[3:].strip(), 1)
            continue
        if not stripped:
            flush_paragraph(doc, paragraph_lines, transformer, failures)
            continue
        paragraph_lines.append(stripped)

    flush_paragraph(doc, paragraph_lines, transformer, failures)
    doc.save(OUTPUT_DOCX)

    REPORT.write_text(
        "\n".join(
            [
                "# 耦合模型小节公式排版优化报告",
                "",
                f"生成日期：{date.today().isoformat()}",
                "",
                f"- 源文件：`{SOURCE_MD.relative_to(PROJECT_ROOT)}`",
                f"- 输出文件：`{OUTPUT_DOCX.relative_to(PROJECT_ROOT)}`",
                f"- 展示公式对象数：{add_equation.counter}",
                f"- 公式转换失败数：{len(failures)}",
                "",
                "优化内容：",
                "",
                "1. 将展示公式转换为 Word 原生 OMML 公式对象。",
                "2. 展示公式采用居中排版，并在右侧加入公式编号。",
                "3. 段落中的行内公式尽量转换为 Word 原生公式对象。",
                "4. 保留原有模型结构和文字内容，不修改模型含义。",
            ]
        ),
        encoding="utf-8",
    )

    AI_USAGE.parent.mkdir(parents=True, exist_ok=True)
    with AI_USAGE.open("a", encoding="utf-8") as f:
        f.write(
            "\n\n## 47. 耦合模型小节 Word 公式排版优化记录\n\n"
            f"记录时间：{date.today().isoformat()}。\n\n"
            "用户要求优化 Word 公式排版。\n\n"
            "AI 实际操作：基于 `coupling_lightweight_binary_model_section.md` 重新导出公式优化版 Word，将展示公式转换为 Word 原生 OMML 公式对象，并加入右侧公式编号；行内公式尽量转换为原生公式对象。\n\n"
            f"输出文件：`{OUTPUT_DOCX.relative_to(PROJECT_ROOT)}`。\n\n"
            "是否影响核心建模结论：未影响。本轮只优化公式排版，没有修改模型、参数、代码求解或结果表。\n"
        )

    print(f"Wrote {OUTPUT_DOCX}")
    print(f"Wrote {REPORT}")
    print(f"Display equations: {add_equation.counter}; failures: {len(failures)}")


if __name__ == "__main__":
    export()
