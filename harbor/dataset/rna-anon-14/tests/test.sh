#!/bin/bash
set -euo pipefail
mkdir -p /logs/verifier
python3 /tests/grade.py /output/response.txt /tests/answer.json /logs/verifier
