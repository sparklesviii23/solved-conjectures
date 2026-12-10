#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
python3 check_graph_bound.py
d=$(mktemp -d); trap 'rm -rf "$d"' EXIT
g++ -O3 filter.cpp -o "$d/filter"
g++ -O3 back.cpp -o "$d/back"
for n in $(seq 3 16); do
  "$d/filter" "$n" 2>"$d/filter.log" | "$d/back" "$n" >"$d/out" 2>"$d/back.log"
  tail -1 "$d/back.log"
  if [[ $n == 5 ]]; then
    test "$(wc -l < "$d/out")" -eq 2
  else
    test ! -s "$d/out"
  fi
done
