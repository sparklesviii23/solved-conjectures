#!/bin/sh
set -eu
cd "$(dirname "$0")"
cd code && python3 -I run39.py 8 30
