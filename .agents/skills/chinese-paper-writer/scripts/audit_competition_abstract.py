#!/usr/bin/env python3
"""Mechanically audit a Chinese mathematical-modeling competition abstract."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path


QUESTION_NUMBERS = {
    "一": 1,
    "二": 2,
    "三": 3,
    "四": 4,
    "五": 5,
    "六": 6,
    "七": 7,
    "八": 8,
    "九": 9,
    "十": 10,
}

QUESTION_START = re.compile(
    r"^\s*(?:针对|对于)\s*问题\s*([一二三四五六七八九十]+)\s*[，,:：]",
    re.MULTILINE,
)
CONSTRUCTION = re.compile(
    r"建立|构建|构造|定义|引入|设置|推导|扩展|决策变量|目标函数|约束|指标|方程|模型"
)
SOLUTION = re.compile(
    r"求解|计算|模拟|仿真|搜索|迭代|枚举|估计|拟合|训练|检验|验证|筛选|比较|分析"
)
RESULT = re.compile(
    r"结果|得到|求得|获得|表明|显示|确定|形成|方案|数值|利润|误差|精度|排名|规律|结论"
)
CONNECTORS = re.compile(
    r"首先|其次|随后|接着|然后|在此基础上|进一步|最后|结果表明|结果显示"
)
INTERNAL_AUDIT = re.compile(r"待核验|未复现|claim-evidence map|论文报告")
STRONG_CLAIMS = re.compile(r"效果良好|模型合理|显著提升|稳健性较强|普遍适用|必然")


def compact_length(text: str) -> int:
    return len(re.sub(r"\s+", "", text))


def extract_section(text: str, start_heading: str | None, end_heading: str | None) -> str:
    if start_heading:
        if start_heading not in text:
            raise ValueError(f"start heading not found: {start_heading}")
        text = text.split(start_heading, 1)[1]
    if end_heading:
        if end_heading not in text:
            raise ValueError(f"end heading not found: {end_heading}")
        text = text.split(end_heading, 1)[0]
    return text.strip()


def chinese_number_to_int(value: str) -> int | None:
    if value in QUESTION_NUMBERS:
        return QUESTION_NUMBERS[value]
    if value.startswith("十") and len(value) == 2 and value[1] in QUESTION_NUMBERS:
        return 10 + QUESTION_NUMBERS[value[1]]
    return None


def split_question_sections(text: str) -> tuple[str, list[tuple[int | None, str]], str]:
    matches = list(QUESTION_START.finditer(text))
    if not matches:
        return text, [], ""

    opening = text[: matches[0].start()].strip()
    questions: list[tuple[int | None, str]] = []
    for index, match in enumerate(matches):
        end = matches[index + 1].start() if index + 1 < len(matches) else len(text)
        questions.append((chinese_number_to_int(match.group(1)), text[match.start() : end].strip()))

    last_number, last_text = questions[-1]
    keyword_match = re.search(r"(?m)^\s*关键(?:词|字)\s*[：:]", last_text)
    suffix = ""
    if keyword_match:
        suffix = last_text[keyword_match.start() :].strip()
        questions[-1] = (last_number, last_text[: keyword_match.start()].strip())
    return opening, questions, suffix


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path, help="Markdown or text file containing the abstract")
    parser.add_argument("--questions", type=int, help="Expected number of top-level questions")
    parser.add_argument("--start-heading", help="Literal heading/text after which the audit section starts")
    parser.add_argument("--end-heading", help="Literal heading/text before which the audit section ends")
    args = parser.parse_args()

    try:
        text = args.path.read_text(encoding="utf-8")
        text = extract_section(text, args.start_heading, args.end_heading)
    except (OSError, UnicodeError, ValueError) as exc:
        print(f"FAIL: {exc}")
        return 2

    opening, questions, suffix = split_question_sections(text)
    hard_failures: list[str] = []
    warnings: list[str] = []
    has_keywords = bool(re.search(r"关键(?:词|字)\s*[：:]", suffix or text))

    if not questions:
        hard_failures.append("No top-level question paragraph starts with '针对/对于问题X，'.")
    if compact_length(opening) < 20:
        hard_failures.append("The overall opening is missing or too short.")
    if not has_keywords:
        hard_failures.append("Keywords are missing.")

    found_numbers = [number for number, _ in questions]
    if any(number is None for number in found_numbers):
        hard_failures.append("At least one question number could not be parsed.")
    if len(found_numbers) != len(set(found_numbers)):
        hard_failures.append(f"Duplicate top-level question markers found: {found_numbers}.")
    if args.questions is not None:
        expected = list(range(1, args.questions + 1))
        if found_numbers != expected:
            hard_failures.append(
                f"Expected top-level questions {expected}, but found {found_numbers}."
            )

    if questions and compact_length(opening) > max(compact_length(p) for _, p in questions):
        warnings.append("The opening is longer than every question paragraph.")

    for number, paragraph in questions:
        label = f"Question {number if number is not None else '?'}"
        length = compact_length(paragraph)
        if length < 100:
            warnings.append(f"{label}: paragraph is short ({length} compact characters).")
        if length > 700:
            warnings.append(f"{label}: paragraph is long ({length} compact characters).")
        if not CONSTRUCTION.search(paragraph):
            warnings.append(f"{label}: no clear model-construction signal.")
        if not SOLUTION.search(paragraph):
            warnings.append(f"{label}: no clear solving/calculation/verification signal.")
        if not RESULT.search(paragraph):
            warnings.append(f"{label}: no clear principal-result signal.")
        connector_count = len(CONNECTORS.findall(paragraph))
        if connector_count < 2:
            warnings.append(f"{label}: weak reasoning progression ({connector_count} connectors).")

    for match in INTERNAL_AUDIT.finditer(text):
        hard_failures.append(f"Internal audit wording appears in formal abstract: {match.group(0)}.")
    for match in STRONG_CLAIMS.finditer(text):
        warnings.append(f"Potential unsupported strong claim: {match.group(0)}.")

    status = "PASS" if not hard_failures else "FAIL"
    print(f"{status}: {args.path}")
    print(
        f"opening_chars={compact_length(opening)} "
        f"questions={len(questions)} "
        f"keywords={'yes' if has_keywords else 'no'}"
    )
    for number, paragraph in questions:
        print(
            f"question={number} chars={compact_length(paragraph)} "
            f"construction={'yes' if CONSTRUCTION.search(paragraph) else 'no'} "
            f"solution={'yes' if SOLUTION.search(paragraph) else 'no'} "
            f"result={'yes' if RESULT.search(paragraph) else 'no'} "
            f"connectors={len(CONNECTORS.findall(paragraph))}"
        )
    for finding in hard_failures:
        print(f"ERROR: {finding}")
    for finding in warnings:
        print(f"WARN: {finding}")
    return 1 if hard_failures else 0


if __name__ == "__main__":
    sys.exit(main())
