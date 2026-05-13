"""OCR paper_A.pdf for style-reference extraction.

This script is intentionally project-local so it can be run inside the existing
`paddleocr-local` conda environment without passing multiline code to
`conda run`.
"""

from __future__ import annotations

import argparse
from pathlib import Path

import fitz
from paddleocr import PaddleOCR


PDF_PATH = Path(r"D:\MathModelingWorkflow\00_raw_papers\CUMCM\2025_A\excellent_papers\paper_A.pdf")
OUT_DIR = Path(r"D:\MathModelingWorkflow\04_projects\WZU2026_A_EV_Battery\09_audit\paper_A_style_reference")
IMG_DIR = OUT_DIR / "ocr_pages"


def render_page(doc: fitz.Document, index: int) -> Path:
    IMG_DIR.mkdir(parents=True, exist_ok=True)
    path = IMG_DIR / f"page_{index + 1:03d}.png"
    if not path.exists():
        pix = doc[index].get_pixmap(matrix=fitz.Matrix(2, 2), alpha=False)
        pix.save(path)
    return path


def flatten_result(result) -> list[str]:
    lines: list[str] = []
    if not result:
        return lines
    if isinstance(result, list) and result and isinstance(result[0], dict):
        for page_result in result:
            texts = page_result.get("rec_texts") or page_result.get("texts") or []
            for text in texts:
                text = str(text).strip()
                if text:
                    lines.append(text)
        return lines
    for block in result:
        if not block:
            continue
        for item in block:
            try:
                text = item[1][0]
            except Exception:
                continue
            text = str(text).strip()
            if text:
                lines.append(text)
    return lines


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--pages", type=str, default="1", help="Page range, e.g. 1 or 1-8 or all")
    parser.add_argument("--sample", action="store_true")
    args = parser.parse_args()

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    doc = fitz.open(PDF_PATH)
    if args.pages == "all":
        indices = list(range(doc.page_count))
    elif "-" in args.pages:
        start, end = [int(x) for x in args.pages.split("-", 1)]
        indices = list(range(start - 1, min(end, doc.page_count)))
    else:
        indices = [int(args.pages) - 1]

    ocr = PaddleOCR(use_textline_orientation=True, lang="ch")
    full_parts: list[str] = []
    for idx in indices:
        image = render_page(doc, idx)
        result = ocr.predict(str(image))
        lines = flatten_result(result)
        text = "\n".join(lines)
        (OUT_DIR / f"page_{idx + 1:03d}.txt").write_text(text, encoding="utf-8")
        full_parts.append(f"\n\n===== PAGE {idx + 1} =====\n{text}")
        print(f"PAGE {idx + 1}: {len(lines)} lines")
        if args.sample:
            print(text[:2000])

    if args.pages == "all" or len(indices) > 1:
        suffix = args.pages.replace("-", "_")
        (OUT_DIR / f"paper_A_ocr_{suffix}.txt").write_text("".join(full_parts), encoding="utf-8")


if __name__ == "__main__":
    main()
