from pathlib import Path
import json
import zipfile

from docx import Document


PROJECT = Path(__file__).resolve().parents[1]
DOCX = PROJECT / "08_paper" / "问题一_机理数学模型与参数影响规律.docx"
OUTPUT = PROJECT / "09_audit" / "q1_word_structural_audit.json"


def main():
    document = Document(DOCX)
    headings = [
        {"style": paragraph.style.name, "text": paragraph.text}
        for paragraph in document.paragraphs
        if paragraph.style.name.startswith("Heading")
    ]
    paragraph_text = "\n".join(paragraph.text for paragraph in document.paragraphs)
    with zipfile.ZipFile(DOCX) as archive:
        names = archive.namelist()
        media = [name for name in names if name.startswith("word/media/")]
        has_document_xml = "word/document.xml" in names
        has_styles_xml = "word/styles.xml" in names
        document_xml = archive.read("word/document.xml").decode("utf-8")

    report = {
        "docx_path": str(DOCX),
        "size_bytes": DOCX.stat().st_size,
        "paragraph_count": len(document.paragraphs),
        "heading_count": len(headings),
        "headings": headings,
        "table_count": len(document.tables),
        "table_dimensions": [
            {"rows": len(table.rows), "columns": len(table.columns)}
            for table in document.tables
        ],
        "inline_shape_count": len(document.inline_shapes),
        "embedded_media": media,
        "has_document_xml": has_document_xml,
        "has_styles_xml": has_styles_xml,
        "contains_placeholder_tokens": any(
            token in paragraph_text for token in ("TODO", "TBD", "[[", "]]")
        ),
        "q1_q2_boundary_statement_present": (
            "问题二可用于数据代理与独立验证，但其拟合结果不能反向定义或证明本问模型"
            in paragraph_text
        ),
        "closed_model_statement_present": "(R*, Δp*, U*) = F(a,b,n; θ)" in paragraph_text,
        "native_word_equation_count": document_xml.count("<m:oMath>"),
        "native_fraction_count": document_xml.count("<m:f>"),
        "visual_render_status": "not_completed_soffice_missing",
    }
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
