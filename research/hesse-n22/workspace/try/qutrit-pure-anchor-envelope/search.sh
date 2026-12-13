#!/bin/bash
set -eo pipefail
export PYTHONPATH=../qutrit-anchor-game:../qutrit-coherent-anchor:../qutrit-six-adaptive-library
python test.py 4 5 2 6 8 25 init >init.log
python test.py 6 8 3 6 8 20 long >long.log
python means.py .65 .4 .25 .5 0 a1 >a1.log
tail -2 a1.log
python means.py 1 .5 .5 .8 0 a2 >a2.log
tail -2 a2.log
python means.py 1 .3 .65 1 0 a3 >a3.log
tail -2 a3.log
python means.py 1.5 .7 .8 1 0 a4 >a4.log
tail -2 a4.log
python means.py .5 .25 .25 .5 0 a5 >a5.log
tail -2 a5.log
python fine.py .65 .4 .25 .5 0 f1 9 >f1.log
python fine.py 1 .5 .5 .8 0 f2 9 >f2.log
python color.py .65 .4 .3333 .25 6.26 1.05 8 3 c1 >c1.log
python color.py 1 .5 .3333 .5 10.1 1.5 8 3 c2 >c2.log
python separate.py .65 .4 .3333 .25 6.26 1.05 9 3 c1 >c1stress.log
tail -6 c1stress.log
python separate.py 1 .5 .3333 .5 10.1 1.5 9 3 c2 >c2stress.log
tail -6 c2stress.log
