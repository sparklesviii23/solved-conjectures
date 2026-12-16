#!/bin/sh
set -eu
cd "$(dirname "$0")"
cd code && python3 -I red.py && python3 -I count.py 20000 && python3 -I raycls.py && python3 -I conj4neg.py && python3 -I direct.py 1000 100
