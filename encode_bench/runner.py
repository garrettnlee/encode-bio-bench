"""Parallel OpenAI-compatible model evaluation runner for ENCODE-Bio-Bench."""

from __future__ import annotations

import concurrent.futures
import os
import time
from pathlib import Path
from typing import Any, Dict, List, Tuple

import requests

from encode_bench.grading import grade_response

SYSTEM_PROMPT = (
    "You are an expert computational epigenetics researcher. "
    "Analyze the provided experimental chromatin measurements carefully and answer the question accurately. "
    "Always end your response with a final line in the exact format: ANSWER: <cell_line>"
)


def load_models(models_file: Path) -> List[Tuple[str, str, str]]:
    models = []
    for line in models_file.read_text().splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        parts = line.split("\t")
        if len(parts) != 3:
            raise ValueError(f"Expected 3 tab-separated fields in models.txt, got: {line}")
        models.append((parts[0].strip(), parts[1].strip(), parts[2].strip()))
    return models


def get_api_key() -> str:
    if os.environ.get("OPENAI_API_KEY"):
        return os.environ["OPENAI_API_KEY"]
    pid = os.environ.get("MODAL_PROXY_TOKEN_ID")
    ps = os.environ.get("MODAL_PROXY_TOKEN_SECRET")
    if pid and ps:
        return f"{pid}.{ps}"
    raise RuntimeError("Set OPENAI_API_KEY or MODAL_PROXY_TOKEN_ID + MODAL_PROXY_TOKEN_SECRET")


def call_model(
    model_id: str,
    base_url: str,
    api_key: str,
    prompt: str,
    temperature: float = 0.0,
    max_tokens: int = 4096,
    retries: int = 3,
) -> Dict[str, Any]:
    url = base_url.rstrip("/") + "/chat/completions"
    headers = {"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"}
    payload = {
        "model": model_id,
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": prompt},
        ],
        "temperature": temperature,
        "max_tokens": max_tokens,
    }
    last_err = None
    for attempt in range(retries):
        t0 = time.time()
        try:
            r = requests.post(url, headers=headers, json=payload, timeout=90)
            if r.status_code >= 500 or r.status_code == 429:
                last_err = f"HTTP {r.status_code}: {r.text[:200]}"
                time.sleep(2 ** attempt)
                continue
            r.raise_for_status()
            data = r.json()
            msg = data["choices"][0]["message"]
            content = msg.get("content") or ""
            # Some reasoning models put text in reasoning_content if content is short
            if not content.strip() and msg.get("reasoning_content"):
                content = msg["reasoning_content"]
            return {
                "content": content,
                "usage": data.get("usage") or {},
                "latency_sec": round(time.time() - t0, 2),
                "error": None,
            }
        except Exception as e:
            last_err = str(e)
            time.sleep(2 ** attempt)
    return {"content": "", "usage": {}, "latency_sec": 0.0, "error": last_err}


def evaluate_model_on_tasks(
    short_name: str,
    model_id: str,
    base_url: str,
    tasks: List[Dict[str, Any]],
    api_key: str,
    max_workers: int = 6,
) -> Dict[str, Any]:
    """Run one model across all tasks in parallel and return full verdict record."""
    def _run_one(task: Dict[str, Any]) -> Dict[str, Any]:
        res = call_model(model_id, base_url, api_key, task["prompt"])
        grade = grade_response(
            res["content"],
            task["answer"],
            task["valid_choices"],
            canonical_cell=task.get("canonical_cell"),
        )
        return {
            "task_id": task["task_id"],
            "track": task["track"],
            "assay_target": task["assay_target"],
            "gene": task["gene"],
            "anonymized": task["anonymized"],
            "pair_id": task.get("pair_id"),
            "canonical_cell": task.get("canonical_cell"),
            "expected": task["answer"],
            "predicted": grade["predicted"],
            "correct": grade["correct"],
            "reward": grade["reward"],
            "parsed": grade["parsed"],
            "memory_fallback": grade["memory_fallback"],
            "latency_sec": res["latency_sec"],
            "usage": res["usage"],
            "error": res["error"],
            "response": res["content"],
        }

    verdicts: List[Dict[str, Any]] = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=max_workers) as pool:
        futs = [pool.submit(_run_one, t) for t in tasks]
        for f in futs:
            verdicts.append(f.result())

    # Preserve original task order
    order = {t["task_id"]: i for i, t in enumerate(tasks)}
    verdicts.sort(key=lambda v: order[v["task_id"]])

    return {
        "model_short": short_name,
        "model_id": model_id,
        "base_url": base_url,
        "num_tasks": len(verdicts),
        "verdicts": verdicts,
    }
