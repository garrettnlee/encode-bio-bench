#!/usr/bin/env python3
"""Aggregate model verdicts into results/summary.json and site/data/results.json.

Also computes deterministic biological reference baselines (naive single-mark H3K4me3,
naive H3K27ac, and uniform random chance) so LLM scores can be contextualized cleanly.
"""

from __future__ import annotations

import json
import re
from collections import defaultdict
from pathlib import Path
from typing import Any, Dict, List

ROOT = Path(__file__).resolve().parent.parent

TRACK_ORDER = [
    "conflict_control",
    "conflict_swapped",
    "hard_rna",
    "hard_wgbs",
    "hard_polr2a",
]

TRACK_LABELS = {
    "conflict_control": "Control (Named RNA-seq)",
    "conflict_swapped": "Conflict (Swapped RNA-seq)",
    "hard_rna": "Hard Anonymized RNA-seq",
    "hard_wgbs": "Hard Anonymized WGBS",
    "hard_polr2a": "Hard Anonymized POLR2A",
}

DISPLAY_NAMES = {
    "deepseek-v4.1-flash": "DeepSeek V4.1 Flash",
    "glm-5.3-flash": "GLM 5.3 Flash",
    "kimi-k3.1-pro": "Kimi K3.1 Pro",
    "qwen3.8-2.4t": "Qwen 3.8 2.4T",
}


def compute_baselines(tasks: List[Dict[str, Any]], matrix: Dict[str, Any]) -> Dict[str, Any]:
    """Compute random chance and naive raw-mark baselines on the exact same task set."""
    genes = matrix["genes"]
    rand_by_track: Dict[str, List[float]] = defaultdict(list)
    k4_by_track: Dict[str, List[float]] = defaultdict(list)
    k27_by_track: Dict[str, List[float]] = defaultdict(list)
    picks: Dict[str, Dict[str, str]] = {}

    for t in tasks:
        tr = t["track"]
        choices = t["valid_choices"]
        rand_by_track[tr].append(1.0 / len(choices))

        g = genes[t["gene"]]
        sigs = dict(g["signals"])
        if tr == "conflict_swapped":
            s_from = t["metadata"]["swapped_from"]
            s_to = t["metadata"]["swapped_to"]
            sigs[s_from], sigs[s_to] = sigs[s_to], sigs[s_from]

        k4_pick = max(choices, key=lambda c: sigs[c]["H3K4me3"] or 0.0)
        k27_pick = max(choices, key=lambda c: sigs[c]["H3K27ac"] or 0.0)
        picks[t["task_id"]] = {"naive_h3k4me3": k4_pick, "naive_h3k27ac": k27_pick}
        k4_by_track[tr].append(1.0 if k4_pick == t["answer"] else 0.0)
        k27_by_track[tr].append(1.0 if k27_pick == t["answer"] else 0.0)

    def summarize(by_track: Dict[str, List[float]], name: str) -> Dict[str, Any]:
        all_vals = [x for vs in by_track.values() for x in vs]
        tracks = {tr: round(sum(by_track[tr]) / len(by_track[tr]) * 100, 1) for tr in TRACK_ORDER if by_track[tr]}
        hard_vals = by_track["hard_rna"] + by_track["hard_wgbs"] + by_track["hard_polr2a"]
        return {
            "name": name,
            "overall": round(sum(all_vals) / len(all_vals) * 100, 1),
            "hard_avg": round(sum(hard_vals) / len(hard_vals) * 100, 1),
            "tracks": tracks,
        }

    return {
        "picks": picks,
        "random": summarize(rand_by_track, "Random Chance"),
        "naive_h3k4me3": summarize(k4_by_track, "Naive Max Raw H3K4me3"),
        "naive_h3k27ac": summarize(k27_by_track, "Naive Max Raw H3K27ac"),
    }


HELD_OUT = {
    "RNA-seq": ("RNA_TPM", "RNA-seq, TPM", "highest"),
    "WGBS": ("WGBS_pct", "WGBS, promoter CpG methylation %", "lowest"),
    "POLR2A ChIP-seq": ("POLR2A", "POLR2A ChIP-seq, fold change", "highest"),
}

_CELL_RE = re.compile(r"^(-?[\d.]+) \(p(\d+)\)$")


def parse_prompt_table(prompt: str) -> Dict[str, Any]:
    """Recover the chromatin table shown to the model so the site can draw it."""
    rows = [ln for ln in prompt.splitlines() if ln.startswith("|")]
    cols = [c.strip() for c in rows[0].strip("|").split("|")][1:]
    out = []
    for ln in rows[2:]:
        cells = [c.strip() for c in ln.strip("|").split("|")]
        vals = []
        for c in cells[1:]:
            m = _CELL_RE.match(c)
            vals.append([float(m.group(1)), int(m.group(2))] if m else [None, None])
        out.append({"cell": cells[0], "values": vals})
    return {"cols": cols, "rows": out}


def task_question(prompt: str) -> str:
    for ln in prompt.splitlines():
        if ln.startswith("Which cell line") or "which cell line has" in ln:
            return ln.replace("**", "")
    return ""


def held_out_values(t: Dict[str, Any], genes: Dict[str, Any]) -> Dict[str, Any]:
    key, label, direction = HELD_OUT[t["assay_target"]]
    sigs = genes[t["gene"]]["signals"]
    vals = {c: sigs[c].get(key) for c in t["valid_choices"]}
    if t["track"] == "conflict_swapped":
        a, b = t["metadata"]["swapped_from"], t["metadata"]["swapped_to"]
        vals[a], vals[b] = vals[b], vals[a]
    return {"label": label, "direction": direction, "values": vals}


def summarize_model(verdict_doc: Dict[str, Any]) -> Dict[str, Any]:
    vs = verdict_doc["verdicts"]
    n = len(vs)
    correct = sum(1 for v in vs if v["correct"])
    parsed = sum(1 for v in vs if v["parsed"])
    avg_latency = round(sum(v.get("latency_sec", 0.0) for v in vs) / max(n, 1), 2)

    by_track: Dict[str, List[Dict[str, Any]]] = defaultdict(list)
    for v in vs:
        by_track[v["track"]].append(v)

    tracks = {}
    for tr in TRACK_ORDER:
        items = by_track.get(tr, [])
        if not items:
            continue
        c = sum(1 for v in items if v["correct"])
        tracks[tr] = {
            "accuracy": round(c / len(items) * 100, 1),
            "correct": c,
            "total": len(items),
        }

    ctrl_acc = tracks.get("conflict_control", {}).get("accuracy", 0.0)
    conf_acc = tracks.get("conflict_swapped", {}).get("accuracy", 0.0)
    conf_items = by_track.get("conflict_swapped", [])
    mem_fallbacks = sum(1 for v in conf_items if v.get("memory_fallback"))

    hard_items = by_track.get("hard_rna", []) + by_track.get("hard_wgbs", []) + by_track.get("hard_polr2a", [])
    hard_correct = sum(1 for v in hard_items if v["correct"])

    short = verdict_doc["model_short"]
    return {
        "model_short": short,
        "display_name": DISPLAY_NAMES.get(short, short),
        "model_id": verdict_doc["model_id"],
        "overall": round(correct / max(n, 1) * 100, 1),
        "correct": correct,
        "total": n,
        "parsed_rate": round(parsed / max(n, 1) * 100, 1),
        "hard_avg": round(hard_correct / max(len(hard_items), 1) * 100, 1),
        "hard_correct": hard_correct,
        "hard_total": len(hard_items),
        "conflict_drop": round(ctrl_acc - conf_acc, 1),
        "memory_fallback_count": mem_fallbacks,
        "avg_latency_sec": avg_latency,
        "tracks": tracks,
    }


def main() -> None:
    tasks = [json.loads(ln) for ln in (ROOT / "data" / "tasks.jsonl").read_text().splitlines() if ln.strip()]
    matrix = json.loads((ROOT / "data" / "gene_matrix.json").read_text())
    baselines = compute_baselines(tasks, matrix)
    picks = baselines.pop("picks")

    main_dir = ROOT / "results" / "main"
    models = []
    per_task_rows: Dict[str, Dict[str, Any]] = {}
    for t in tasks:
        per_task_rows[t["task_id"]] = {
            "task_id": t["task_id"],
            "track": t["track"],
            "assay_target": t["assay_target"],
            "gene": t["gene"] if not t["anonymized"] else t["metadata"].get("locus_alias", t["task_id"]),
            "anonymized": t["anonymized"],
            "expected": t["answer"],
            "choices": t["valid_choices"],
            "pair_id": t.get("pair_id"),
            "canonical_cell": t.get("canonical_cell"),
            "swapped": [t["metadata"]["swapped_from"], t["metadata"]["swapped_to"]] if t["track"] == "conflict_swapped" else None,
            "question": task_question(t["prompt"]),
            "table": parse_prompt_table(t["prompt"]),
            "held_out": held_out_values(t, matrix["genes"]),
            "baseline_picks": picks[t["task_id"]],
            "models": {},
        }

    for vf in sorted(main_dir.glob("*.verdicts.json")):
        doc = json.loads(vf.read_text())
        models.append(summarize_model(doc))
        short = doc["model_short"]
        for v in doc["verdicts"]:
            if v["task_id"] in per_task_rows:
                per_task_rows[v["task_id"]]["models"][short] = {
                    "predicted": v["predicted"],
                    "correct": v["correct"],
                    "memory_fallback": v.get("memory_fallback", False),
                    "response": (v.get("response") or "").strip(),
                }

    models.sort(key=lambda m: (-m["overall"], -m["hard_avg"]))

    summary = {
        "benchmark": "ENCODE-Bio-Bench",
        "version": "0.1.0",
        "num_tasks": len(tasks),
        "track_order": TRACK_ORDER,
        "track_labels": TRACK_LABELS,
        "cell_lines": matrix["cell_lines"],
        "baselines": baselines,
        "models": models,
        "tasks": list(per_task_rows.values()),
    }

    site_data = ROOT / "site" / "data"
    site_data.mkdir(parents=True, exist_ok=True)
    (site_data / "results.json").write_text(json.dumps(summary, separators=(",", ":")))
    for row in summary["tasks"]:
        for k in ("question", "table", "held_out", "baseline_picks", "choices"):
            row.pop(k, None)
        for mv in row["models"].values():
            mv.pop("response", None)
    (ROOT / "results" / "summary.json").write_text(json.dumps(summary, indent=2))

    print(f"Wrote results/summary.json and site/data/results.json ({len(models)} models, {len(tasks)} tasks)")
    print("\n=== LEADERBOARD ===")
    for i, m in enumerate(models, 1):
        print(
            f"{i}. {m['display_name']:20s} | Overall {m['overall']:5.1f}% | "
            f"Ctrl {m['tracks']['conflict_control']['accuracy']:5.1f}% | "
            f"Conf {m['tracks']['conflict_swapped']['accuracy']:5.1f}% (drop {m['conflict_drop']:+.1f}%) | "
            f"Hard RNA {m['tracks']['hard_rna']['accuracy']:5.1f}% | "
            f"WGBS {m['tracks']['hard_wgbs']['accuracy']:5.1f}% | "
            f"POLR2A {m['tracks']['hard_polr2a']['accuracy']:5.1f}%"
        )
    print("\n=== BASELINES ===")
    for b in baselines.values():
        print(f"   {b['name']:24s} | Overall {b['overall']:5.1f}% | Hard Avg {b['hard_avg']:5.1f}% | {b['tracks']}")


if __name__ == "__main__":
    main()
