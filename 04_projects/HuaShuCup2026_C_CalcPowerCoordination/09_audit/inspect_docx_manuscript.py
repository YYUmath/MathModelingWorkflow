from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path

from docx import Document


def main(path_text: str) -> None:
    path = Path(path_text)
    doc = Document(path)
    paragraphs = [p.text.strip() for p in doc.paragraphs if p.text.strip()]
    style_counts = Counter(p.style.name for p in doc.paragraphs)
    headings = [
        {"style": p.style.name, "text": p.text.strip()}
        for p in doc.paragraphs
        if p.text.strip() and (p.style.name.startswith("Heading") or p.style.name.startswith("标题"))
    ]
    table_preview = []
    for index, table in enumerate(doc.tables, start=1):
        rows = [[cell.text.replace("\n", " / ").strip() for cell in row.cells] for row in table.rows]
        table_preview.append({"index": index, "rows": len(rows), "cols": len(rows[0]) if rows else 0, "preview": rows[:2]})
    all_text = "\n".join(paragraphs)
    needles = ["这个帮我", "31.69", "GridPurchase", "GridCharge", "SOC", "AI 工具", "参考文献"]
    findings = {needle: all_text.count(needle) for needle in needles}
    payload = {
        "file": str(path),
        "paragraph_count": len(doc.paragraphs),
        "nonempty_paragraph_count": len(paragraphs),
        "table_count": len(doc.tables),
        "inline_shape_count": len(doc.inline_shapes),
        "section_count": len(doc.sections),
        "style_counts": style_counts.most_common(),
        "headings": headings,
        "table_preview": table_preview,
        "text_findings": findings,
        "first_paragraphs": paragraphs[:25],
    }
    print(json.dumps(payload, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main(sys.argv[1])
