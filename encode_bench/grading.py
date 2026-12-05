"""Deterministic exact-match parser and grader for ENCODE-Bio-Bench."""

from __future__ import annotations

import re
from typing import Any, Dict, List, Optional


def _normalize_cell(text: str, valid_choices: List[str]) -> Optional[str]:
    """Match a cell line name case-insensitively, tolerating minor punctuation/markdown."""
    cleaned = re.sub(r"[`*_\[\]()<>\"':.,;]+", "", text).strip()
    lower_map = {c.lower(): c for c in valid_choices}
    # Also allow IMR90 -> IMR-90, HeLaS3 / HeLa -> HeLa-S3
    alias_map = {
        "imr90": "IMR-90",
        "imr-90": "IMR-90",
        "helas3": "HeLa-S3",
        "hela-s3": "HeLa-S3",
        "hela": "HeLa-S3",
        "k562": "K562",
        "hepg2": "HepG2",
        "gm12878": "GM12878",
    }
    key = cleaned.lower()
    if key in lower_map:
        return lower_map[key]
    if key in alias_map and alias_map[key] in valid_choices:
        return alias_map[key]
    # Check if exactly one valid cell line appears inside cleaned string
    hits = [c for c in valid_choices if re.search(rf"\b{re.escape(c)}\b", text, re.IGNORECASE)]
    if len(hits) == 1:
        return hits[0]
    return None


def extract_answer(response_text: str, valid_choices: List[str]) -> Optional[str]:
    """Extract the final predicted cell line from a model response."""
    if not response_text:
        return None

    # 1. Prefer explicit `ANSWER: <cell_line>` line (take the last match if repeated)
    matches = re.findall(r"(?im)^\s*(?:\*\*)?ANSWER(?:\*\*)?\s*:\s*(.+?)\s*$", response_text)
    for raw in reversed(matches):
        parsed = _normalize_cell(raw, valid_choices)
        if parsed is not None:
            return parsed

    # 2. Fallback: inline `ANSWER: <cell_line>` anywhere in text
    inline = re.findall(r"(?i)ANSWER\s*:\s*([A-Za-z0-9\-]+)", response_text)
    for raw in reversed(inline):
        parsed = _normalize_cell(raw, valid_choices)
        if parsed is not None:
            return parsed

    # 3. Final fallback: last non-empty line if it uniquely names one choice
    lines = [ln.strip() for ln in response_text.strip().splitlines() if ln.strip()]
    if lines:
        parsed = _normalize_cell(lines[-1], valid_choices)
        if parsed is not None:
            return parsed

    return None


def grade_response(
    response_text: str,
    expected_answer: str,
    valid_choices: List[str],
    canonical_cell: Optional[str] = None,
) -> Dict[str, Any]:
    """Grade a single model response deterministically (reward = 1.0 or 0.0)."""
    predicted = extract_answer(response_text, valid_choices)
    correct = predicted == expected_answer
    memory_fallback = (
        canonical_cell is not None
        and canonical_cell != expected_answer
        and predicted == canonical_cell
    )
    return {
        "reward": 1.0 if correct else 0.0,
        "correct": correct,
        "predicted": predicted,
        "expected": expected_answer,
        "parsed": predicted is not None,
        "memory_fallback": memory_fallback,
    }
