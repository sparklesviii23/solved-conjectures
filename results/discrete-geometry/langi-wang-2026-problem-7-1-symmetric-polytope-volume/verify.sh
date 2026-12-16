#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 -E verify.py
shasum -a 256 README.md problem.md paper.tex paper.pdf formula.py verify.py verify.sh
