#!/bin/sh
# Runs all ALGEBRA-58 checks; output goes to verification.txt.
# Override interpreters with PY=... and SINGULAR=... (defaults: python3, Singular).
# Optional: SEED, NTRIALS, SING_TIMEOUT, BIG_TIMEOUT; pass part numbers (1 2 3 4) to run a subset.
cd "$(dirname "$0")" || exit 1
export SINGULAR="${SINGULAR:-Singular}"
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 \
  "${PY:-python3}" -I verify.py "$@" 2>&1 | tee verification.txt
