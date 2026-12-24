#!/bin/zsh
# Sequential job chain 5 (one CPU process at a time; each run time-limited, resumable).
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 MKL_NUM_THREADS=1
PY=python3
cd .
HD=hdL_val.jsonl,hdL_main.jsonl
# doubling ladders n0 * 2^j (n0 = 1250, 1251, 1252), up to ~10^7
LAD=""
for n0 in 1250 1251 1252; do for j in 0 1 2 3 4 5 6 7 8 9 10 11 12 13; do LAD="$LAD $((n0 * 2**j))"; done; done
$PY -I crossing_large.py cross_ladder.jsonl $HD ${=LAD} >> run_cross.log 2>&1
$PY -I crossing_large.py cross_run20k.jsonl $HD 20000:20399 >> run_cross.log 2>&1
$PY -I crossing_large.py cross_run60k.jsonl $HD 60000:60199 >> run_cross.log 2>&1
$PY -I verify_exact.py hdL_main.jsonl verify_exact.jsonl 500 3020 1500 >> run_verify.log 2>&1
$PY -I fullscan_exact.py fullscan_exact.jsonl 4000 6000 8000 10000 12000 15000 >> run_fullscan_exact.log 2>&1
$PY -I fullscan_quad.py fullscan_quad.jsonl hdL_main.jsonl 30000 60000 >> run_fullscan_quad.log 2>&1
for i in 1 2 3 4 5 6 7 8; do
  last=$(tail -1 hdL_main.jsonl | $PY -c "import sys,json; print(json.loads(sys.stdin.read())['n'])")
  [ "$last" -ge 100000 ] && break
  $PY -I hd_large.py 3020 100000 hdL_main.jsonl 1560 >> run_main_chain.log 2>&1
done
$PY -I verify_exact.py hdL_main.jsonl verify_exact.jsonl 500 3020 1500 >> run_verify.log 2>&1
$PY -I fullscan_quad.py fullscan_quad.jsonl hdL_main.jsonl 99999 >> run_fullscan_quad.log 2>&1
echo CHAIN5_DONE >> run_main_chain.log
