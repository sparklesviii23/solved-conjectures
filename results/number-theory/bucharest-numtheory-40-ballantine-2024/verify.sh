#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 -I code/ejp.py 400 8
