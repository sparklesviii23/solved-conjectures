# Is h(n) = floor(c n + d) on [n0, N] for some real c, d?  LP feasibility (maximize slack). Replay: python3 -I beatty.py hd2000.jsonl [hd4000.jsonl]
import json, sys, numpy as np
from scipy.optimize import linprog
R = [json.loads(l) for f in sys.argv[1:] for l in open(f)]
for key in ('I', 'J', 'SI', 'SJ'):
    for n0 in (3, 50, 200, 500):
        S = [r for r in R if r['n'] >= n0]
        # variables c, d, s: h <= c n + d - s, c n + d + s <= h + 1 ; maximize s
        A = []; b = []
        for r in S:
            n, h = r['n'], r['h'+key]
            A.append([-n, -1, 1]); b.append(-h)
            A.append([n, 1, 1]); b.append(h + 1)
        res = linprog([0, 0, -1], A_ub=A, b_ub=b, bounds=[(0, 1), (-50, 50), (None, None)], method='highs')
        c, d, s = res.x
        print(key, 'n>=%d' % n0, 'best slack %.5f' % s, 'c=%.7f d=%.4f' % (c, d), 'FEASIBLE' if s >= 0 else 'infeasible')
