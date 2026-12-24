#!/bin/sh
# Replay for proof_quot.md (quotients) and B-BC-2/proof_12.md. Needs mpmath, sympy:
#   PY=/path/to/python sh verify_quot.sh     (qcert.py takes several hours on one core)
set -e
cd "$(dirname "$0")"
PY=${PY:-python3}
echo '== R1, R2 (small k)';  $PY qr2_cert.py
echo '== (A) phase selection'; $PY qgap_cert.py
echo '== R3 and constants (long)'; $PY qcert.py noR4 > qcert_R3_replay.log 2>&1; grep -v '^  R3 done' qcert_R3_replay.log | grep -v '^  BOX'
echo '== R4 in four segments (about 1.5 h each; they may run in parallel)'
for s in 0.13462,0.14968 0.14968,0.16473 0.16473,0.17978 0.17978,0.194845; do
  i=$((${i:-0}+1)); $PY qcert.py R4only r4seg=$s verbose > qcert_R4_seg$i.log 2>&1; tail -1 qcert_R4_seg$i.log
done
$PY qcert_R4_post.py   # (on a replay, the junction log is redundant: these segments already overlap R3)
echo '== sanity: two-saddle formula vs exact coefficients, n = 3000'; $PY qlocal_check.py 3000 | head -12
echo 'verify_quot.sh: ALL OK'
