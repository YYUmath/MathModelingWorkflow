from __future__ import annotations

import argparse
import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps


def main() -> None:
    parser = argparse.ArgumentParser(description="Create numbered contact sheets for source-page review.")
    parser.add_argument("--image-dir", required=True)
    parser.add_argument("--output-dir", required=True)
    parser.add_argument("--pattern", default="page_*.*")
    parser.add_argument("--columns", type=int, default=4)
    parser.add_argument("--rows", type=int, default=4)
    parser.add_argument("--thumb-width", type=int, default=440)
    args = parser.parse_args()

    image_dir = Path(args.image_dir)
    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    images = sorted(image_dir.glob(args.pattern))
    if not images:
        raise FileNotFoundError(f"No images matched {args.pattern} in {image_dir}")

    per_sheet = args.columns * args.rows
    label_height = 34
    gap = 16
    font = ImageFont.load_default()

    for sheet_index in range(math.ceil(len(images) / per_sheet)):
        batch = images[sheet_index * per_sheet : (sheet_index + 1) * per_sheet]
        prepared: list[tuple[Image.Image, str]] = []
        max_height = 0
        for path in batch:
            with Image.open(path) as source:
                rgb = source.convert("RGB")
                height = max(1, round(args.thumb_width * rgb.height / rgb.width))
                thumb = rgb.resize((args.thumb_width, height), Image.Resampling.LANCZOS)
            max_height = max(max_height, thumb.height)
            prepared.append((thumb, path.stem))

        cell_width = args.thumb_width + gap
        cell_height = max_height + label_height + gap
        canvas = Image.new(
            "RGB",
            (args.columns * cell_width + gap, args.rows * cell_height + gap),
            "white",
        )
        draw = ImageDraw.Draw(canvas)
        for item_index, (thumb, label) in enumerate(prepared):
            row, column = divmod(item_index, args.columns)
            x = gap + column * cell_width
            y = gap + row * cell_height
            framed = ImageOps.expand(thumb, border=2, fill="#777777")
            canvas.paste(framed, (x, y))
            draw.rectangle(
                (x, y + max_height + 2, x + args.thumb_width + 4, y + max_height + label_height),
                fill="#f3f4f6",
            )
            draw.text((x + 8, y + max_height + 10), label, fill="#111111", font=font)

        output = output_dir / f"contact_{sheet_index + 1:02d}.jpg"
        canvas.save(output, quality=88, optimize=True)

    print(f"images={len(images)} sheets={math.ceil(len(images) / per_sheet)} output={output_dir}")


if __name__ == "__main__":
    main()
