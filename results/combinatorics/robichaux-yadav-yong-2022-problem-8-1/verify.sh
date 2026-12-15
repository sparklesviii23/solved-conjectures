#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 -EB verify.py
shasum -a 256 README.md problem.md paper.tex paper.pdf verify.py rule.py rank4.py verify.sh
