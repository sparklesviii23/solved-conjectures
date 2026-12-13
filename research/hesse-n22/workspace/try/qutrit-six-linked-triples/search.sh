#!/bin/bash
set -eo pipefail
source ../qutrit-six-pure-support/environment.sh
export PYTHONPATH=../qutrit-six-anchor-kernels:$PYTHONPATH
cc -O3 -dynamiclib ../qutrit-anchor-weights/scatter.c -o "$DYLIB"
python ../qutrit-six-pure-moments/transfers.py join 10
export VIS=.79313 IT=70 LOC=6 HS=6; A=0.68 B=0.72 MIN=0.4 MAX=0.52 SAVE=jpos python join.py 10 10 >jpos.log 2>&1;tail -2 jpos.log;A=0.7 B=0.72 MIN=0.1295 MAX=0.72 SAVE=j72 python join.py 10 10 >j72.log 2>&1;tail -2 j72.log;A=0.85 B=0.9 MIN=0.1295 MAX=0.9 SAVE=j9 python join.py 10 10 >j9.log 2>&1;tail -2 j9.log
