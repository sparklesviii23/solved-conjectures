#!/bin/sh
set -eu
cd "$(dirname "$0")"
Q=../qutrit-residual-compression
python3 -IS "$Q/replay.py" h76302_51.gz 38151/50000
python3 -IS "$Q/audit.py" h76302_51.gz 38151/50000
python3 -IS "$Q/angles.py" h76302_51.gz
python3 -IS "$Q/contraction.py" h76302_51.gz
python3 -IS masses.py
