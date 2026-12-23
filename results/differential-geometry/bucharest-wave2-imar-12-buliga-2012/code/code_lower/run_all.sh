#!/bin/sh
# Replay of the lower-bound evidence (about 6 minutes on one core).
set -e
PY="${PY:-python3}"
cd "$(dirname "$0")"
$PY validate.py            # closed-form Heisenberg vs PMP shooting; D1 formula vs FD of shooting
$PY invariants_num.py      # ABB kappa, chi of SU(2) (=1,0) and of the normal-form jets
$PY lower_bound.py 7       # gauge annihilation, rank 3 on the 28-dim weight-1 space, SU(2) class
$PY optimize_const.py su2 3 6      # -> best_config_su2.json
$PY optimize_const.py chiamp 5 6   # -> best_config_chiamp.json
$PY certify_mp.py best_config_su2.json best_config_chiamp.json   # 40-digit recomputation
$PY crosscheck_su2.py      # exact SU(2) distances (code_upper/srdist.py), eps -> 0
$PY sup_D1.py              # boundedness of D1 (identity-map distortion O(eps^2) to first order)
# interval-arithmetic certificate (about 10 s) and its cross-checks
$PY certify_iv.py > certify_iv.log      # -> certificate_iv.json; see certificate.md
$PY check_iv_vs_float.py                # closed-form interval D1 vs 200-point Gauss-Legendre
$PY check_iv_precision.py 30; $PY check_iv_precision.py 100; $PY check_iv_precision.py 60 dec
$PY check_D1_nearcut.py                 # D1 vs FD of PMP shooting on the near-cut pairs
