#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 -I code/check17.py
