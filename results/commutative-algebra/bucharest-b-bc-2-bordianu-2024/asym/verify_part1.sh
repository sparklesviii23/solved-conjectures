#!/bin/sh
# Replay of proof_part1_all_n.md (Conjecture 3.16(1) for n >= 10^5).  About 6-10 minutes on one core.
#   PY=/path/to/python sh verify_part1.sh
set -e
PY=${PY:-python3}
cd "$(dirname "$0")"
shasum -a 256 qxlib.py qconst.py qp_cert.py qn_cert.py edge_check.py qr2x_cert.py ../check_part1/sigma_check.py > verify_part1.sha256
$PY ../check_part1/sigma_check.py | tail -1   # sigma-coordinate formulas of qxlib.py against the t-plane formulas
$PY qconst.py        | tee qconst.log
$PY qr2x_cert.py     | tee qr2x_cert.log
$PY qn_cert.py       > /dev/null && cat qn_cert.log
$PY edge_check.py    | tee edge_check.log
$PY qp_cert.py       > /dev/null && tail -2 qp_cert.log
echo "verify_part1: all certificates passed"
