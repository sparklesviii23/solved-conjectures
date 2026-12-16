#!/bin/sh
set -eu
cd "$(dirname "$0")"
cd code && python3 -I simple.py && python3 -I verify.py && python3 -I direct.py
