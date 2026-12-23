#!/bin/sh
# Needs Python 3 with numpy, scipy, sympy, mpmath (set PY to that interpreter).
set -eu
cd "$(dirname "$0")"
PY="${PY:-python3}"
cd code && Singular -q check_example.sing
