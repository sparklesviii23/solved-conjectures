#!/bin/bash
# Repeats all tests in about one minute. PY can name another Python with numpy, scipy and sympy.
cd "$(dirname "$0")"; PY=${PY:-python3}; export OMP_NUM_THREADS=1; T=$(mktemp -d); L="test_symbolic test_neck test_blackhole test_outer cosmic_numbers"
for t in $L; do $PY $t.py > $T/$t 2>&1 & done; wait
for t in $L; do echo "== $t"; cat $T/$t; done > $T/all; cat $T/all
echo "verify: $(grep -c '^PASS' $T/all) PASS lines, $(grep -cE '^FAIL|Error|Traceback' $T/all) problems"; rm -r $T
