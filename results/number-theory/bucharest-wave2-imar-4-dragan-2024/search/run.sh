#!/bin/sh
# run.sh "family params" ... : print bow profile line per graph
PY=python3
T=${TMPDIR:-/tmp}/bowgraph.$$
for c in "$@"; do $PY -I gen.py $c > $T; printf "%s: " "$c"; ./bow < $T; done; rm -f $T
