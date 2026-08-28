#!/usr/bin/env python3
"""Flag internal workflow/engineering jargon in formal competition-paper prose."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path


DEFAULT_TERMS = (
    "工作流",
    "后端",
    "接口合同",
    "主选择合同",
    "交付包",
    "冻结基线",
    "当前最优基线",
    "允许进入下一问",
    "论文待审",
    "人工接受",
    "压力检验",
    "风险传递",
    "工件清单",
    "artifact manifest",
    "frozen baseline",
    "current-best baseline",
    "delivery package",
    "human-accepted",
    "paper-ready",
    "interface contract",
)


def extract_section(text: str, start: str | None, end: str | None) -> str:
    if start:
        if start not in text:
            raise ValueError(f"start heading not found: {start}")
        text = text.split(start, 1)[1]
    if end:
        if end not in text:
            raise ValueError(f"end heading not found: {end}")
        text = text.split(end, 1)[0]
    return text


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path)
    parser.add_argument("--start-heading")
    parser.add_argument("--end-heading")
    parser.add_argument(
        "--allow-term",
        action="append",
        default=[],
        help="Allow an otherwise flagged term when it is a genuine domain term.",
    )
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Return a non-zero status when any disallowed term is found.",
    )
    args = parser.parse_args()

    try:
        text = args.path.read_text(encoding="utf-8")
        text = extract_section(text, args.start_heading, args.end_heading)
    except (OSError, UnicodeError, ValueError) as exc:
        print(f"FAIL: {exc}")
        return 2

    allowed = {term.casefold() for term in args.allow_term}
    findings: list[tuple[str, int]] = []
    for term in DEFAULT_TERMS:
        if term.casefold() in allowed:
            continue
        pattern = re.compile(re.escape(term), re.IGNORECASE)
        count = len(pattern.findall(text))
        if count:
            findings.append((term, count))

    status = "FAIL" if findings and args.strict else "PASS"
    print(f"{status}: {args.path}")
    print(f"flagged_terms={sum(count for _, count in findings)} strict={'yes' if args.strict else 'no'}")
    for term, count in findings:
        print(f"WARN: internal/process term '{term}' occurs {count} time(s).")
    if findings:
        print(
            "NOTE: replace process jargon with natural modeling language, or use "
            "--allow-term only when the term has genuine domain meaning."
        )
    return 1 if findings and args.strict else 0


if __name__ == "__main__":
    sys.exit(main())
