#!/usr/bin/env bash
# Full reproduction of the GMT-Net results. (c) 2026 Vlad-Andrei Pomirleanu.
set -euo pipefail
cd "$(dirname "$0")"
PY="${PYTHON:-python3}"
"$PY" -m pytest tests --ignore=tests/test_cuda.py -q
cd src
for v in Dense GMT-Full GMT-3DOnly GMT-NoEnsemble GMT-NoMultipole GMT-SingleFiber; do
  "$PY" -m benchmarks.embedding_bench --budget 600 --only "$v"
done | tee ../results/log_bench_ab.txt
"$PY" -m benchmarks.falsifier_bench --budget 300 | tee ../results/log_falsifier.txt
"$PY" -m benchmarks.scaling_bench | tee ../results/log_scaling.txt
"$PY" -m benchmarks.make_figures
"$PY" -m benchmarks.make_report
