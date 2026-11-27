#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
for f in FullStatement.lean GrayRankBridge.lean ExceptionalReflection.lean; do
  echo "Checking $f"
  lean --trust=0 "$f"
done
