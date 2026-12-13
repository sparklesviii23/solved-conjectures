#!/bin/bash
set -eo pipefail
source ../qutrit-six-pure-support/environment.sh
export PYTHONPATH=../qutrit-six-pure-extended:$PYTHONPATH
cc -O3 -dynamiclib ../qutrit-anchor-weights/scatter.c -o "$DYLIB"
python transfers.py bridge 8
(export VIS=.79313 XI=.637415 MD=min2 LOC=6 IT=75 HS=6 TYPES=SBRT; LO=2.48 S=2.5 PRICE=0.079 PMAX=0.32 SAVE=m32 python fixed.py 10 >m32.log 2>&1;tail -2 m32.log;LO=2.48 S=2.5 PRICE=0.32 PMAX=0.55 SAVE=m55 python fixed.py 10 >m55.log 2>&1;tail -2 m55.log;LO=2.48 S=2.5 PRICE=0.55 PMAX=1 SAVE=m1 python fixed.py 10 >m1.log 2>&1;tail -2 m1.log)
(export VIS=.79313 XI=.637415 MD=min2 LOC=6 IT=75 HS=6 TYPES=SBRT; LO=2.48 S=2.5 SAVE=br25 python bridge.py 10 8 >br25.log 2>&1;tail -2 br25.log;LO=2.68 S=2.7 SAVE=br27 python bridge.py 10 8 >br27.log 2>&1;tail -2 br27.log)
(export VIS=.79313 XI=.637415 MD=min2 LOC=8 RNG=4 IT=80 HS=6 TYPES=SBRT; LO=2.4 S=2.45 SAVE=d1245 python ../qutrit-six-pure-extended/hankel.py 12 >d1245.log 2>&1;tail -2 d1245.log)
(export VIS=.79313 XI=.637415 MD=min2 LOC=8 RNG=4 IT=80 HS=6 TYPES=SBRT; LO=2.45 S=2.47 SAVE=d1247 python ../qutrit-six-pure-extended/hankel.py 12 >d1247.log 2>&1;tail -2 d1247.log)
(export VIS=.79313 XI=.637415 MD=min2 LOC=8 RNG=4 IT=80 HS=6 TYPES=SBRT; LO=2.45 S=2.5 SAVE=d1250 python ../qutrit-six-pure-extended/hankel.py 12 >d1250.log 2>&1;tail -2 d1250.log)
(export VIS=.79313 XI=.637415 MD=min2 LOC=8 RNG=4 IT=95 HS=6 TYPES=SBRT; LO=2.47 S=2.49 SAVE=d1249 python ../qutrit-six-pure-extended/hankel.py 12 >d1249.log 2>&1;tail -2 d1249.log)
(export VIS=.79313 XI=.637415 MD=min2 LOC=8 RNG=4 IT=95 HS=6 TYPES=SBRT; LO=2.49 S=2.5 SAVE=d12half python ../qutrit-six-pure-extended/hankel.py 12 >d12half.log 2>&1;tail -2 d12half.log)
(export MD=min2 VIS=.79313 XI=.637415 LOC=8 RNG=4 TENSOR=12 COST=2 HS=6 TYPES=SBRT LO=2.4 S=2.45
python ../qutrit-six-pure-extended/pack.py d1245 2.4 2.45 d1245 && python3 -IS ../qutrit-six-pure-extended/replay.py d1245.json.gz |tee d1245exact.log)
(export MD=min2 VIS=.79313 XI=.637415 LOC=8 RNG=4 TENSOR=12 COST=2 HS=6 TYPES=SBRT LO=2.45 S=2.47
python ../qutrit-six-pure-extended/pack.py d1247 2.45 2.47 d1247 && python3 -IS ../qutrit-six-pure-extended/replay.py d1247.json.gz |tee d1247exact.log)
(export MD=min2 VIS=.79313 XI=.637415 LOC=8 RNG=4 TENSOR=12 COST=2 HS=6 TYPES=SBRT LO=2.47 S=2.49
python ../qutrit-six-pure-extended/fit.py 12 d1249 > fix1249.log && python ../qutrit-six-pure-extended/pack.py d1249_fix 2.47 2.49 d1249 && python3 -IS ../qutrit-six-pure-extended/replay.py d1249.json.gz |tee d1249exact.log)
(export MD=min2 VIS=.79313 XI=.637415 LOC=8 RNG=4 TENSOR=12 COST=2 HS=6 TYPES=SBRT LO=2.49 S=2.5
python ../qutrit-six-pure-extended/fit.py 12 d12half > fixhalf.log && python ../qutrit-six-pure-extended/pack.py d12half_fix 2.49 2.5 d12half && python3 -IS ../qutrit-six-pure-extended/replay.py d12half.json.gz |tee d12halfexact.log)
