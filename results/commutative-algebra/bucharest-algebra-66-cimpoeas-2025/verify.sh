#!/bin/sh
set -eu
cd "$(dirname "$0")"
cd code && python3 -I lp2.py 2 3 4
