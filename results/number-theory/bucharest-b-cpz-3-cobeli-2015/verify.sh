#!/bin/sh
set -eu
cd "$(dirname "$0")"
sh ../bucharest-b-cpz-2-cobeli-2015/code/run.sh && python3 -I code/conj3.py
