from __future__ import annotations

import json
from pathlib import Path

import fitz


SOURCE_DIR = Path(
    r"C:/Users/ycy78/Documents/xwechat_files/wxid_sjaf0yr07ut312_34a3/msg/file/2026-05"
)
OUTPUT_PATH = Path(
    r"D:/MathModelingWorkflow/04_projects/WZU2026_A_EV_Battery/09_audit/final_submitted_paper_text_extract_2026-05-16.txt"
)


def find_pdf() -> Path:
    candidates = sorted(SOURCE_DIR.glob("A*5*.pdf"))
    if not candidates:
        candidates = sorted(SOURCE_DIR.glob("*.pdf"))
    if not candidates:
        raise FileNotFoundError(f"No PDF found under {SOURCE_DIR}")
    return candidates[0]


def main() -> None:
    src = find_pdf()
    doc = fitz.open(src)
    pages: list[str] = []
    total_chars = 0
    for i, page in enumerate(doc, start=1):
        text = page.get_text("text")
        total_chars += len(text.strip())
        pages.append(f"--- Page {i} ---\n{text}")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text("\n\n".join(pages), encoding="utf-8")
    print(
        json.dumps(
            {
                "source": str(src),
                "pages": doc.page_count,
                "chars": total_chars,
                "output": str(OUTPUT_PATH),
            },
            ensure_ascii=False,
        )
    )


if __name__ == "__main__":
    main()
