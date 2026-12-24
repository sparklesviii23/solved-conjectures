#!/bin/zsh
# Sequential job chain (one CPU process at a time; each run time-limited, resumable).
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 MKL_NUM_THREADS=1
PY=python3
cd .
while pgrep -f "hd_large.py 3020" >/dev/null; do sleep 10; done
for i in 1 2 3 4 5 6 7 8; do
  last=$(tail -1 hdL_main.jsonl | $PY -c "import sys,json; print(json.loads(sys.stdin.read())['n'])")
  [ "$last" -ge 100000 ] && break
  $PY -I hd_large.py 3020 100000 hdL_main.jsonl 1560 >> run_main_chain.log 2>&1
done
$PY -I verify_exact.py hdL_main.jsonl verify_exact.jsonl 500 3020 1500 >> run_verify.log 2>&1
$PY -I fullscan_exact.py fullscan_exact.jsonl 4000 6000 8000 10000 12000 15000 >> run_fullscan_exact.log 2>&1
echo CHAIN_DONE >> run_main_chain.log
