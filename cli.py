#!/usr/bin/env python3
from __future__ import annotations

import argparse
from pathlib import Path

from tcc.loader import load_translations_csv, load_glossary_csv
from tcc.checker import check_terminology
from tcc.report import render_text_report, write_text, write_findings_csv


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="tcc",
        description="Terminology Consistency Checker (MVP)",
    )
    p.add_argument("--translations", required=True)
    p.add_argument("--glossary", required=True)
    p.add_argument("--out", default="report.txt")
    p.add_argument("--csv-out", default="findings.csv")
    return p


def main() -> int:
    args = build_parser().parse_args()

    translations_path = Path(args.translations)
    glossary_path = Path(args.glossary)
    out_path = Path(args.out)
    csv_out_path = Path(args.csv_out)

    translations = load_translations_csv(translations_path)
    glossary = load_glossary_csv(glossary_path)

    findings = check_terminology(translations, glossary)

    report_text = render_text_report(
        findings,
        translations_path=translations_path,
        glossary_path=glossary_path,
    )

    write_text(out_path, report_text)
    write_findings_csv(csv_out_path, findings)

    print(f"✅ Text report written to: {out_path.resolve()}")
    print(f"✅ CSV findings written to: {csv_out_path.resolve()}")
    print(f"Issues found: {findings['issues_count']}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())