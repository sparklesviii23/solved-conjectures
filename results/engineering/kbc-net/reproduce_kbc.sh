#!/bin/bash
# Vlad-Andrei Pomirleanu
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONPATH="$PWD/src" PYTHONDONTWRITEBYTECODE=1 MPLBACKEND=Agg
py="${PYTHON:-python3}"
verify(){
  shasum -a 256 -c results/kbc_code_lock/protected_files_sha256.txt >/dev/null
  shasum -a 256 src/kbc/*.py | diff - results/kbc_code_lock/sha256_before_runs.txt
}
run_case(){
  verify
  "$py" -u -m benchmarks.kbc_bench "$@"
}
verify
snapshots=$(mktemp -d)
cp results/{bmh_invariants,invariants}.json "$snapshots/"
restore_snapshots(){
  cp "$snapshots/"*.json results/
}
trap restore_snapshots EXIT
"$py" -m pytest tests --ignore=tests/test_cuda.py -q
restore_snapshots
trap - EXIT
verify
"$py" -m benchmarks.kbc_inputs
for seed in 0 1 2; do run_case ab --seed "$seed" --budget 600; done
for variant in NoCondense NoTriAtt NoSMACOF NoKreinMDS NoSparse; do
  run_case ab --name "KBC-$variant" --seed 0 --budget 600
done
run_case scaling
run_case falsifier --budget 300
verify
"$py" -m benchmarks.make_kbc_figures
"$py" -m benchmarks.make_kbc_report
