#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 -I code/forms864.py && python3 -I code/check_2212_09810.py
