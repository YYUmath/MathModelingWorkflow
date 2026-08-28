#!/usr/bin/env python3
"""Audit a versioned question-level delivery package.

The audit is intentionally structural. It verifies that required artifact
roles exist, paths stay inside the package, files/directories are present, and
release states have a non-placeholder human acceptance record. It does not
replace render, compile, mathematical, or human review.
"""

from __future__ import annotations

import argparse
import json
import tempfile
from pathlib import Path


REQUIRED_ROLES = {
    "docx",
    "tex",
    "pdf",
    "figures",
    "tables",
    "core_code",
    "key_results",
    "audit",
    "parity_record",
    "human_acceptance",
}

RELEASE_STATES = {"human_accepted", "frozen_baseline"}
PLACEHOLDERS = ("REPLACE_", "TODO", "TBD")


def _inside(package: Path, candidate: Path) -> bool:
    try:
        candidate.relative_to(package)
        return True
    except ValueError:
        return False


def audit_manifest(manifest_path: Path, allow_pending: bool = False) -> list[str]:
    errors: list[str] = []
    manifest_path = manifest_path.resolve()
    package = manifest_path.parent.resolve()

    try:
        data = json.loads(manifest_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        return [f"cannot read manifest: {exc}"]

    for key in ("schema_version", "project", "question", "version", "baseline_status", "artifacts"):
        if key not in data:
            errors.append(f"missing manifest key: {key}")

    artifacts = data.get("artifacts")
    if not isinstance(artifacts, list):
        return errors + ["artifacts must be a list"]

    roles: dict[str, dict] = {}
    for index, item in enumerate(artifacts):
        if not isinstance(item, dict):
            errors.append(f"artifact {index} must be an object")
            continue
        role = item.get("role")
        rel = item.get("path")
        if not role or not rel:
            errors.append(f"artifact {index} requires role and path")
            continue
        if role in roles:
            errors.append(f"duplicate artifact role: {role}")
        roles[role] = item

        target = (package / rel).resolve()
        if not _inside(package, target):
            errors.append(f"artifact escapes package: {role} -> {rel}")
        elif not target.exists():
            errors.append(f"artifact missing: {role} -> {rel}")

    for role in sorted(REQUIRED_ROLES - set(roles)):
        errors.append(f"required artifact role missing: {role}")

    status = data.get("baseline_status")
    if status in RELEASE_STATES and not allow_pending:
        acceptance = roles.get("human_acceptance")
        if acceptance:
            acceptance_path = (package / acceptance["path"]).resolve()
            if acceptance_path.is_file():
                text = acceptance_path.read_text(encoding="utf-8", errors="replace")
                if not text.strip() or any(token in text for token in PLACEHOLDERS):
                    errors.append("release state has an empty or placeholder human acceptance record")

    return errors


def self_test() -> int:
    # Some managed Windows environments expose a system temp directory that is
    # readable but not writable. Keep the self-test inside the current writable
    # workspace and let TemporaryDirectory remove it automatically.
    with tempfile.TemporaryDirectory(
        prefix=".audit_question_delivery_", dir=Path.cwd()
    ) as tmp:
        package = Path(tmp)
        paths = {
            "docx": "02_paper/q1.docx",
            "tex": "02_paper/q1.tex",
            "pdf": "02_paper/q1.pdf",
            "figures": "03_figures",
            "tables": "04_tables",
            "core_code": "05_core_code",
            "key_results": "06_key_results",
            "audit": "07_audit",
            "parity_record": "07_audit/semantic_parity.md",
            "human_acceptance": "00_manifest/human_acceptance.md",
        }
        for role, rel in paths.items():
            target = package / rel
            if role in {"figures", "tables", "core_code", "key_results", "audit"}:
                target.mkdir(parents=True, exist_ok=True)
            else:
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_text("accepted\n", encoding="utf-8")
        manifest = {
            "schema_version": 1,
            "project": "self_test",
            "question": "Q1",
            "version": "v1",
            "baseline_status": "human_accepted",
            "artifacts": [{"role": role, "path": rel} for role, rel in paths.items()],
        }
        manifest_path = package / "question_delivery_manifest.json"
        manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
        errors = audit_manifest(manifest_path)
        if errors:
            print("SELF TEST FAILED")
            for error in errors:
                print(f"- {error}")
            return 1
        (package / paths["pdf"]).unlink()
        negative_errors = audit_manifest(manifest_path)
        if not any("artifact missing: pdf" in error for error in negative_errors):
            print("SELF TEST FAILED")
            print("- missing PDF was not detected")
            return 1
        print("SELF TEST PASSED")
        return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", nargs="?", type=Path)
    parser.add_argument("--allow-pending", action="store_true")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()

    if args.self_test:
        return self_test()
    if args.manifest is None:
        parser.error("manifest is required unless --self-test is used")

    errors = audit_manifest(args.manifest, allow_pending=args.allow_pending)
    if errors:
        print("QUESTION DELIVERY AUDIT FAILED")
        for error in errors:
            print(f"- {error}")
        return 1
    print("QUESTION DELIVERY AUDIT PASSED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
