#!/usr/bin/env bash
# Runs all checks at the same time. Set PYTHON to choose the interpreter.
set -euo pipefail
cd "$(dirname "$0")"
PY="${PYTHON:-python3}"; T="$(mktemp -d)"; S="verify check_gradient check_tensor check_complete check_modes check_extensions check_band check_wider waves figure"; P=""
export OMP_NUM_THREADS=1
for s in $S; do "$PY" "$s.py" > "$T/$s" 2>&1 & P="$P $!"; done
ok=0; for p in $P; do wait "$p" || ok=1; done
"$PY" waves.py sweep > "$T/sweep" 2>&1 && "$PY" figure_waves.py >> "$T/sweep" 2>&1 || ok=1; S="$S sweep"
for s in $S; do echo "== $s"; cat "$T/$s"; done
[ "$ok" = 0 ] && echo "VERIFY OK" || { echo "VERIFY FAILED"; exit 1; }
