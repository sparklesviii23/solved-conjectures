# Real crossings q*(n) for the four modules: q*(n) = sup{q real : beta^q_k >= 0 for all integer k in W(n)},
# beta^q_k extended to real q by the u-form (quad.py).  Found between h(n) and h(n)+1 by the Illinois
# (regula falsi) method on F(q) = min_k margin_k(q); |F| error <= the quadrature error estimate.
# Replay: python -I crossing_large.py OUT.jsonl n1 n2 ...   (h(n) read from hdL_*.jsonl or computed)
import sys, os, json, time
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from quad import ratio_ideal, ratio_quot
from hd_large import MODS, window, passes

def F(n, q, mod, ks):
    name, cyc, ideal, kap = mod
    r, e, _ = (ratio_ideal if ideal else ratio_quot)(n, q, ks, cyc)
    r = np.where(np.isfinite(e), r, np.inf)      # k where the contour is unusable are left out (small n only)
    i = int(np.argmin(r))
    return float(r[i]), int(ks[i]), float(e[i])

def find_h(n, mod, ks, guess):
    q = guess
    ok, *_ = passes(n, q, mod, ks)
    if ok:
        while passes(n, q + 1, mod, ks)[0]: q += 1
    else:
        while True:
            q -= 1
            if passes(n, q, mod, ks)[0]: break
    return q

def qstar(n, mod, h, ks, xtol=1e-9, maxit=60):
    a, b = float(h), float(h + 1)
    fa = F(n, a, mod, ks)[0]; fb = F(n, b, mod, ks)[0]
    assert fa >= 0 > fb, (n, mod[0], h, fa, fb)
    side = 0
    for it in range(maxit):
        c = (a * fb - b * fa) / (fb - fa)
        if not (a < c < b): c = 0.5 * (a + b)
        fc, kc, ec = F(n, c, mod, ks)
        if fc >= 0:
            a, fa = c, fc
            if side == +1: fb /= 2
            side = +1
        else:
            b, fb = c, fc
            if side == -1: fa /= 2
            side = -1
        if b - a < xtol: break
    # sanity: F < 0 on a grid of (q*, h+1]
    grid_ok = all(F(n, x, mod, ks)[0] < 0 for x in np.linspace(b, h + 1, 6)[1:])
    return 0.5 * (a + b), b - a, kc, grid_ok, it + 1

CQ = {'I': 0.78424, 'J': 0.78424, 'SI': 0.438199, 'SJ': 0.438199}
if __name__ == '__main__':
    out = sys.argv[1]; args = sys.argv[2:]
    HK = {}
    if args and args[0].endswith('.jsonl'):      # optional h(n) source (hd_large.py output)
        for fn in args[0].split(','):
            for l in open(fn):
                d = json.loads(l); HK[d['n']] = d
        args = args[1:]
    ns = []
    for a in args:
        if ':' in a:
            a0, a1 = map(int, a.split(':')); ns += list(range(a0, a1 + 1))
        else: ns.append(int(a))
    done = set()
    if os.path.exists(out):
        for l in open(out): done.add(json.loads(l)['n'])
    f = open(out, 'a'); t0 = time.time()
    for n in ns:
        if n in done: continue
        rec = {'n': n}
        for mod in MODS:
            name = mod[0]
            w = int(np.ceil(1.5 * np.sqrt(n))) + 20; kc = int(round(mod[3] * n))
            ks = np.arange(max(2, kc - w), kc + w + 1)
            h = find_h(n, mod, ks, HK[n]['h' + name] if n in HK else int(CQ[name] * n + 0.3))
            qs, wid, kb, gok, its = qstar(n, mod, h, ks)
            rec['h' + name] = h; rec['q' + name] = qs; rec['k' + name] = kb; rec['g' + name] = gok
        f.write(json.dumps(rec) + '\n'); f.flush()
        print(n, '%.1f' % (time.time() - t0), {k: rec[k] for k in rec if k[0] in 'q'}, flush=True)
