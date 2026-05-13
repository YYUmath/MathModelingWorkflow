"""Generate a Q1 Word draft whose equations are ready for MathType conversion.

This script reuses the current Q1 paper-generation content from
export_q1_v3_word_mathtype_style.py, but replaces bitmap equation rendering with
plain TeX strings. The companion PowerShell script then asks the installed
MathType Word add-in to convert each TeX equation into an editable MathType OLE
object.
"""

from __future__ import annotations

import importlib.util
from pathlib import Path

from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Cm


PROJECT_ROOT = Path(__file__).resolve().parents[1]
CODE_DIR = PROJECT_ROOT / "05_code"
PAPER_DIR = PROJECT_ROOT / "08_paper"
SOURCE_SCRIPT = CODE_DIR / "export_q1_v3_word_mathtype_style.py"
TEX_DOCX = PAPER_DIR / "q1_v3_problem1_paper_level_mathtype_tex_source.docx"


def load_source_module():
    """Load the existing paper-generation script as a reusable module."""
    spec = importlib.util.spec_from_file_location("q1_mathtype_style_source", SOURCE_SCRIPT)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Cannot load source script: {SOURCE_SCRIPT}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def main() -> None:
    base = load_source_module()

    def add_equation(doc, latex: str, width_cm: float = 12.2) -> None:
        """Insert one TeX equation placeholder with right-side numbering."""
        add_equation.counter += 1
        table = doc.add_table(rows=1, cols=2)
        base.remove_table_borders(table)
        left, right = table.cell(0, 0), table.cell(0, 1)

        paragraph = left.paragraphs[0]
        paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
        paragraph.paragraph_format.space_before = base.Pt(2)
        paragraph.paragraph_format.space_after = base.Pt(2)
        run = paragraph.add_run(f"${latex}$")
        base.set_run_font(run, east_asia="Times New Roman", latin="Times New Roman", size=10.5)

        number = right.paragraphs[0]
        number.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        number.paragraph_format.space_before = base.Pt(2)
        number.paragraph_format.space_after = base.Pt(2)
        run_number = number.add_run(f"({add_equation.counter})")
        base.set_run_font(run_number, east_asia="Times New Roman", latin="Times New Roman", size=10.5)

    add_equation.counter = 0

    # Monkey-patch only the equation writer and output path; all paper text,
    # tables, figures, and result values still come from the latest source script.
    base.add_equation = add_equation
    base.add_equation.counter = 0
    base.OUTPUT_DOCX = TEX_DOCX
    PAPER_DIR.mkdir(parents=True, exist_ok=True)
    base.main()
    print(f"Saved TeX source docx: {TEX_DOCX}")
    print(f"TeX equations prepared: {add_equation.counter}")


if __name__ == "__main__":
    main()
