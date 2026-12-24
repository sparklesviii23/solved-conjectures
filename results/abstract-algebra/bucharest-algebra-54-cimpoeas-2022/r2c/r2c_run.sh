#!/bin/zsh
# Usage: r2c_run.sh TAG 'GAP prefix assignments'   e.g. r2c_run.sh o301_383 'ORDERS:=[301..383];;'
# Writes r2c_TAG.log (certificates, Q-lines, T-lines) in this folder.
cd ${0:A:h}
(echo "$2"; cat r2c_scan.g) > r2c_job_$1.g
gap -q -o 8g r2c_job_$1.g </dev/null 2>&1 | python3 -I r2c_stream.py | grep -v '^# #I' > r2c_$1.log
echo DONE >> r2c_$1.log
