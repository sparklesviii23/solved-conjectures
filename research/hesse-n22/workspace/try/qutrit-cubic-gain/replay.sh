#!/bin/sh
set -eu
python3 -IS ../qutrit-symmetric-cubic/verify.py
python3 -IS square.py
python3 -IS split.py
python3 -IS constants.py
