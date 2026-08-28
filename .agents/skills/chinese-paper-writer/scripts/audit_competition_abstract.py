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
DATA_CONDITION = re.compile(
    r"缺失|错漏|异常|稀疏|小样本|不平衡|重复观测|分组|批次|个体|时间顺序|"
    r"时序|季节|周期|突变|删失|测量误差|数据泄漏|外推"
)
DATA_OBJECT = re.compile(
    r"关系|映射|风险函数|潜在风险|特征体系|代理模型|回归|分类|聚类|预测|"
    r"统计模型|概率模型|时间序列|面板|混合效应|生存分析"
)
VALIDATION = re.compile(
    r"训练集|验证集|测试集|留出|交叉验证|分组验证|时间滚动|外部验证|"
    r"同一划分|同一口径|基准|对照|残差|敏感性|稳健性|置信区间|预测区间"
)
METRIC_OR_UNCERTAINTY = re.compile(
    r"MAE|RMSE|MAPE|R\^?2|AUC|F1|召回率|精确率|准确率|误差|偏差|"
    r"区间|置信|不确定性|分位数|标准差|方差|范围|边界"
, re.IGNORECASE)
DECISION_USE = re.compile(
    r"决策|判定|建议|方案|阈值|风险|排序|筛查|预警|优化|评价器|约束|"
    r"下游|后续|适用|边界|提供依据|用于问题|支撑问题"
)
GENERIC_MODEL_COMPARISON = re.compile(
    r"(?:比较|对比)(?:了)?(?:多种|多个|若干)(?:模型|算法).{0,12}(?:最优|最佳|效果最好)"
)
OPENING_BASIS = re.compile(
    r"为(?:解决|研究|确定|构建|刻画)|基于|依据|考虑|针对|在.{0,18}基础上|以.{0,18}为"
)
CONCLUSION_FIRST = re.compile(
    r"^(?:最终|结果(?:表明|显示)?|得到|求得|确定|模型(?:准确率|精度)|准确率|误差)"
)
TEAM_CONNECTOR_STAGES = (
    ("首先", re.compile(r"首先")),
    ("其次", re.compile(r"其次")),
    ("再次/在此基础上", re.compile(r"再次|在此基础上")),
    ("最后", re.compile(r"最后")),
)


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


def question_body(paragraph: str) -> str:
    return QUESTION_START.sub("", paragraph, count=1).lstrip()


def first_sentence(paragraph: str) -> str:
    body = question_body(paragraph)
    return re.split(r"[。；;!?！？]", body, maxsplit=1)[0].strip()


def team_connector_findings(paragraph: str) -> list[str]:
    findings: list[str] = []
    positions: list[int] = []
    missing: list[str] = []
    for label, pattern in TEAM_CONNECTOR_STAGES:
        match = pattern.search(paragraph)
        if match:
            positions.append(match.start())
        else:
            missing.append(label)
    if missing:
        findings.append("missing preferred progression stage(s): " + ", ".join(missing))
    if positions != sorted(positions):
        findings.append("preferred progression connectors are not in logical order")
    return findings


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path, help="Markdown or text file containing the abstract")
    parser.add_argument("--questions", type=int, help="Expected number of top-level questions")
    parser.add_argument("--start-heading", help="Literal heading/text after which the audit section starts")
    parser.add_argument("--end-heading", help="Literal heading/text before which the audit section ends")
    parser.add_argument(
        "--profile",
        choices=("general", "data"),
        default="general",
        help="Apply additional question-type writing checks.",
    )
    parser.add_argument(
        "--data-questions",
        help="Comma-separated top-level question numbers checked by the data profile; defaults to all.",
    )
    parser.add_argument(
        "--style-profile",
        choices=("general", "team-progressive"),
        default="general",
        help="Apply an optional team surface-style audit in addition to content checks.",
    )
    args = parser.parse_args()

    data_questions: set[int] | None = None
    if args.data_questions:
        try:
            data_questions = {int(value.strip()) for value in args.data_questions.split(",")}
        except ValueError:
            print("FAIL: --data-questions must be a comma-separated list of integers.")
            return 2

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
        if args.style_profile == "team-progressive":
            opening_sentence = first_sentence(paragraph)
            if CONCLUSION_FIRST.search(opening_sentence) and not OPENING_BASIS.search(
                opening_sentence
            ):
                warnings.append(
                    f"{label}: conclusion-first opening under team-progressive style; "
                    "establish the task, basis, inherited result, or mathematical object first."
                )
            for finding in team_connector_findings(paragraph):
                warnings.append(f"{label}: {finding}.")
        apply_data_profile = args.profile == "data" and (
            data_questions is None or number in data_questions
        )
        if apply_data_profile:
            if not DATA_CONDITION.search(paragraph):
                warnings.append(
                    f"{label}: data profile does not expose a material data condition "
                    "(group/time/missingness/sample/measurement structure)."
                )
            if not DATA_OBJECT.search(paragraph):
                warnings.append(
                    f"{label}: data profile does not name the problem-specific relation, "
                    "mapping, risk, feature, prediction, or classification object."
                )
            if not VALIDATION.search(paragraph):
                warnings.append(
                    f"{label}: data profile lacks a validation unit/split, baseline, "
                    "residual, sensitivity, or interval check."
                )
            if not METRIC_OR_UNCERTAINTY.search(paragraph):
                warnings.append(
                    f"{label}: data profile lacks a primary metric, uncertainty, or "
                    "applicability range."
                )
            if not DECISION_USE.search(paragraph):
                warnings.append(
                    f"{label}: data result has no explicit decision, boundary, or "
                    "downstream use."
                )
            if GENERIC_MODEL_COMPARISON.search(paragraph):
                warnings.append(
                    f"{label}: generic multi-model selection claim; state the common "
                    "split/metric and the actual advantage."
                )

    for match in INTERNAL_AUDIT.finditer(text):
        hard_failures.append(f"Internal audit wording appears in formal abstract: {match.group(0)}.")
    for match in STRONG_CLAIMS.finditer(text):
        warnings.append(f"Potential unsupported strong claim: {match.group(0)}.")

    status = "PASS" if not hard_failures else "FAIL"
    print(f"{status}: {args.path}")
    print(
        f"opening_chars={compact_length(opening)} "
        f"questions={len(questions)} "
        f"keywords={'yes' if has_keywords else 'no'} "
        f"profile={args.profile} style_profile={args.style_profile}"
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
