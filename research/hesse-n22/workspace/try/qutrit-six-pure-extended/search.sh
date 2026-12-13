#!/bin/bash
# Optional numerical replays, in a separate workspace copy with NumPy and SciPy.
set -eo pipefail
source ../qutrit-six-pure-support/environment.sh
(export VIS=.79313 XI=.637415 MD=min2 IT=60 IT=74 LOC=6; LO=2.38 S=2.40 SAVE=cc240 python cost_kernel.py 10 >cc240.log 2>&1;tail -2 cc240.log;LO=2.30 S=2.33 SAVE=cc233 python cost_kernel.py 10 >cc233.log 2>&1;tail -2 cc233.log)
(export VIS=.79313 XI=.637415 MD=min2 IT=60 LOC=6 IT=75; LO=2.38 S=2.4 SLO=0 SBOUND=3 SAVE=pc3 python price.py 10 >pc3.log 2>&1;tail -2 pc3.log;LO=2.38 S=2.4 SLO=3 SBOUND=5 SAVE=pc5 python price.py 10 >pc5.log 2>&1;tail -2 pc5.log;LO=2.38 S=2.4 SLO=5 SBOUND=14 SAVE=pc14 python price.py 10 >pc14.log 2>&1;tail -2 pc14.log)
(export VIS=.79313 XI=.637415 MD=min2 IT=60 IT=85 LOC=8 RNG=4; LO=2.38 S=2.4 SAVE=d1224 python tensor.py 12 >d1224.log 2>&1;tail -2 d1224.log)
(export VIS=.79313 XI=.637415 MD=min2 IT=60 IT=80 LOC=8 RNG=4; LO=2.33 S=2.38 SAVE=d1238 python tensor.py 12 >d1238.log 2>&1;tail -2 d1238.log)
(export VIS=.79313 XI=.637415 MD=min2 IT=60 LOC=6 MC=1 IT=75; LO=2.38 S=2.4 SAVE=mb24 python matrixcap.py 10 >mb24.log 2>&1;tail -2 mb24.log;LO=2.48 S=2.5 SAVE=mb25 python matrixcap.py 10 >mb25.log 2>&1;tail -2 mb25.log)
(export VIS=.79313 XI=.637415 MD=min2 IT=60 LOC=6 MC=1 IT=65; LO=2.38 S=2.4 SAVE=obs24 python dual.py 10 >obs24.log 2>&1;tail -2 obs24.log;LO=2.68 S=2.7 SAVE=obs27 python dual.py 10 >obs27.log 2>&1;tail -2 obs27.log)
(export VIS=.79313 XI=.637415 MD=min2 IT=60 LOC=6 IT=75 HS=6 TYPES=SBRT; LO=2.38 S=2.4 SAVE=hk24 python hankel.py 10 >hk24.log 2>&1;tail -2 hk24.log;LO=2.48 S=2.5 SAVE=hk25 python hankel.py 10 >hk25.log 2>&1;tail -2 hk25.log)
(export VIS=.79313 XI=.637415 MD=min2 IT=60 LOC=6 IT=75 HS=6 TYPES=SBR; LO=2.47 S=2.5 SLO=5 SBOUND=5.5 SAVE=hk5 python hankel.py 10 >hk5.log 2>&1;tail -2 hk5.log;LO=2.47 S=2.5 SLO=7 SBOUND=17 SAVE=hk7 python hankel.py 10 >hk7.log 2>&1;tail -2 hk7.log;LO=2.68 S=2.7 SLO=5 SBOUND=5.5 SAVE=hk527 python hankel.py 10 >hk527.log 2>&1;tail -2 hk527.log)
(export VIS=.79313 XI=.637415 MD=min2 IT=60 LOC=6 IT=75 HS=6 TYPES=SBRT; LO=2.48 S=2.5 SAVE=hh25 python hprice.py 10 >hh25.log 2>&1;tail -2 hh25.log;LO=2.68 S=2.7 SAVE=hh27 python hprice.py 10 >hh27.log 2>&1;tail -2 hh27.log;LO=2.83 S=2.871 SAVE=hh287 python hprice.py 10 >hh287.log 2>&1;tail -2 hh287.log)
(export VIS=.79313 XI=.637415 MD=min2 LOC=6 TENSOR=10 COST=1 LO=2.30 S=2.33;python fit.py 10 cc233 >fix233.log 2>&1 && python pack.py cc233_fix 2.30 2.33 cc233;tail -2 fix233.log)
(export MD=min2 VIS=.79313 XI=.637415 LOC=8 RNG=4 TENSOR=12 COST=0 ; export LO=2.38 S=2.4; python fit.py 12 d1224 >fixd1224.log 2>&1 && python pack.py d1224_fix 2.38 2.4 d1224 && python3 -IS replay.py d1224.json.gz |tee d1224exact.log; tail -2 fixd1224.log)
(export MD=min2 VIS=.79313 XI=.637415 LOC=8 RNG=4 TENSOR=12 COST=0 ; export LO=2.33 S=2.38; python fit.py 12 d1238 >fixd1238.log 2>&1 && python pack.py d1238_fix 2.33 2.38 d1238 && python3 -IS replay.py d1238.json.gz |tee d1238exact.log; tail -2 fixd1238.log)
(export MD=min2 VIS=.79313 XI=.637415 LOC=6 RNG=3 TENSOR=10 COST=2 HS=6 TYPES=SBRT ; export LO=2.38 S=2.4; python fit.py 10 hk24 >fixhk24.log 2>&1 && python pack.py hk24_fix 2.38 2.4 hk24 && python3 -IS replay.py hk24.json.gz |tee hk24exact.log; tail -2 fixhk24.log)
python3 -IS coverage.py
python3 -IS audit.py
