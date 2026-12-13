#!/bin/bash
set -eo pipefail
export PYTHONPATH=../qutrit-anchor-game:../qutrit-coherent-anchor:../qutrit-six-adaptive-library:../qutrit-pure-anchor-envelope
python audit.py >audit.log
python optimize.py cloud small 6 8 6 >cloud.log
python optimize.py small short 3 4 1 0 15 >short.log
python optimize.py small more 5 6 2 1 16 >more.log
python stress.py more 257 10 2 5 6 2 1 >stress.log
python adapt.py more updated 5 6 2 1 9 10 257 > updated.log
python stress.py updated 9823 12 4 5 6 2 1 >independent.log
python export.py
python3 -IS diagonal.py
python minors.py
for k in 0 1 2;do python lift.py more 0 $k 0 5 6 2 1 >l$k.log;done
for k in 3 4 5 6;do python minors.py more 0 $k 0 5 6 2 1 >l$k.log;done
python cut.py more cuts 3 5 6 2 1 6 22 42 >cuts.log
python cut.py updated c6 6 5 6 2 1 5 24 655 > c6.log
for k in 7 8 9;do python bound.py updated 0 $k 0 5 6 2 1 >l$k.log;done
python bound.py updated b7 7 5 6 2 1 4 25 273 > b7.log
python stress.py b7 310 12 4 5 6 2 1 >s7.log
python review.py
