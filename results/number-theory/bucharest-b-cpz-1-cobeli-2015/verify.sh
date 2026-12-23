#!/bin/sh
# Needs Python 3 with numpy, scipy, sympy, mpmath (set PY to that interpreter).
set -eu
cd "$(dirname "$0")"
PY="${PY:-python3}"
cd code && cc -O3 -o zscan zscan.c && "$PY" run_local.py 3,5,7 40 /tmp/cpz_local.json
