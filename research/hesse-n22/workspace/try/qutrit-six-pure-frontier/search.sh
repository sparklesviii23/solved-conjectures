#!/bin/bash
set -eo pipefail
source ../qutrit-six-pure-support/environment.sh
export PYTHONPATH=../qutrit-six-pure-extended:$PYTHONPATH
cc -O3 -dynamiclib ../qutrit-anchor-weights/scatter.c -o "$DYLIB"
(export VIS=.79313 XI=.637415 MD=min2 LOC=8 RNG=4 IT=95 HS=6 TYPES=SBRT
LO=2.50 S=2.51 SAVE=d1251 python ../qutrit-six-pure-extended/hankel.py 12 >d1251.log 2>&1)
(export VIS=.79313 XI=.637415 MD=min2 LOC=8 RNG=4 IT=95 HS=6 TYPES=SBRT; LO=2.5 S=2.505 SAVE=d12505 python ../qutrit-six-pure-extended/hankel.py 12 >d12505.log 2>&1;tail -2 d12505.log;LO=2.505 S=2.51 SAVE=d12510 python ../qutrit-six-pure-extended/hankel.py 12 >d12510.log 2>&1;tail -2 d12510.log)
(export VIS=.79313 XI=.637415 MD=min2 LOC=8 RNG=4 IT=145 HS=6 TYPES=SBRT; LO=2.5 S=2.505 SAVE=retry python ../qutrit-six-pure-extended/hankel.py 12 >retry.log 2>&1;tail -2 retry.log)
(export MD=min2 VIS=.79313 XI=.637415 LOC=8 RNG=4 TENSOR=12 COST=2 HS=6 TYPES=SBRT LO=2.5 S=2.505
python ../qutrit-six-pure-extended/fit.py 12 retry > fixretry.log && python ../qutrit-six-pure-extended/pack.py retry_fix 2.5 2.505 retry && python3 -IS ../qutrit-six-pure-extended/replay.py retry.json.gz |tee retryexact.log)
(export MD=min2 VIS=.79313 XI=.637415 LOC=8 RNG=4 TENSOR=12 COST=2 HS=6 TYPES=SBRT LO=2.505 S=2.51
python ../qutrit-six-pure-extended/fit.py 12 d12510 > fix12510.log && python ../qutrit-six-pure-extended/pack.py d12510_fix 2.505 2.51 d12510 && python3 -IS ../qutrit-six-pure-extended/replay.py d12510.json.gz |tee d12510exact.log)
