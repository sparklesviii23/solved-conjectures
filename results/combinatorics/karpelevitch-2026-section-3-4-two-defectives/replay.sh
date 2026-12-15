#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
c++ -O3 -std=c++17 bound.cpp -o "$tmp/bound"
"$tmp/bound" costs.txt > "$tmp/log"
cat "$tmp/log"
diff -u verified-upper.txt "$tmp/log"
