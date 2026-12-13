#!/bin/bash
set -eo pipefail
export PYTHONPATH=../qutrit-anchor-game:../qutrit-coherent-anchor:../qutrit-six-adaptive-library
python volume.py >known.log
python volume.py 6 >s6.log
for n in 7 8 9;do python volume.py $n 2 >s$n.log;done
python phases.py >phases.log
python attack.py >grad.log
for a in 2 1.5 1 4;do python attack.py e$a $a 16 70 623 6 >e$a.log 2>&1;tail -2 e$a.log;done
for n in 7 8 9;do python attack.py n$n 2 10 70 898 $n >n$n.log 2>&1;tail -2 n$n.log;done
python review.py
