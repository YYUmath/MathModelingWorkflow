from __future__ import annotations

import argparse
import json
from pathlib import Path


def flatten_ocr(result: object) -> list[str]:
    texts: list[str] = []
    if result is None:
        return texts
    if isinstance(result, dict):
        for key in ("rec_texts", "texts"):
            value = result.get(key)
            if isinstance(value, list):
                texts.extend(str(x) for x in value if str(x).strip())
        for value in result.values():
            texts.extend(flatten_ocr(value))
    elif isinstance(result, (list, tuple)):
        if len(result) == 2 and isinstance(result[1], (list, tuple)) and result[1]:
            maybe_text = result[1][0]
            if isinstance(maybe_text, str):
                texts.append(maybe_text)
        for item in result:
            texts.extend(flatten_ocr(item))
    return texts


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--image-dir", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--pattern", default="page_*.*")
    parser.add_argument("--limit", type=int)
    args = parser.parse_args()

    from paddleocr import PaddleOCR

    image_dir = Path(args.image_dir)
    images = sorted(image_dir.glob(args.pattern))
    if args.limit is not None:
        images = images[: args.limit]

    ocr = PaddleOCR(use_angle_cls=True, lang="ch")
    page_texts: list[str] = []
    for i, image in enumerate(images, start=1):
        try:
            result = ocr.ocr(str(image), cls=True)
        except TypeError:
            result = ocr.ocr(str(image))
        cleaned: list[str] = []
        for text in flatten_ocr(result):
            text = text.strip()
            if text and (not cleaned or cleaned[-1] != text):
                cleaned.append(text)
        page_texts.append(f"--- Page {i} ({image.name}) ---\n" + "\n".join(cleaned))

    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text("\n\n".join(page_texts), encoding="utf-8")
    print(
        json.dumps(
            {
                "image_dir": str(image_dir),
                "output": str(output),
                "ocr_pages": len(images),
            },
            ensure_ascii=True,
        )
    )


if __name__ == "__main__":
    main()
