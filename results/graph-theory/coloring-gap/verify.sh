#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export ELAN_TOOLCHAIN=leanprover/lean4:v4.34.0-rc1
export LEAN_PATH="$(mktemp -d)"
trap 'rm -rf "$LEAN_PATH"' EXIT
modules=(Review DistanceCount Expanded Competitor ColoringGap SourceAudit Proof)
for module in "${modules[@]}"; do
  lean -DwarningAsError=true -o "$LEAN_PATH/$module.olean" "$module.lean"
done
"$(lean --print-prefix)/bin/leanchecker" "${modules[@]}"
python3 verify.py
