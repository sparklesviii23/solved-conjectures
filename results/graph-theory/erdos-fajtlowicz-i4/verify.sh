#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
python3 verify.py
"${LEAN:-lean}" --version
"${LEAN:-lean}" -DwarningAsError=true lean/BlowUp.lean
