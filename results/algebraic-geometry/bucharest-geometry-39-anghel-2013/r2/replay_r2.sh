#!/bin/sh
# Replay of the round-2 computations (GEOMETRY-39). A few seconds in total.
cd "$(dirname "$0")"
PY=python3
echo "== Lemma BS numerical check (Singular) =="
Singular -q bs_cost_check.sing 2>&1 | grep -v redefining | tail -4
echo "== Beilinson-shape search =="
$PY -I omega_search.py 7 5 3 | tail -1
$PY -I omega_search.py 8 4 3 | tail -1
$PY -I omega_search.py 9 3 3 | tail -1
