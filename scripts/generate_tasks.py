#!/usr/bin/env python3
"""Generate pilot or full ENCODE-Bio-Bench task suite from data/gene_matrix.json."""

from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from encode_bench.generator import generate_benchmark_tasks


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", choices=["pilot", "full"], default="full")
    ap.add_argument("--out", type=Path, default=None)
    args = ap.parse_args()

    matrix = json.loads((ROOT / "data" / "gene_matrix.json").read_text())
    tasks = generate_benchmark_tasks(matrix, mode=args.mode)

    out_path = args.out or (ROOT / "data" / (f"tasks_{args.mode}.jsonl" if args.mode == "pilot" else "tasks.jsonl"))
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with out_path.open("w") as f:
        for t in tasks:
            f.write(json.dumps(t) + "\n")

    counts = Counter(t["track"] for t in tasks)
    print(f"Generated {len(tasks)} tasks ({args.mode}) -> {out_path}")
    for track, n in counts.items():
        print(f"  {track:20s}: {n}")


if __name__ == "__main__":
    main()
