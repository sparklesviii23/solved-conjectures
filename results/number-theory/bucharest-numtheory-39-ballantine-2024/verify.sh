#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 -I code/od.py 46 && python3 -I code/o3d3.py 21 95
