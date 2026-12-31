#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
work=$(mktemp -d "${TMPDIR:-/tmp}/sidon77.XXXXXXXX")
trap 'rm -rf "$work"' EXIT
"${CXX:-c++}" -std=c++17 -O3 parity.cpp -o "$work/parity"
"${CXX:-c++}" -std=c++17 -O3 -pthread prefix.cpp -o "$work/prefix"
python3 -I check_witness.py "$work/parity"
"$work/prefix" 1 77 "${SIDON_THREADS:-6}" | tee "$work/prefix.txt"
grep -Fxq 'n=77 target=36 excluded nodes=1072102714' "$work/prefix.txt"
grep -Fxq 'Verified range 1 to 77.' "$work/prefix.txt"
test "$(grep -c ' excluded nodes=' "$work/prefix.txt")" -eq 42
