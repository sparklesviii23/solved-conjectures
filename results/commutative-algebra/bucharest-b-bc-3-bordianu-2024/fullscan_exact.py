# Exact full-range check (all k <= q, python integers) at sampled n, B-BC-1 method (hd_fast.descend).
# For each module: exact h(n), whether all negatives at q = h+1 lie in the window W(n) of hd_large.py,
# and the minimal normalised margin at q = h outside W(n):
#   ideals: beta/C(n-q+k-1,k);  quotients: beta_k / sqrt(|beta_{k-20} beta_{k+20}|) (local dip).
# Replay: python -I fullscan_exact.py OUT.jsonl n1 n2 ...
import sys, os, json, time
from math import log
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'B-BC-1'))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hd_fast import mul1mt, shift, addp, one_minus, pad
from itertools import accumulate

def descend(B, n, qstop=None):
    """beta^q for q = n downwards until all entries >= 0; returns (h, {h: beta^h, h+1: beta^{h+1}})."""
    beta = pad(B, n); q = n; prev = None
    while True:
        cur = beta[:q + 1]
        if min(cur) >= 0: return q, {q: cur, q + 1: prev}
        prev = cur; beta = list(accumulate(cur[:q])); q -= 1
from hd_large import MODS, window
import numpy as np

def lg(x):
    x = abs(x)
    if x == 0: return -np.inf
    b = x.bit_length(); s = max(0, b - 60); return log(x >> s) + s * log(2)

out = sys.argv[1]
for n in map(int, sys.argv[2:]):
    t0 = time.time()
    P2, P1 = [1], [1]          # B_{j-2}, B_{j-1}
    hist = {0: [1], 1: [1]}
    for j in range(2, n + 1):
        hist[j] = addp(mul1mt(hist[j - 1]), shift(mul1mt(hist[j - 2]), 1))
        if j >= 4: hist.pop(j - 4, None)
    bsi = hist[n]; bsj = addp(mul1mt(hist[n - 1]), shift(mul1mt(mul1mt(hist[n - 3])), 1))
    del hist
    rec = {'n': n}
    for mod, B, qs in ((MODS[0], one_minus(bsi), (2 * n + 1) // 3), (MODS[1], one_minus(bsj), (2 * n) // 3),
                       (MODS[2], bsi, (n + 2) // 3), (MODS[3], bsj, (n + 2) // 3)):
        name = mod[0]
        h, keep = descend(B, n, qs)
        b = keep[h]; b1 = keep[h + 1]
        W = window(n, mod[3]); lo, hi = int(W[0]), int(W[-1])
        neg1 = [k for k, x in enumerate(b1) if x < 0]
        m = n - h
        if mod[2]:
            lc = 0.0; best = (np.inf, None)
            for k in range(0, h + 1):
                if k > 0: lc += log((m + k - 1) / k)
                if lo <= k <= hi or k < 2: continue
                r = np.sign(b[k]) * np.exp(lg(b[k]) - lc)
                if r < best[0]: best = (float(r), k)
        else:
            L = [lg(x) for x in b]; best = (np.inf, None)
            for k in range(20, h + 1 - 20):
                if lo <= k <= hi: continue
                r = np.sign(b[k]) * np.exp(L[k] - 0.5 * (L[k - 20] + L[k + 20]))
                if r < best[0]: best = (float(r), k)
        rec['h' + name] = h
        rec['neg1' + name] = [min(neg1), max(neg1), len(neg1)] if neg1 else None
        rec['win' + name] = [lo, hi]
        rec['inside' + name] = bool(neg1) and lo <= min(neg1) and max(neg1) <= hi
        rec['minout' + name] = list(best)
        rec['allpos' + name] = bool(min(b) >= 0)   # True certifies q = h exactly (all k <= h)
        print(n, name, h, rec['neg1' + name], rec['win' + name], best, '%.0fs' % (time.time() - t0), flush=True)
    with open(out, 'a') as f: f.write(json.dumps(rec) + '\n')
