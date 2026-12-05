#!/usr/bin/env python3
"""Minimal Valkyrie agent entrypoint for ENCODE-Bio-Bench."""

import argparse
import json
import os
import urllib.request
from pathlib import Path

SYSTEM_PROMPT = (
    "You are an expert computational epigenetics researcher. "
    "Analyze the provided experimental chromatin measurements carefully and answer the question accurately. "
    "Always end your response with a final line in the exact format: ANSWER: <cell_line>"
)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--prompt", required=True)
    ap.add_argument("--model", required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()

    base_url = os.environ.get("OPENAI_BASE_URL", "https://api.openai.com/v1").rstrip("/")
    api_key = os.environ["OPENAI_API_KEY"]
    prompt = Path(args.prompt).read_text()

    payload = json.dumps({
        "model": args.model,
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": prompt},
        ],
        "temperature": 0.0,
        "max_tokens": 4096,
    }).encode("utf-8")

    req = urllib.request.Request(
        f"{base_url}/chat/completions",
        data=payload,
        headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=120) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    msg = data["choices"][0]["message"]
    content = msg.get("content") or msg.get("reasoning_content") or ""

    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(content)


if __name__ == "__main__":
    main()
