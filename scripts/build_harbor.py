#!/usr/bin/env python3
"""Package ENCODE-Bio-Bench tasks into Valkyrie/Harbor dataset format.

Mirrors ArtKanke/ResearchCommunityBench's harbor/dataset/ layout:
  harbor/dataset/
    dataset.toml
    metric.py
    <task_id>/
      task.toml
      instruction.md
      environment/Dockerfile
      tests/
        answer.json
        grade.py
        test.sh
"""

from __future__ import annotations

import json
import shutil
import stat
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

DOCKERFILE = """FROM python:3.11-slim
WORKDIR /app
RUN mkdir -p /output /logs/verifier
"""

GRADE_PY = '''#!/usr/bin/env python3
"""Standalone Harbor verifier for ENCODE-Bio-Bench tasks."""

import json
import re
import sys
from pathlib import Path


def _normalize_cell(text, valid_choices):
    cleaned = re.sub(r"[`*_\\[\\]()<>\\"':.,;]+", "", text).strip()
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
    hits = [c for c in valid_choices if re.search(rf"\\b{re.escape(c)}\\b", text, re.IGNORECASE)]
    if len(hits) == 1:
        return hits[0]
    return None


def extract_answer(text, valid_choices):
    if not text:
        return None
    matches = re.findall(r"(?im)^\\s*(?:\\*\\*)?ANSWER(?:\\*\\*)?\\s*:\\s*(.+?)\\s*$", text)
    for raw in reversed(matches):
        p = _normalize_cell(raw, valid_choices)
        if p is not None:
            return p
    inline = re.findall(r"(?i)ANSWER\\s*:\\s*([A-Za-z0-9\\-]+)", text)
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

    (out_dir / "reward.txt").write_text(f"{reward:.1f}\\n")
    details = {
        "task_id": key["task_id"],
        "track": key["track"],
        "expected": key["answer"],
        "predicted": predicted,
        "correct": correct,
        "reward": reward,
    }
    (out_dir / "details.json").write_text(json.dumps(details, indent=2) + "\\n")


if __name__ == "__main__":
    main()
'''

TEST_SH = """#!/bin/bash
set -euo pipefail
mkdir -p /logs/verifier
python3 /tests/grade.py /output/response.txt /tests/answer.json /logs/verifier
"""

DATASET_TOML = """[dataset]
name = "encode-bio-bench/main"
description = "Multi-assay ENCODE epigenomic reasoning and data-vs-memory conflict benchmark"
version = "0.1.0"
"""

METRIC_PY = '''"""Dataset-level metric aggregation for Valkyrie."""

def compute_metric(rewards: list[float]) -> float:
    if not rewards:
        return 0.0
    return sum(rewards) / len(rewards)
'''


def main() -> None:
    tasks_path = ROOT / "data" / "tasks.jsonl"
    tasks = [json.loads(ln) for ln in tasks_path.read_text().splitlines() if ln.strip()]

    out_root = ROOT / "harbor" / "dataset"
    if out_root.exists():
        shutil.rmtree(out_root)
    out_root.mkdir(parents=True, exist_ok=True)

    (out_root / "dataset.toml").write_text(DATASET_TOML)
    (out_root / "metric.py").write_text(METRIC_PY)

    for t in tasks:
        tid = t["task_id"]
        tdir = out_root / tid
        (tdir / "environment").mkdir(parents=True, exist_ok=True)
        (tdir / "tests").mkdir(parents=True, exist_ok=True)

        (tdir / "instruction.md").write_text(t["prompt"] + "\n")
        (tdir / "environment" / "Dockerfile").write_text(DOCKERFILE)

        task_toml = f'''artifacts = ["/output"]

[task]
name = "encode-bio-bench/{tid}"
description = "ENCODE multi-assay epigenomic reasoning ({t['track']}, target={t['assay_target']})"
keywords = ["epigenomics", "encode", "biology", "{t['track']}"]

[metadata]
track = "{t['track']}"
assay_target = "{t['assay_target']}"
anonymized = {str(bool(t['anonymized'])).lower()}

[environment]
cpus = 2
memory_mb = 2048
network_mode = "no-network"

[agent]
timeout_sec = 300
network_mode = "allowlist"

[verifier]
timeout_sec = 60
environment_mode = "separate"
network_mode = "no-network"
'''
        (tdir / "task.toml").write_text(task_toml)

        answer_key = {
            "task_id": tid,
            "track": t["track"],
            "assay_target": t["assay_target"],
            "gene": t["gene"],
            "anonymized": t["anonymized"],
            "pair_id": t.get("pair_id"),
            "canonical_cell": t.get("canonical_cell"),
            "answer": t["answer"],
            "valid_choices": t["valid_choices"],
        }
        (tdir / "tests" / "answer.json").write_text(json.dumps(answer_key, indent=2) + "\n")
        (tdir / "tests" / "grade.py").write_text(GRADE_PY)

        test_sh = tdir / "tests" / "test.sh"
        test_sh.write_text(TEST_SH)
        test_sh.chmod(test_sh.stat().st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)

    print(f"Built {len(tasks)} Harbor/Valkyrie tasks in {out_root}")


if __name__ == "__main__":
    main()
