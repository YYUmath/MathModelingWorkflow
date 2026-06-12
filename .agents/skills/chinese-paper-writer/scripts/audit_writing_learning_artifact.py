#!/usr/bin/env python3
"""Mechanically audit artifacts used by the complete writing learning loop."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path


REQUIRED_HEADINGS = {
    "section-blueprint": [
        "Metadata",
        "Section Job And Reader Question",
        "Strategy Retrieval",
        "Paragraph Role Plan",
        "Evidence And Figure Table Plan",
        "Transition And Boundary Plan",
        "Reverse Outline And Review",
    ],
    "writing-anatomy": [
        "Source And Confidence",
        "Paper-Level Argument Map",
        "Section Role Table",
        "Paragraph Role Map",
        "Sentence-Group Moves",
        "Figure And Table Placement",
        "Weak Or Risky Expressions",
        "Candidate Writing Strategy Cards",
    ],
    "strategy-card": [
        "Strategy Definition",
        "Trigger And Input Evidence",
        "Reusable Move Sequence",
        "Applicable And Unsuitable Conditions",
        "Evidence And Maturity",
        "Blind-Imitation Risk",
        "Validation Record",
    ],
    "comparative-review": [
        "Review Target",
        "Relevant Excellent-Paper Strategies",
        "Structure Comparison",
        "Language And Sentence-Group Comparison",
        "Evidence And Boundary Review",
        "Revision Decision",
    ],
    "source-eligibility": [
        "Source Identity",
        "Verification",
        "Language Source Role",
        "Eligibility Decision",
        "Risk Notes",
    ],
    "blind-language-review": [
        "Review Target",
        "Fact And Evidence Packet",
        "Anonymous Drafts",
        "Score Table",
        "Hard-Fail Review",
        "Decision And Human Review",
    ],
}

REQUIRED_TABLE_COLUMNS = {
    "section-blueprint": [
        "Paragraph",
        "Role",
        "Controlling Claim",
        "Evidence",
        "Transition",
    ],
    "writing-anatomy": ["Section", "Rhetorical Job", "Evidence", "Transferability"],
    "strategy-card": [],
    "comparative-review": ["Dimension", "Current Draft", "Reference Strategy", "Revision"],
    "source-eligibility": [],
    "blind-language-review": ["Dimension", "Draft A", "Draft B", "Finding"],
}

LANGUAGE_SOURCE_ROLES = {
    "positive_language_benchmark",
    "structure_only_reference",
    "negative_language_case",
    "evidence_chain_case",
    "excluded",
}

LANGUAGE_SCORE_DIMENSIONS = [
    "Task And Claim Clarity",
    "Sentence-Group Progression",
    "Model And Formula Explanation",
    "Evidence Interpretation",
    "Concision And Information Density",
    "Terminology And Academic Register",
    "Boundary And Overclaim Control",
    "Competition-Style Naturalness",
]

FORBIDDEN_COPY_INSTRUCTIONS = re.compile(
    r"copy (?:the )?excellent paper|imitate exact wording|replace the numbers|"
    r"复制优秀论文|照搬原句|替换数值|仿写原句",
    re.IGNORECASE,
)


def headings(text: str) -> set[str]:
    return {
        match.group(1).strip()
        for match in re.finditer(r"(?m)^#{1,6}\s+(.+?)\s*$", text)
    }


def field_value(text: str, name: str) -> str | None:
    match = re.search(rf"(?im)^\s*[-|]?\s*{re.escape(name)}\s*[:|]\s*(.+?)\s*$", text)
    return match.group(1).strip() if match else None


def parse_evidence_count(value: str | None) -> int | None:
    if value is None:
        return None
    match = re.search(r"\d+", value)
    return int(match.group(0)) if match else None


def normalized(value: str | None) -> str:
    return value.strip().lower() if value else ""


def parse_score_rows(text: str) -> dict[str, tuple[int, int]]:
    rows: dict[str, tuple[int, int]] = {}
    for line in text.splitlines():
        match = re.match(
            r"^\|\s*([^|]+?)\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|",
            line,
        )
        if match:
            rows[match.group(1).strip()] = (int(match.group(2)), int(match.group(3)))
    return rows


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path)
    parser.add_argument(
        "--artifact-type",
        required=True,
        choices=sorted(REQUIRED_HEADINGS),
    )
    args = parser.parse_args()

    try:
        text = args.path.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as exc:
        print(f"FAIL: {exc}")
        return 2

    errors: list[str] = []
    warnings: list[str] = []
    found_headings = headings(text)

    for required in REQUIRED_HEADINGS[args.artifact_type]:
        if required not in found_headings:
            errors.append(f"Missing required heading: {required}")

    for column in REQUIRED_TABLE_COLUMNS[args.artifact_type]:
        if not re.search(rf"(?im)\|\s*{re.escape(column)}\s*\|", text):
            errors.append(f"Missing required table column: {column}")

    for match in FORBIDDEN_COPY_INSTRUCTIONS.finditer(text):
        errors.append(f"Forbidden copy-oriented instruction: {match.group(0)}")

    if args.artifact_type == "strategy-card":
        maturity = field_value(text, "Maturity")
        evidence_count = parse_evidence_count(field_value(text, "Evidence Count"))
        positive_language_evidence_count = parse_evidence_count(
            field_value(text, "Positive Language Evidence Count")
        )
        source_eligibility_audit = normalized(
            field_value(text, "Source Eligibility Audit Status")
        )
        pressure_test = field_value(text, "Pressure Test Status")
        source_cases = field_value(text, "Source Cases")

        if maturity is None:
            errors.append("Missing Maturity field.")
        if evidence_count is None:
            errors.append("Missing numeric Evidence Count field.")
        if source_cases is None:
            errors.append("Missing Source Cases field.")

        if maturity and maturity.lower() in {"stable", "stable_reference"}:
            if evidence_count is None or evidence_count < 3:
                errors.append("Stable strategy requires Evidence Count >= 3.")
            if pressure_test is None or pressure_test.lower() not in {
                "pass",
                "passed",
            }:
                errors.append("Stable strategy requires Pressure Test Status: pass.")
            if (
                positive_language_evidence_count is None
                or positive_language_evidence_count < 3
            ):
                errors.append(
                    "Stable strategy requires Positive Language Evidence Count >= 3."
                )
            if source_eligibility_audit not in {"pass", "passed"}:
                errors.append(
                    "Stable strategy requires Source Eligibility Audit Status: pass."
                )

    if args.artifact_type == "source-eligibility":
        source_type = normalized(field_value(text, "Source Type"))
        project_source = normalized(field_value(text, "Project Or Practice Source"))
        source_verification = normalized(
            field_value(text, "Source Verification Status")
        )
        image_verification = normalized(field_value(text, "Passage Image Verification"))
        language_screening = normalized(field_value(text, "Language Quality Screening"))
        source_role = normalized(field_value(text, "Language Source Role"))
        positive_allowed = normalized(field_value(text, "Positive Evidence Allowed"))

        required_fields = {
            "Source Type": source_type,
            "Project Or Practice Source": project_source,
            "Source Verification Status": source_verification,
            "Passage Image Verification": image_verification,
            "Language Quality Screening": language_screening,
            "Language Source Role": source_role,
            "Positive Evidence Allowed": positive_allowed,
        }
        for name, value in required_fields.items():
            if not value:
                errors.append(f"Missing {name} field.")

        if source_role and source_role not in LANGUAGE_SOURCE_ROLES:
            errors.append(f"Unknown Language Source Role: {source_role}")

        if positive_allowed in {"yes", "true"}:
            if source_role != "positive_language_benchmark":
                errors.append(
                    "Positive evidence requires role positive_language_benchmark."
                )
            if source_type != "official excellent paper":
                errors.append(
                    "Positive language evidence requires Source Type: official excellent paper."
                )
            if project_source not in {"no", "false"}:
                errors.append(
                    "Project or practice papers cannot be positive language evidence."
                )
            for name, status in {
                "Source Verification Status": source_verification,
                "Passage Image Verification": image_verification,
                "Language Quality Screening": language_screening,
            }.items():
                if status not in {"pass", "passed"}:
                    errors.append(f"Positive language evidence requires {name}: pass.")

    if args.artifact_type == "blind-language-review":
        enhanced_draft = field_value(text, "Enhanced Draft")
        baseline_total = parse_evidence_count(field_value(text, "Baseline Total"))
        enhanced_total = parse_evidence_count(field_value(text, "Enhanced Total"))
        score_delta = parse_evidence_count(field_value(text, "Score Delta"))
        evidence_boundary_score = parse_evidence_count(
            field_value(text, "Evidence Boundary Score")
        )
        hard_fail_status = normalized(field_value(text, "Hard Fail Status"))
        release_decision = normalized(field_value(text, "Release Decision"))
        human_review = normalized(field_value(text, "Human Review Status"))
        score_rows = parse_score_rows(text)

        for name, value in {
            "Enhanced Draft": enhanced_draft,
            "Baseline Total": baseline_total,
            "Enhanced Total": enhanced_total,
            "Score Delta": score_delta,
            "Evidence Boundary Score": evidence_boundary_score,
            "Hard Fail Status": hard_fail_status,
            "Release Decision": release_decision,
            "Human Review Status": human_review,
        }.items():
            if value is None or value == "":
                errors.append(f"Missing {name} field.")

        for dimension in LANGUAGE_SCORE_DIMENSIONS:
            if dimension not in score_rows:
                errors.append(f"Missing language score dimension: {dimension}")

        if release_decision in {"pass", "passed"}:
            if hard_fail_status not in {"pass", "passed"}:
                errors.append("Release pass requires Hard Fail Status: pass.")
            if enhanced_total is None or enhanced_total < 26:
                errors.append("Release pass requires Enhanced Total >= 26.")
            if score_delta is None or score_delta < 4:
                errors.append("Release pass requires Score Delta >= 4.")
            if evidence_boundary_score is None or evidence_boundary_score < 3:
                errors.append("Release pass requires Evidence Boundary Score >= 3.")
            if human_review not in {"accepted", "pass", "passed", "approved"}:
                errors.append("Release pass requires accepted human review.")

            enhanced_index = {"draft a": 0, "draft b": 1}.get(
                normalized(enhanced_draft)
            )
            if enhanced_index is None:
                errors.append("Enhanced Draft must be Draft A or Draft B.")
            else:
                for dimension, scores in score_rows.items():
                    if dimension in LANGUAGE_SCORE_DIMENSIONS and scores[enhanced_index] < 2:
                        errors.append(
                            f"Release pass requires enhanced score >= 2: {dimension}"
                        )

    if re.search(r"(?im)\b(?:TBD|TODO|fill in later|implement later)\b", text):
        warnings.append("Placeholder language remains in the artifact.")

    status = "PASS" if not errors else "FAIL"
    print(f"{status}: {args.path} artifact_type={args.artifact_type}")
    print(f"headings={len(found_headings)} errors={len(errors)} warnings={len(warnings)}")
    for finding in errors:
        print(f"ERROR: {finding}")
    for finding in warnings:
        print(f"WARN: {finding}")
    print("NOTE: This audit checks completeness and guardrails, not actual prose quality.")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
