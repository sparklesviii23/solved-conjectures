#!/bin/sh
# Replay for proof_all_n.md.  PY=/path/to/python sh verify_all_n.sh [part1|full]
#   default: certificates for n >= 1e5 (ideals) and the check of the stored exact data (a few minutes)
#   part1:   also runs asym/verify_part1.sh, the certificates of proof_part1_all_n.md (part (1) for n > 1e5; about 6 min)
#   full:    part1, and also recomputes the exact data for n <= 1e5 (about 80 min for "high", 50 min for "low", 1 core each)
set -e
cd "$(dirname "$0")"
PY=${PY:-python3}
cc -O2 -o hd_chain2 hd_chain2.c -I/opt/homebrew/include -L/opt/homebrew/lib -lgmp -lm
cc -O2 -o hd_chain hd_chain.c -I/opt/homebrew/include -L/opt/homebrew/lib -lgmp
if [ "$1" = full ]; then
  ./hd_chain2 high 100000 data/high_1e5.jsonl 2> data/high_1e5.log
  ./hd_chain2 low 100000 data/low_1e5.jsonl 2> data/low_1e5.log
fi
echo '== exact data: agreement with B-BC-1 (n <= 3019), claims (1), (2) for 5 <= n <= 1e5'
$PY -I compare_chain.py data/high_1e5.jsonl data/low_1e5.jsonl
echo '== cross-check of the fast program against the plain exact program, n <= 6000'
./hd_chain high 6000 /tmp/hdc_h.jsonl 2>/dev/null; ./hd_chain low 6000 /tmp/hdc_l.jsonl 2>/dev/null
$PY -I - <<'PYEOF'
import json
for a, b in (('/tmp/hdc_h.jsonl', 'data/high_1e5.jsonl'), ('/tmp/hdc_l.jsonl', 'data/low_1e5.jsonl')):
    A = [json.loads(l) for l in open(a)]; B = {r['n']: r for r in map(json.loads, open(b))}
    assert all(B[r['n']] == r for r in A), a
    print('  %s: %d rows identical' % (b, len(A)))
PYEOF
cd asym
echo '== tangency enclosures';                 $PY -B krawczyk.py > krawczyk.log; cmp krawczyk_ideal.txt ../../B-BC-3/krawczyk_ideal.txt && echo '  identical to B-BC-3'
echo '== R1 (ideals, n >= 1e5)';              $PY -B r1x_ideal.py
echo '== R2 (ideals, n >= 1e5)';              $PY -B r2_cert.py | tail -2
echo '== R3 boxes, then explicit O(1)';      $PY -B r3_cert.py > r3.log; tail -2 r3.log; $PY -B r3x_ideal.py
echo '== R4: explicit Lemma 5x, envelope, (P_I), (P_J), (N_J), (N_I)'; $PY -B r4x_ideal.py | tail -4
echo '== R4 final step in interval arithmetic'; $PY -B ../check_all_n/r4x_iv.py | tail -1
echo '== quotients: R1, R2 for n >= 1e5 (small k; the rest of part (1) is asym/verify_part1.sh)'; $PY -B qr2x_cert.py | tail -1
if [ "$1" = part1 ] || [ "$1" = full ]; then
  echo '== part (1) for n > 1e5: asym/verify_part1.sh (proof_part1_all_n.md)'; PY=$PY sh verify_part1.sh | tail -1
else
  echo '   (part (1) for n > 1e5: run  PY=... sh asym/verify_part1.sh  or  sh verify_all_n.sh part1, about 6 min)'
fi
echo 'verify_all_n.sh: OK'
