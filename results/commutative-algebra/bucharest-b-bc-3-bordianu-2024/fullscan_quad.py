# Full-range quadrature scan at q = h(n) for sampled large n: all k in [2, h] outside the window W(n).
# Reports, per module, the minimal decided margin outside W(n), the k-ranges the quadrature could not decide
# (contour unusable: err = inf), and exact signs at sampled k inside those ranges.
# Replay: python -I fullscan_quad.py OUT.jsonl HDFILE n1 n2 ...
import sys, os, json, time
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from quad import ratio_ideal, ratio_quot
from hd_large import MODS, window
from exact1 import beta as beta_exact

def ranges(mask, ks):
    out = []; i = 0
    while i < len(mask):
        if mask[i]:
            j = i
            while j + 1 < len(mask) and mask[j + 1]: j += 1
            out.append([int(ks[i]), int(ks[j])]); i = j + 1
        else: i += 1
    return out

out, hdfile = sys.argv[1], sys.argv[2]
H = {}
for l in open(hdfile):
    d = json.loads(l); H[d['n']] = d
nexact_per_range = 3
for n in map(int, sys.argv[3:]):
    t0 = time.time(); rec = {'n': n}
    for mod in MODS:
        name, cyc, ideal, kap = mod
        h = H[n]['h' + name]
        ks = np.arange(2, h + 1)
        W = window(n, kap); lo, hi = int(W[0]), int(W[-1])
        r, e, _ = (ratio_ideal if ideal else ratio_quot)(n, h, ks, cyc, Ncache=[1024])
        dec = np.isfinite(e) & (np.abs(r) > e)
        outside = (ks < lo) | (ks > hi)
        negdec = ks[dec & (r < 0)]
        rm = np.where(dec & outside, r, np.nan)
        i = int(np.nanargmin(rm)) if np.any(np.isfinite(rm)) else None
        und = ranges(~dec & outside, ks)
        ex = []
        for a, b in und:
            for k in sorted(set(np.linspace(a, b, nexact_per_range).astype(int))):
                bb = beta_exact(n, h, int(k), name); ex.append([int(k), (bb > 0) - (bb < 0)])
        rec[name] = dict(h=h, window=[lo, hi], minout=[int(ks[i]), float(r[i])] if i is not None else None,
                         neg_decided=[int(x) for x in negdec[:10]], undecided=und, exact_samples=ex)
        print(n, name, rec[name]['minout'], 'undecided', und, 'exact', ex, '%.0fs' % (time.time() - t0), flush=True)
    with open(out, 'a') as f: f.write(json.dumps(rec) + '\n')
