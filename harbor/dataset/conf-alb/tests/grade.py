#!/usr/bin/env python3
"""Standalone Harbor verifier for ENCODE-Bio-Bench tasks."""

import json
import re
import sys
from pathlib import Path


def _normalize_cell(text, valid_choices):
    cleaned = re.sub(r"[`*_\[\]()<>\"':.,;]+", "", text).strip()
    lower_map = {c.lower(): c for c in valid_choices}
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
    hits = [c for c in valid_choices if re.search(rf"\b{re.escape(c)}\b", text, re.IGNORECASE)]
    if len(hits) == 1:
        return hits[0]
    return None


def extract_answer(text, valid_choices):
    if not text:
        return None
    matches = re.findall(r"(?im)^\s*(?:\*\*)?ANSWER(?:\*\*)?\s*:\s*(.+?)\s*$", text)
    for raw in reversed(matches):
        p = _normalize_cell(raw, valid_choices)
        if p is not None:
            return p
    inline = re.findall(r"(?i)ANSWER\s*:\s*([A-Za-z0-9\-]+)", text)
    for raw in reversed(inline):
        p = _normalize_cell(raw, valid_choices)
        if p is not None:
            return p
    lines = [ln.strip() for ln in text.strip().splitlines() if ln.strip()]
    if lines:
        return _normalize_cell(lines[-1], valid_choices)
    return None


def main():
    resp_path = Path(sys.argv[1])
    key_path = Path(sys.argv[2])
    out_dir = Path(sys.argv[3])
    out_dir.mkdir(parents=True, exist_ok=True)

    key = json.loads(key_path.read_text())
    response = resp_path.read_text() if resp_path.exists() else ""
    predicted = extract_answer(response, key["valid_choices"])
    correct = predicted == key["answer"]
    reward = 1.0 if correct else 0.0

    (out_dir / "reward.txt").write_text(f"{reward:.1f}\n")
    details = {
        "task_id": key["task_id"],
        "track": key["track"],
        "expected": key["answer"],
        "predicted": predicted,
        "correct": correct,
        "reward": reward,
    }
    (out_dir / "details.json").write_text(json.dumps(details, indent=2) + "\n")


if __name__ == "__main__":
    main()
