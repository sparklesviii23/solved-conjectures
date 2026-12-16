#!/bin/sh
set -eu
cd "$(dirname "$0")"
cd code && python3 -I allN.py 100000 && python3 -I k2_proof.py   # k2_proof.py needs sympy
