#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export ELAN_TOOLCHAIN=leanprover/lean4:v4.34.0-rc1
export LEAN_PATH="$(mktemp -d)"
trap 'rm -rf "$LEAN_PATH"' EXIT
lean -DwarningAsError=true -o "$LEAN_PATH/Proof.olean" Proof.lean
"$(lean --print-prefix)/bin/leanchecker" Proof
python3 verify.py
