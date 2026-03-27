from __future__ import annotations

import csv
from pathlib import Path
from typing import Dict, Any


def render_text_report(
    findings: Dict[str, Any],
    *,
    translations_path: Path,
    glossary_path: Path,
) -> str:
    lines = []
    lines.append("Terminology Consistency Checker (TCC) — Report")
    lines.append("=" * 56)
    lines.append(f"Translations file: {translations_path}")
    lines.append(f"Glossary file: {glossary_path}")
    lines.append(f"Issues found: {findings.get('issues_count', 0)}")
    lines.append("")

    for i, item in enumerate(findings.get("items", []), start=1):
        lines.append(f"{i}. Row {item['row_index']}")
        lines.append(f"   Source: {item['source']}")
        lines.append(f"   Target: {item['target']}")
        lines.append(f"   Matched glossary source term: {item['source_term']}")
        lines.append(f"   Expected approved target term: {item['expected_target_term']}")
        lines.append("")

    if findings.get("issues_count", 0) == 0:
        lines.append("No terminology issues detected.")

    return "\n".join(lines)


def write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def write_findings_csv(path: Path, findings: Dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)

    with path.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(
            [
                "row_index",
                "source",
                "target",
                "source_term",
                "expected_target_term",
            ]
        )

        for item in findings.get("items", []):
            writer.writerow(
                [
                    item["row_index"],
                    item["source"],
                    item["target"],
                    item["source_term"],
                    item["expected_target_term"],
                ]
            )