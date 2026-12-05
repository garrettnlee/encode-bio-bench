"""Integrity tests for generated ENCODE-Bio-Bench tasks and Harbor packaging."""

import json
import re
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def test_tasks_structure_and_no_anonymization_leakage():
    tasks_path = ROOT / "data" / "tasks.jsonl"
    assert tasks_path.exists(), "Run scripts/generate_tasks.py first"
    tasks = [json.loads(ln) for ln in tasks_path.read_text().splitlines() if ln.strip()]
    assert len(tasks) >= 60

    ids = [t["task_id"] for t in tasks]
    assert len(ids) == len(set(ids)), "Duplicate task IDs"

    tracks = {t["track"] for t in tasks}
    assert tracks == {"conflict_control", "conflict_swapped", "hard_rna", "hard_wgbs", "hard_polr2a"}

    for t in tasks:
        assert t["answer"] in t["valid_choices"]
        if t["anonymized"]:
            # Gene symbol must NOT appear in anonymized prompts
            assert not re.search(rf"\b{re.escape(t['gene'])}\b", t["prompt"]), (
                f"Gene symbol {t['gene']} leaked in anonymized task {t['task_id']}"
            )


def test_conflict_pairs_are_matched():
    tasks = [json.loads(ln) for ln in (ROOT / "data" / "tasks.jsonl").read_text().splitlines() if ln.strip()]
    ctrls = {t["pair_id"]: t for t in tasks if t["track"] == "conflict_control"}
    confs = {t["pair_id"]: t for t in tasks if t["track"] == "conflict_swapped"}
    assert set(ctrls.keys()) == set(confs.keys())
    for pid in ctrls:
        assert ctrls[pid]["answer"] != confs[pid]["answer"]
        assert confs[pid]["canonical_cell"] == ctrls[pid]["answer"]


def test_harbor_verifier_executes_cleanly():
    harbor_dir = ROOT / "harbor" / "dataset"
    assert (harbor_dir / "dataset.toml").exists()
    assert (harbor_dir / "metric.py").exists()

    sample_task = sorted(p for p in harbor_dir.iterdir() if p.is_dir())[0]
    key = json.loads((sample_task / "tests" / "answer.json").read_text())

    with tempfile.TemporaryDirectory() as tmp:
        tmp_path = Path(tmp)
        resp = tmp_path / "response.txt"
        resp.write_text(f"Reasoning here.\nANSWER: {key['answer']}\n")
        out_dir = tmp_path / "out"
        subprocess.run(
            ["python3", str(sample_task / "tests" / "grade.py"), str(resp), str(sample_task / "tests" / "answer.json"), str(out_dir)],
            check=True,
        )
        assert float((out_dir / "reward.txt").read_text().strip()) == 1.0
