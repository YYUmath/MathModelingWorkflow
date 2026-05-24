from __future__ import annotations

import argparse
from pathlib import Path

import fitz


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()

    input_path = Path(args.input)
    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    doc = fitz.open(input_path)
    chunks: list[str] = []
    for page_index, page in enumerate(doc, start=1):
        text = page.get_text("text")
        chunks.append(f"--- Page {page_index} ---\n{text}")
    output_path.write_text("\n\n".join(chunks), encoding="utf-8")
    print(
        f"extracted pages={doc.page_count} chars={sum(len(c) for c in chunks)} "
        f"output={output_path}"
    )


if __name__ == "__main__":
    main()
