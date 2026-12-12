#!/bin/bash
# Optional numerical work. Run in a separate copy. MacOS and numerical environment.
set -eo pipefail
source environment.sh
export VIS=.79313 XI=.637415 MD=min2
python cyclic.py >cyclic.log 2>&1
python ghost.py >ghost.log 2>&1
(export IT=55 XI=.637415;for s in 40 44 48 52 56 60;do A=.$s SAVE=e$s python uniform.py 8 >e$s.log 2>&1;tail -1 e$s.log;done)
(export IT=55 XI=.637415;for t in "10 44" "10 48" "10 60" "12 48";do D=${t% *};s=${t#* };A=.$s SAVE=e$s-$D python uniform.py $D >e$s-$D.log 2>&1;tail -1 e$s-$D.log;done)
(export VIS=.79313 XI=.637415 MD=min2 IT=60 ; LO=1.56 S=1.8 SAVE=l18 python capac.py 8 >l18.log 2>&1;tail -2 l18.log;LO=2.40 S=2.43 SAVE=l243 python capac.py 8 >l243.log 2>&1;tail -2 l243.log)
(export VIS=.79313 XI=.637415 MD=min2 IT=60 ; LO=2.0 S=2.1 SAVE=l21 python capac.py 8 >l21.log 2>&1;tail -2 l21.log;LO=2.7 S=2.71 SAVE=l271 python capac.py 8 >l271.log 2>&1;tail -2 l271.log)
(export VIS=.79313 XI=.637415 MD=min2 IT=60 ; LO=1.56 S=1.8 SAVE=h18 python harmonic.py 8 >h18.log 2>&1;tail -2 h18.log;LO=2.40 S=2.43 SAVE=h243 python harmonic.py 8 >h243.log 2>&1;tail -2 h243.log)
(export VIS=.79313 XI=.637415 MD=min2 IT=60 ; LO=2.0 S=2.1 SAVE=h21 python harmonic.py 8 >h21.log 2>&1;tail -2 h21.log;LO=2.7 S=2.71 SAVE=h271 python harmonic.py 8 >h271.log 2>&1;tail -2 h271.log)
(export VIS=.79313 XI=.637415 MD=min2 IT=60 ; LO=1.80 S=1.90 SAVE=h19 python harmonic.py 8 >h19.log 2>&1;tail -2 h19.log;LO=1.90 S=1.95 SAVE=h195 python harmonic.py 8 >h195.log 2>&1;tail -2 h195.log;LO=1.95 S=2.00 SAVE=h20 python harmonic.py 8 >h20.log 2>&1;tail -2 h20.log;LO=2.00 S=2.02 SAVE=h202 python harmonic.py 8 >h202.log 2>&1;tail -2 h202.log)
(export VIS=.79313 XI=.637415 MD=min2 IT=60 ; LO=1.95 S=1.975 SAVE=h1975 python harmonic.py 8 >h1975.log 2>&1;tail -2 h1975.log;LO=1.975 S=2.00 SAVE=h2000 python harmonic.py 8 >h2000.log 2>&1;tail -2 h2000.log)
(export VIS=.79313 XI=.637415 MD=min2 IT=60 ; LO=2.39 S=2.4 RLO=0.695 RHI=0.75 SAVE=s2475 python spectrum.py 8 >s2475.log 2>&1;tail -2 s2475.log;LO=2.39 S=2.4 RLO=0.84 RHI=0.86 SAVE=s2485 python spectrum.py 8 >s2485.log 2>&1;tail -2 s2485.log)
(export VIS=.79313 XI=.637415 MD=min2 IT=60 ; LO=2.38 S=2.40 SAVE=plus24 python upgrade.py 10 >plus24.log 2>&1;tail -2 plus24.log)
(export VIS=.79313 XI=.637415 MD=min2 IT=60 MD=min1; LO=2.38 S=2.4 SAVE=m1d24 python harmonic.py 10 >m1d24.log 2>&1;tail -2 m1d24.log)
(export VIS=.79313 XI=.637415 MD=min2 IT=60 ; LO=1.975 S=2.1 SAVE=t21 python tensor.py 10 >t21.log 2>&1;tail -2 t21.log;LO=2.7 S=2.8 SAVE=t28 python tensor.py 10 >t28.log 2>&1;tail -2 t28.log)
(export VIS=.79313 XI=.637415 MD=min2 IT=60 IT=90 LOC=6; LO=2.19 S=2.2 SAVE=t22 python tensor.py 10 >t22.log 2>&1;tail -2 t22.log)
(export VIS=.79313 XI=.637415 MD=min2 IT=60 ; LO=2.38 S=2.40 SAVE=t24 python tensor.py 10 >t24.log 2>&1;tail -2 t24.log)
(export VIS=.79313 XI=.637415 MD=min2 IT=60 IT=76 LOC=6; LO=2.1 S=2.20 SAVE=a220 python tensor.py 10 >a220.log 2>&1;tail -2 a220.log;LO=2.20 S=2.25 SAVE=a225 python tensor.py 10 >a225.log 2>&1;tail -2 a225.log;LO=2.25 S=2.30 SAVE=a230 python tensor.py 10 >a230.log 2>&1;tail -2 a230.log)
(export VIS=.79313 XI=.637415 MD=min2 IT=60 IT=76 LOC=6; LO=2.38 S=2.40 SAVE=a240 python tensor.py 10 >a240.log 2>&1;tail -2 a240.log;LO=2.7 S=2.725 SAVE=a2725 python tensor.py 10 >a2725.log 2>&1;tail -2 a2725.log)
(export VIS=.79313 XI=.637415 MD=min2 IT=60 IT=86 LOC=6; LO=2.38 S=2.40 SAVE=c240 python strong.py 10 >c240.log 2>&1;tail -2 c240.log;LO=2.69 S=2.71 SAVE=c271 python strong.py 10 >c271.log 2>&1;tail -2 c271.log)
(export VIS=.79313 XI=.637415 MD=min2 IT=60 IT=90 LOC=6; LO=2.38 S=2.4 SAVE=s1224 python slim.py 12 >s1224.log 2>&1;tail -2 s1224.log)
LO=2.39 S=2.4 RLO=.98 RHI=1 IT=60 SAVE=s241 python spectrum.py 8 >s241.log 2>&1
(export PYTHONPATH=../qutrit-dual-autopsy:$PYTHONPATH XI=.637415 IT=50;for s in 48 60;do A=.$s SAVE=d$s python dual.py 8 >d$s.log 2>&1;tail -2 d$s.log;done)
(export VIS=.79313 XI=.637415 MD=min2 IT=60 PYTHONPATH=../qutrit-dual-autopsy:$PYTHONPATH; LO=2.38 S=2.4 SAVE=du24 python full_dual.py 8 >du24.log 2>&1;tail -2 du24.log)
python moments.py d48 d60 du24
export LOC=6 VIS=.79313 XI=.637415 MD=min2 RNG=3;LO=2.25 S=2.30 python fit.py 10 a230 >fix.log 2>&1;tail -3 fix.log
python pack.py h18 1.56 1.8 cert1
python pack.py h19 1.80 1.90 cert2
python pack.py h195 1.90 1.95 cert3
python pack.py h1975 1.95 1.975 cert4
LOC=4 TENSOR=10 python pack.py t21 1.975 2.1 cert5
LOC=6 TENSOR=10 python pack.py a220 2.1 2.20 cert6 && python3 -IS replay.py cert6.json.gz
LOC=6 TENSOR=10 python pack.py a225 2.20 2.25 cert7 && python3 -IS replay.py cert7.json.gz
LOC=6 TENSOR=10 python pack.py a230_fix 2.25 2.30 cert8 && python3 -IS replay.py cert8.json.gz
python3 -IS coverage.py
