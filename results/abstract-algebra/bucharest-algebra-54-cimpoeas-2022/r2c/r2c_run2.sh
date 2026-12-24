#!/bin/zsh
# Like r2c_run.sh but loads the list of non-monomial SmallGroup ids of order <= 500 (r2c_nonmon_le500.g) first.
cd ${0:A:h}
(cat r2c_nonmon_le500.g; echo "$2"; cat r2c_scan.g) > r2c_job_$1.g
gap -q -o 8g r2c_job_$1.g </dev/null 2>&1 | python3 -I r2c_stream.py | grep -v '^# #I' > r2c_$1.log
echo DONE >> r2c_$1.log
