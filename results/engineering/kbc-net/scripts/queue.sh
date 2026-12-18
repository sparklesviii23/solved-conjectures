#!/bin/bash
set -euo pipefail
source env.sh
for phase in public scaleL4 scale80; do
 case "$phase" in
 public) budget=5600 ;;
 scaleL4) budget=2400 ;;
 scale80) budget=3300 ;;
 esac
 .venv/bin/python scripts/cloud.py "$phase" "$budget" > ".cache/$phase" 2>&1
 .venv/bin/python scripts/ledger.py > ".cache/bill_$phase" 2>&1 || sleep 15
done
