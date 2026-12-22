#!/usr/bin/env bash
# Replays every check. verify.py needs only Python 3; the others need numpy, scipy, cvxpy.
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1
PYTHON="${PYTHON:-python3}"
"$PYTHON" verify.py
pids=()
"$PYTHON" global_solve.py & pids+=($!)
for x in two full end three array; do "$PYTHON" -W ignore verify_sdp.py $x & pids+=($!); done
for p in "${pids[@]}"; do wait "$p"; done
pids=()
for s in 11 12 13; do "$PYTHON" survey.py array $s 2000 & pids+=($!); done
for s in 11 12; do "$PYTHON" survey.py random $s 2000 & pids+=($!); done
"$PYTHON" survey.py rank1 11 2000 & pids+=($!)
for p in "${pids[@]}"; do wait "$p"; done
echo "VERIFY OK"
