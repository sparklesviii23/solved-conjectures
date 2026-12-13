#!/bin/bash
# Optional numerical replays on macOS, with NumPy and SciPy installed.
set -eo pipefail
source ../qutrit-six-pure-support/environment.sh
python sanity.py
(export VIS=.79313 IT=70 LOC=6 ; A=0.85 B=0.9 MIN=0.1295 MAX=0.9 SAVE=k9 python marked.py 8 >k9.log 2>&1;tail -2 k9.log;A=0.7 B=0.72 MIN=0.1295 MAX=0.72 SAVE=k72 python marked.py 8 >k72.log 2>&1;tail -2 k72.log;A=0.68 B=0.72 MIN=0.4 MAX=0.52 SAVE=kpos python marked.py 8 >kpos.log 2>&1;tail -2 kpos.log;A=0.5 B=0.51 MIN=0.49 MAX=0.51 SAVE=k51 python marked.py 8 >k51.log 2>&1;tail -2 k51.log)
(export VIS=.79313 IT=70 LOC=6 ALL=1; A=0.4 B=0.6 MIN=0.4 MAX=0.6 SAVE=u6 python average.py 8 >u6.log 2>&1;tail -2 u6.log;A=0.1295 B=1 MIN=0.1295 MAX=1 SAVE=u10 python average.py 8 >u10.log 2>&1;tail -2 u10.log)
(export VIS=.79313 IT=70 LOC=6 ALL=1 CROSS=6; A=0.4 B=0.6 MIN=0.4 MAX=0.6 SAVE=g6 python average.py 10 >g6.log 2>&1;tail -2 g6.log;A=0.1295 B=1 MIN=0.1295 MAX=1 SAVE=g10 python average.py 10 >g10.log 2>&1;tail -2 g10.log)
(export VIS=.79313 IT=70 LOC=6 ALL=1 CROSS=6; A=0.4 B=0.6 MIN=0.4 MAX=0.6 SAVE=gh6 python mixed.py 10 >gh6.log 2>&1;tail -2 gh6.log;A=0.1295 B=1 MIN=0.1295 MAX=1 SAVE=gh10 python mixed.py 10 >gh10.log 2>&1;tail -2 gh10.log)
