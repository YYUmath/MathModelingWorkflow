"""Export the final polished Question 1 Word document with structured OMML.

This version does not depend on MathType VBA automation. It converts the same
LaTeX equations used in the MathType source draft into MathML, then into Word
OMML with Office's MML2OMML.XSL. The result is a stable Word-native editable
equation document with built-up fractions, subscripts, superscripts, and sums.
"""

from __future__ import annotations

import importlib.util
from pathlib import Path

from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import parse_xml
from docx.shared import Cm
from latex2mathml.converter import convert as latex_to_mathml
from lxml import etree


PROJECT_ROOT = Path(__file__).resolve().parents[1]
CODE_DIR = PROJECT_ROOT / "05_code"
PAPER_DIR = PROJECT_ROOT / "08_paper"
SOURCE_SCRIPT = CODE_DIR / "export_q1_problem1_mathtype_final_source.py"
OUTPUT_DOCX = PAPER_DIR / "q1_problem1_structured_omml_final.docx"
OFFICE_MML2OMML = Path(r"C:\Program Files\Microsoft Office\root\Office16\MML2OMML.XSL")


def load_source_module():
    spec = importlib.util.spec_from_file_location("q1_problem1_source", SOURCE_SCRIPT)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Cannot load source script: {SOURCE_SCRIPT}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def build_transformer():
    if not OFFICE_MML2OMML.exists():
        raise FileNotFoundError(f"Office MathML transformer not found: {OFFICE_MML2OMML}")
    return etree.XSLT(etree.parse(str(OFFICE_MML2OMML)))


def latex_to_omml_xml(latex: str, transformer) -> str:
    mathml = latex_to_mathml(latex)
    omml = transformer(etree.fromstring(mathml.encode("utf-8")))
    return etree.tostring(omml.getroot(), encoding="unicode")


def main() -> None:
    base = load_source_module()
    transformer = build_transformer()
    failures: list[tuple[int, str, str]] = []

    def add_equation(doc, latex: str) -> None:
        add_equation.counter += 1
        table = doc.add_table(rows=1, cols=1)
        base.remove_table_borders(table)
        table.autofit = False
        table.columns[0].width = Cm(15.6)

        left = table.cell(0, 0)
        paragraph = left.paragraphs[0]
        paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
        paragraph.paragraph_format.space_before = base.Pt(2)
        paragraph.paragraph_format.space_after = base.Pt(2)

        try:
            paragraph._p.append(parse_xml(latex_to_omml_xml(latex, transformer)))
        except Exception as exc:  # Keep the document complete if one formula fails.
            failures.append((add_equation.counter, latex, str(exc)))
            run = paragraph.add_run(latex)
            base.set_run_font(run, east_asia="Cambria Math", latin="Cambria Math", size=10.5)

    add_equation.counter = 0
    base.add_equation = add_equation
    base.add_equation.counter = 0
    base.OUTPUT_DOCX = OUTPUT_DOCX
    base.main()

    print(f"Saved {OUTPUT_DOCX}")
    print(f"Structured OMML equations requested: {add_equation.counter}")
    print(f"Conversion failures: {len(failures)}")
    for idx, latex, message in failures:
        print(f"FAIL {idx}: {latex} :: {message}")


if __name__ == "__main__":
    main()
