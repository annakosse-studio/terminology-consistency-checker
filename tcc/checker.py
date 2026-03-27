from __future__ import annotations

import re
from typing import Dict, List, Any


def _normalize(text: str) -> str:
    """
    Simple MVP normalization:
    - strip spaces
    - lowercase
    - collapse internal whitespace
    """
    return " ".join(text.strip().lower().split())


def _contains_term(text: str, term: str) -> bool:
    """
    Match whole words/phrases using word boundaries.
    This avoids false positives like 'file' matching 'profile'.
    """
    pattern = r"\b" + re.escape(term) + r"\b"
    return re.search(pattern, text, flags=re.IGNORECASE) is not None


def check_terminology(
    translations: List[Dict[str, str]],
    glossary: List[Dict[str, str]],
) -> Dict[str, Any]:
    """
    MVP rule:
    If source_term appears in source, then target_term should appear in target.
    Matching is case-insensitive whole-word / phrase matching.
    """
    findings = []

    if not translations or not glossary:
        return {
            "issues_count": 0,
            "items": [],
        }

    trans_first = translations[0]
    trans_source_col = next(k for k in trans_first if k.lower() == "source")
    trans_target_col = next(k for k in trans_first if k.lower() == "target")

    gloss_first = glossary[0]
    gloss_source_col = next(k for k in gloss_first if k.lower() == "source_term")
    gloss_target_col = next(k for k in gloss_first if k.lower() == "target_term")

    for row_index, row in enumerate(translations, start=1):
        source_raw = row.get(trans_source_col, "")
        target_raw = row.get(trans_target_col, "")

        source_norm = _normalize(source_raw)
        target_norm = _normalize(target_raw)

        for term_row in glossary:
            source_term_raw = term_row.get(gloss_source_col, "")
            target_term_raw = term_row.get(gloss_target_col, "")

            source_term_norm = _normalize(source_term_raw)
            target_term_norm = _normalize(target_term_raw)

            if not source_term_norm or not target_term_norm:
                continue

            source_term_found = _contains_term(source_norm, source_term_norm)
            target_term_found = _contains_term(target_norm, target_term_norm)

            if source_term_found and not target_term_found:
                findings.append(
                    {
                        "row_index": row_index,
                        "source": source_raw,
                        "target": target_raw,
                        "source_term": source_term_raw,
                        "expected_target_term": target_term_raw,
                    }
                )

    return {
        "issues_count": len(findings),
        "items": findings,
    }