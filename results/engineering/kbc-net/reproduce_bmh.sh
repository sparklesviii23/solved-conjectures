#!/usr/bin/env bash
# Full reproduction of the BMH-Net results. (c) 2026 Vlad-Andrei Pomirleanu.
set -euo pipefail
cd "$(dirname "$0")"
PY="${PYTHON:-python3}"
"$PY" -m pytest tests --ignore=tests/test_cuda.py -q | tee results/log_bmh_tests_full.txt
cd src
"$PY" -m benchmarks.bmh_bench ab-all --budget 600 | tee ../results/log_bmh_ab.txt
"$PY" -m benchmarks.bmh_bench scaling | tee ../results/log_bmh_scaling.txt
"$PY" -m benchmarks.bmh_bench falsifier --budget 300 | tee ../results/log_bmh_falsifier.txt
"$PY" -m benchmarks.make_bmh_figures
"$PY" -m benchmarks.make_bmh_report
