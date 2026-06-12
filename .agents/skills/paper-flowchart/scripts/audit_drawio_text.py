#!/usr/bin/env python3
"""Validate draw.io XML and audit required or forbidden text labels."""

from __future__ import annotations

import argparse
import sys
import xml.etree.ElementTree as ET
from pathlib import Path


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("drawio", type=Path)
    parser.add_argument("--required", action="append", default=[])
    parser.add_argument("--forbidden", action="append", default=[])
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    text = args.drawio.read_text(encoding="utf-8")
    ET.fromstring(text)

    errors: list[str] = []
    for value in args.required:
        if value not in text:
            errors.append(f"missing required text: {value}")
    for value in args.forbidden:
        if value in text:
            errors.append(f"contains forbidden text: {value}")

    if errors:
        for error in errors:
            print(error)
        return 1

    print(f"valid draw.io: {args.drawio}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
