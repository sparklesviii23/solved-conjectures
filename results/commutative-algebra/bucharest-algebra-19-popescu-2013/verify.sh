#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 -I code/q0.py && Singular -q code/depth6.sing
