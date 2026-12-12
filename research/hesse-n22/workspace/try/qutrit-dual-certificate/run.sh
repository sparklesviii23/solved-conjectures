#!/bin/sh
set -eu
export PYTHONPATH=../qutrit-dual-autopsy:../qutrit-pair-harmonics:../qutrit-fifth-draw:../qutrit-conditional-harmonics:../qutrit-aggregate-bases:../qutrit-four-kernels:../qutrit-four-minors:../qutrit-independent-labels:../qutrit-four-gram:../qutrit-mean-fields:../qutrit-gram-stream:../qutrit-weight-four:../qutrit-three-weights:../qutrit-anchor-weights:../qutrit-schur:../qutrit-trace-sos:../qutrit-projected-sos:../qutrit-tilted-bands
export PYTHONDONTWRITEBYTECODE=1
PY=${PY:-python3}
"$PY" exactcone.py p
"$PY" exactcone.py f reuse
"$PY" auditcone.py p | tee checked-p.log
cmp certp.log checked-p.log
"$PY" auditcone.py f | tee checked-f.log
cmp certf.log checked-f.log
"$PY" ghost.py | tee checked-ghost.log
cmp ghost.log checked-ghost.log
echo 'All three acceptance logs matched.'
"$PY" controls.py >checked-controls.log
cmp controls.log checked-controls.log
echo 'Negative controls matched.'
