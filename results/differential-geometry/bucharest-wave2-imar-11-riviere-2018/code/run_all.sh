#!/bin/sh
# Replay all checks of explicit_construction.md (about 1 minute in total).
cd "$(dirname "$0")"
PY="${PY:-python3}"
mkdir -p logs
$PY -I check_F.py 3 1 4 10   > logs/check_F_M3_lam1-4.log 2>&1;          echo "check_F   M=3  lam=1/4 : exit $?"
$PY -I check_F.py 10 1 11 8  > logs/check_F_M10_lam1-11.log 2>&1;        echo "check_F   M=10 lam=1/11: exit $?"
$PY -I check_body.py 3 1 4 6  > logs/check_body_M3_lam1-4_L6.log 2>&1;   echo "check_body M=3  lam=1/4 : exit $?"
$PY -I check_body.py 10 1 11 3 > logs/check_body_M10_lam1-11_L3.log 2>&1; echo "check_body M=10 lam=1/11: exit $?"
grep -h "ALL CHECKS PASS\|SOME CHECK FAILED" logs/check_*.log
