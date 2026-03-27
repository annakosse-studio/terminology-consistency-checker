from __future__ import annotations

import csv
from pathlib import Path
from typing import Dict, List


class TCCFormatError(ValueError):
    pass


def _load_csv_required_columns(path: Path, required_columns: List[str]) -> List[Dict[str, str]]:
    if not path.exists():
        raise FileNotFoundError(f"Input file not found: {path}")

    with path.open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)

        if reader.fieldnames is None:
            raise TCCFormatError(f"CSV has no header row: {path}")

        cols = [c.strip() for c in reader.fieldnames if c is not None]
        colset = {c.lower() for c in cols}

        missing = [col for col in required_columns if col.lower() not in colset]
        if missing:
            raise TCCFormatError(
                f"{path.name} is missing required columns: {', '.join(missing)}"
            )

        rows: List[Dict[str, str]] = []
        for row in reader:
            clean_row = {k: (v if v is not None else "") for k, v in row.items()}
            rows.append(clean_row)

    return rows


def load_translations_csv(path: Path) -> List[Dict[str, str]]:
    """
    Load translation rows.
    Required columns: source, target
    """
    return _load_csv_required_columns(path, ["source", "target"])


def load_glossary_csv(path: Path) -> List[Dict[str, str]]:
    """
    Load glossary rows.
    Required columns: source_term, target_term
    """
    return _load_csv_required_columns(path, ["source_term", "target_term"])