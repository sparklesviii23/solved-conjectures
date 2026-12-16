#!/bin/sh
set -eu
cd "$(dirname "$0")"
cd code && python3 -I agg.py 47 8
