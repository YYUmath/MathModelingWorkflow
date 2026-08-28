from __future__ import annotations

import importlib.util
import re
from pathlib import Path

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.shared import Cm, Inches, Pt


PROJECT = Path(__file__).resolve().parents[1]
SOURCE = PROJECT / "08_paper" / "q2_surrogate_model_paper_ready_v3.tex"
OUTPUT = PROJECT / "11_question_deliverables" / "Q2" / "v3" / "问题二_论文正文与建模算法补充说明_v3.docx"
FIGURE_DIR = PROJECT / "06_figures"
Q1_BUILDER = PROJECT / "05_code" / "build_q1_word.py"


def load_q1_helpers():
    spec = importlib.util.spec_from_file_location("q1_word_helpers", Q1_BUILDER)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


q1 = load_q1_helpers()


def clear_paragraph(paragraph):
    for child in list(paragraph._p):
        paragraph._p.remove(child)


def clean_inline(text: str, reference_map: dict[str, str]) -> str:
    text = text.replace("~", " ").replace("--", "—")
    text = text.replace(r"\NRMSE", "NRMSE").replace(r"\RMSE", "RMSE").replace(r"\MAE", "MAE")
    text = text.replace(r"\times", "×").replace(r"\in", "∈")
    text = text.replace(r"\mu", "μ").replace(r"\phi", "φ")
    text = text.replace(r"\gamma", "γ").replace(r"\lambda", "λ")
    text = re.sub(r"\\mathbb\s*\{?R\}?", "R", text)
    text = re.sub(r"\^\{([^{}]+)\}", r"^(\1)", text)
    text = re.sub(r"_\{([^{}]+)\}", r"_\1", text)
    text = re.sub(r"\\(?:eq)?ref\{([^}]+)\}", lambda m: reference_map.get(m.group(1), "相应编号"), text)
    text = re.sub(r"图\s*图(\d+)", r"图\1", text)
    text = re.sub(r"表\s*表(\d+)", r"表\1", text)
    text = re.sub(r"式\s*式（(\d+)）", r"式（\1）", text)
    text = re.sub(r"\\(?:textbf|bm|widehat|mathrm|operatorname)\{([^{}]*)\}", r"\1", text)
    text = re.sub(r"\\(?:left|right)", "", text)
    text = text.replace(r"\%", "%").replace(r"\,", " ").replace(r"\;", " ")
    text = text.replace("$", "")
    text = re.sub(r"\\[A-Za-z]+", "", text)
    text = text.replace("{", "").replace("}", "")
    return re.sub(r"\s+", " ", text).strip()


def normalize_math_latex(latex: str) -> str:
    return (
        latex.replace(r"\NRMSE", r"\mathrm{NRMSE}")
        .replace(r"\RMSE", r"\mathrm{RMSE}")
        .replace(r"\MAE", r"\mathrm{MAE}")
        .replace(r"\bm", r"\mathbf")
    )


def append_inline_content(paragraph, raw_text: str, reference_map: dict[str, str]):
    for segment in re.split(r"(\$[^$]+\$)", raw_text):
        if not segment:
            continue
        if segment.startswith("$") and segment.endswith("$"):
            latex = normalize_math_latex(segment[1:-1])
            try:
                mathml = q1.latex_to_mathml(latex)
                omml = q1.OMML_TRANSFORM(q1.etree.fromstring(mathml.encode("utf-8")))
                paragraph._p.append(q1.etree.fromstring(q1.etree.tostring(omml)))
                continue
            except Exception:
                segment = segment[1:-1]
        text = clean_inline(segment, reference_map)
        if text:
            run = paragraph.add_run(text)
            q1.set_run_font(run)


def add_rich_text(doc, raw_text: str, reference_map: dict[str, str]):
    paragraph = doc.add_paragraph()
    paragraph.paragraph_format.first_line_indent = Cm(0.74)
    paragraph.paragraph_format.line_spacing = 1.45
    paragraph.paragraph_format.space_after = Pt(5)
    paragraph.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    append_inline_content(paragraph, raw_text, reference_map)
    return paragraph


def make_reference_map(source: str) -> dict[str, str]:
    mapping: dict[str, str] = {}
    for index, label in enumerate(re.findall(r"\\label\{(fig:[^}]+)\}", source), start=1):
        mapping[label] = f"图{index}"
    for index, label in enumerate(re.findall(r"\\label\{(tab:[^}]+)\}", source), start=1):
        mapping[label] = f"表{index}"
    for index, label in enumerate(re.findall(r"\\label\{(eq:[^}]+)\}", source), start=1):
        mapping[label] = f"式（{index}）"
    return mapping


def add_figure(doc, block: str, figure_index: int, reference_map: dict[str, str]):
    image_match = re.search(r"\\includegraphics(?:\[[^]]*\])?\{([^}]+)\}", block)
    caption_match = re.search(r"\\caption\{([^}]+)\}", block, re.S)
    if not image_match:
        return
    image_path = FIGURE_DIR / Path(image_match.group(1)).name
    if not image_path.exists():
        q1.add_text(doc, f"[图像文件缺失：{image_path.name}]")
        return
    paragraph = doc.add_paragraph()
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    paragraph.paragraph_format.keep_with_next = True
    figure_width = 6.05
    if image_path.name == "q2_spearman_correlation_heatmap_cn.png":
        figure_width = 4.55
    elif image_path.name == "q2_prediction_hierarchy_cn.png":
        figure_width = 5.25
    paragraph.add_run().add_picture(str(image_path), width=Inches(figure_width))
    shape = doc.inline_shapes[-1]
    shape._inline.docPr.set("title", f"问题二图{figure_index}")
    caption = clean_inline(caption_match.group(1), reference_map) if caption_match else image_path.stem
    shape._inline.docPr.set("descr", caption)
    q1.add_caption(doc, f"图{figure_index} {caption}")


def add_table_block(doc, block: str, table_index: int, reference_map: dict[str, str]):
    caption_match = re.search(r"\\caption\{([^}]+)\}", block, re.S)
    tabular_match = re.search(r"\\begin\{tabular\}\{[^}]+\}(.*?)\\end\{tabular\}", block, re.S)
    if not tabular_match:
        return
    body = re.sub(r"\\(?:toprule|midrule|bottomrule|small)", "", tabular_match.group(1))
    raw_rows = re.split(r"\\\\", body)
    rows = []
    for raw in raw_rows:
        raw = raw.strip()
        if not raw or "&" not in raw:
            continue
        rows.append([clean_inline(cell, reference_map) for cell in raw.split("&")])
    if not rows:
        return
    caption = clean_inline(caption_match.group(1), reference_map) if caption_match else "结果表"
    q1.add_caption(doc, f"表{table_index} {caption}")
    doc.paragraphs[-1].paragraph_format.keep_with_next = True
    headers, data_rows = rows[0], rows[1:]
    total_cm = 15.6
    widths = [Cm(total_cm / len(headers)) for _ in headers]
    table = q1.add_table(doc, headers, data_rows, widths)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    for row_index, row in enumerate(table.rows):
        if row_index == len(table.rows) - 1:
            continue
        for cell in row.cells:
            for paragraph in cell.paragraphs:
                paragraph.paragraph_format.keep_with_next = True


def add_equation(doc, latex: str):
    latex = re.sub(r"\\label\{[^}]+\}", "", latex)
    latex = latex.replace(r"\begin{aligned}", "").replace(r"\end{aligned}", "")
    latex = latex.replace(r"\begin{gathered}", "").replace(r"\end{gathered}", "")
    latex = normalize_math_latex(latex.strip())
    try:
        q1.add_native_formula(doc, latex)
    except Exception:
        readable = re.sub(r"\\\\", "\n", latex)
        q1.add_formula(doc, [readable])


def build():
    source = SOURCE.read_text(encoding="utf-8")
    source = source.split(r"\begin{document}", 1)[1].split(r"\end{document}", 1)[0]
    reference_map = make_reference_map(source)

    doc = Document()
    q1.configure_styles(doc)
    section = doc.sections[0]
    header = section.header.paragraphs[0]
    clear_paragraph(header)
    header.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    run = header.add_run("APMCM 2026 B题｜问题二")
    q1.set_run_font(run, size=8.5, color="666666")

    title = doc.add_paragraph()
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    title.paragraph_format.space_after = Pt(3)
    run = title.add_run("问题二：结构参数与性能指标关系的建立与检验")
    q1.set_run_font(run, name=q1.HEAD_FONT, size=20, bold=True, color=q1.BLUE)

    subtitle = doc.add_paragraph()
    subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
    subtitle.paragraph_format.space_after = Pt(12)
    run = subtitle.add_run("论文正文审阅稿｜附建模依据与算法实现说明")
    q1.set_run_font(run, size=10.5, color="555555")

    note = doc.add_table(rows=1, cols=1)
    note.alignment = WD_TABLE_ALIGNMENT.CENTER
    note.autofit = False
    cell = note.cell(0, 0)
    cell.width = Cm(15.5)
    q1.set_cell_shading(cell, q1.LIGHT_GRAY)
    q1.set_cell_margins(cell, 140, 180, 140, 180)
    paragraph = cell.paragraphs[0]
    paragraph.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    run = paragraph.add_run(
        "阅读说明：前半部分按最终论文正文逻辑编排；补充说明用于正文完善、程序核查和结果复现。"
        "代理模型仅在附件给定结构域内使用，无针肋样本为外部基线，奇数排数需额外验证。"
    )
    q1.set_run_font(run, size=9.5, bold=True, color="7A5A00")

    lines = source.splitlines()
    paragraph_buffer: list[str] = []
    figure_index = 0
    table_index = 0

    def flush_paragraph():
        if paragraph_buffer:
            text = " ".join(paragraph_buffer)
            paragraph_buffer.clear()
            if text:
                add_rich_text(doc, text, reference_map)

    i = 0
    while i < len(lines):
        stripped = lines[i].strip()
        if not stripped:
            flush_paragraph()
            i += 1
            continue
        if stripped.startswith((r"\maketitle", r"\vspace")):
            i += 1
            continue
        heading = re.match(r"\\(section|subsection|subsubsection)\{(.+)\}", stripped)
        if heading:
            flush_paragraph()
            level = {"section": 1, "subsection": 2, "subsubsection": 3}[heading.group(1)]
            q1.add_heading(doc, clean_inline(heading.group(2), reference_map), level)
            i += 1
            continue
        if stripped.startswith(r"\begin{figure}"):
            flush_paragraph()
            block = [lines[i]]
            while i + 1 < len(lines) and r"\end{figure}" not in lines[i]:
                i += 1
                block.append(lines[i])
            figure_index += 1
            add_figure(doc, "\n".join(block), figure_index, reference_map)
            i += 1
            continue
        if stripped.startswith(r"\begin{table}"):
            flush_paragraph()
            block = [lines[i]]
            while i + 1 < len(lines) and r"\end{table}" not in lines[i]:
                i += 1
                block.append(lines[i])
            table_index += 1
            add_table_block(doc, "\n".join(block), table_index, reference_map)
            i += 1
            continue
        if stripped.startswith(r"\begin{equation}"):
            flush_paragraph()
            block = []
            i += 1
            while i < len(lines) and not lines[i].strip().startswith(r"\end{equation}"):
                block.append(lines[i])
                i += 1
            add_equation(doc, "\n".join(block))
            i += 1
            continue
        if stripped == r"\[":
            flush_paragraph()
            block = []
            i += 1
            while i < len(lines) and lines[i].strip() != r"\]":
                block.append(lines[i])
                i += 1
            add_equation(doc, "\n".join(block))
            i += 1
            continue
        if stripped.startswith(r"\begin{enumerate}"):
            flush_paragraph()
            i += 1
            number = 1
            while i < len(lines) and not lines[i].strip().startswith(r"\end{enumerate}"):
                item = lines[i].strip()
                if item.startswith(r"\item"):
                    paragraph = doc.add_paragraph()
                    paragraph.paragraph_format.left_indent = Cm(0.74)
                    paragraph.paragraph_format.first_line_indent = Cm(-0.45)
                    paragraph.paragraph_format.line_spacing = 1.35
                    paragraph.paragraph_format.space_after = Pt(4)
                    run = paragraph.add_run(f"（{number}）")
                    q1.set_run_font(run)
                    append_inline_content(paragraph, item[5:], reference_map)
                    number += 1
                i += 1
            i += 1
            continue
        if stripped.startswith((r"\label", r"\centering", r"\small")):
            i += 1
            continue
        paragraph_buffer.append(stripped)
        i += 1

    flush_paragraph()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    doc.save(OUTPUT)
    print(OUTPUT)


if __name__ == "__main__":
    build()
