#!/bin/sh
# Replay for proof_H.md (rigorous part: ideals I_n, J_n). Needs mpmath and sympy:
#   PY=/path/to/python sh verify_H.sh      (about 2 minutes)
set -e
cd "$(dirname "$0")"
PY=${PY:-python3}
echo '== t-form, single sums, real-rootedness (exact, n <= 30)'; $PY tform_check.py 30
echo '== tangency point enclosure (w-plane Krawczyk; asserts K(X) inside X, writes krawczyk_ideal.txt)';  $PY krawczyk.py > krawczyk.log; sed -n 1,9p krawczyk.log
echo '== c0, theta: no rational with denominator <= 10^6 (existing)'; $PY ratcheck.py
echo '== R2 (small k)';            $PY r2_cert.py > r2.log; tail -3 r2.log
echo '== R3 (crude circle bound)'; $PY r3_cert.py > r3.log; tail -4 r3.log
echo '== R4 (saddle box, Hessian, constants)'; $PY r4_cert.py
echo '== (A) phase selection';     $PY gap_cert.py
echo '== sanity: local formula vs exact coefficients, n = 3000'; $PY local_check.py 3000
echo 'verify_H.sh: ALL OK'
