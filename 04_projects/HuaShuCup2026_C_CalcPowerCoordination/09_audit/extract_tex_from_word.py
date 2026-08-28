from __future__ import annotations

import sys
from pathlib import Path

from docx import Document


def main(source_text: str, output_text: str) -> None:
    source = Path(source_text)
    output = Path(output_text)
    document = Document(source)
    lines = [paragraph.text.rstrip() for paragraph in document.paragraphs]
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Extracted {len(lines)} lines to {output}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
