# Exact check of the closest calls in hdL_main.jsonl (n > 13157): smallest quadrature margin at q = h
# and smallest |margin| of the witness at q = h+1, per module.  Replay: python -I verify_tight.py
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from exact1 import beta
D = {}
best = {}
for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'hdL_main.jsonl')):
    d = json.loads(l)
    if d['n'] <= 13157: continue
    for X in ('I', 'J', 'SI', 'SJ'):
        for key, val in (('m', d['m' + X][1]), ('w', abs(d['w' + X][1]))):
            if (X, key) not in best or val < best[(X, key)][0]: best[(X, key)] = (val, d)
for (X, key), (val, d) in sorted(best.items()):
    n, h = d['n'], d['h' + X]
    q, k = (h, d['m' + X][0]) if key == 'm' else (h + 1, d['w' + X][0])
    b = beta(n, q, k, X)
    print('%s %s n=%d q=%d k=%d quadrature margin %.3e exact sign %+d' % (X, 'min margin at h' if key == 'm' else 'witness at h+1', n, q, k, d[key + X][1], (b > 0) - (b < 0)))
