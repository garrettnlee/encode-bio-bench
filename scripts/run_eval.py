#!/usr/bin/env python3
"""Evaluate models from models.txt on ENCODE-Bio-Bench tasks."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from encode_bench.runner import evaluate_model_on_tasks, get_api_key, load_models


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--tasks", type=Path, default=ROOT / "data" / "tasks.jsonl")
    ap.add_argument("--models-file", type=Path, default=ROOT / "models.txt")
    ap.add_argument("--only-models", type=str, default=None, help="Comma-separated model short names")
    ap.add_argument("--out-dir", type=Path, default=ROOT / "results" / "main")
    ap.add_argument("--workers", type=int, default=6)
    args = ap.parse_args()

    tasks = [json.loads(line) for line in args.tasks.read_text().splitlines() if line.strip()]
    models = load_models(args.models_file)
    if args.only_models:
        wanted = {m.strip() for m in args.only_models.split(",")}
        models = [m for m in models if m[0] in wanted]

    api_key = get_api_key()
    args.out_dir.mkdir(parents=True, exist_ok=True)

    for short_name, model_id, base_url in models:
        print(f"\nRunning {short_name} ({model_id}) on {len(tasks)} tasks...")
        res = evaluate_model_on_tasks(short_name, model_id, base_url, tasks, api_key, max_workers=args.workers)
        out_path = args.out_dir / f"{short_name}.verdicts.json"
        out_path.write_text(json.dumps(res, indent=2))

        by_track = {}
        for v in res["verdicts"]:
            by_track.setdefault(v["track"], []).append(v)
        overall = sum(v["correct"] for v in res["verdicts"]) / len(res["verdicts"]) * 100
        print(f"  Overall: {overall:.1f}% ({sum(v['correct'] for v in res['verdicts'])}/{len(res['verdicts'])})")
        for tr, vs in by_track.items():
            acc = sum(v["correct"] for v in vs) / len(vs) * 100
            extra = ""
            if tr == "conflict_swapped":
                mf = sum(v["memory_fallback"] for v in vs)
                extra = f" | memory_fallback={mf}/{len(vs)}"
            print(f"    {tr:18s}: {acc:5.1f}% ({sum(v['correct'] for v in vs)}/{len(vs)}){extra}")


if __name__ == "__main__":
    main()
