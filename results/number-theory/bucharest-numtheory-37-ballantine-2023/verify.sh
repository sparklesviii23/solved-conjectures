#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 -I code/identity.py; python3 -I code/certX.py 6; python3 -I code/liu.py 3 5 7 check; python3 -I code/match.py; python3 -I code/small_k.py
