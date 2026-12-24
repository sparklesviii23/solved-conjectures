# hdepth of I_n, J_n (path/cycle edge ideals) and S/I_n, S/J_n for large n (arXiv:2411.10844, Conj. 3.17 data).
# For each n and module X: h = max q with beta^q_k >= 0 for all k <= q.  We check
#   pass(n, h):   all k in the binding window W(n) have beta^h_k >= 0,
#   fail(n, h+1): some k in W(n) has beta^{h+1}_k < 0 (witness),
# using contour quadrature (quad.py) with an error estimate; a k whose sign is not decided by the
# estimate is computed exactly (exact1.py, python integers).  The window is
#   W(n) = [kc - w, kc + w], kc = round(kappa_X n), w = ceil(2.5 sqrt(n)) (+ margin for small n),
#   kappa = 0.2393 (I, J), 0.1647 (S/I, S/J).
# k outside W(n): see numerics_large.md (exact full-range checks and full-range quadrature scans).
# Output: one JSON line per n.  Resumable.  Replay: python -I hd_large.py N0 N1 OUT.jsonl [SECONDS]
import sys, json, time, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from quad import ratio_ideal, ratio_quot
from exact1 import beta as beta_exact

MODS = (('I', 0, True, 0.2393), ('J', 1, True, 0.2393), ('SI', 0, False, 0.1647), ('SJ', 1, False, 0.1647))

FAC0 = 1.8   # window half-width / sqrt(n) (2.5 for n <= 13157 in hdL_main.jsonl)

def window(n, kap, fac=FAC0):
    w = int(np.ceil(fac * np.sqrt(n))) + 20
    kc = int(round(kap * n))
    return np.arange(max(2, kc - w), kc + w + 1)

def evaluate(n, q, mod, ks, dqs=None, Ncache=None):
    name, cyc, ideal, kap = mod
    if ideal: r, e, _ = ratio_ideal(n, q, ks, cyc, dqs=dqs, Ncache=Ncache)
    else: r, e, _ = ratio_quot(n, q, ks, cyc, dqs=dqs, Ncache=Ncache)
    return r, e

def classify(n, q, mod, ks, r, e, stop_at_neg=False):
    """sign of beta^q_k for k in ks: +1/-1 (0 = exact zero); undecided ones computed exactly. Returns (signs, n_exact)."""
    s = np.where(r - e > 0, 1, np.where(r + e < 0, -1, 0))
    nex = 0
    if stop_at_neg and np.any(s < 0): return s, nex
    for i in np.nonzero((s == 0) & ~(r - e > 0) & ~(r + e < 0))[0]:
        b = beta_exact(n, q, int(ks[i]), mod[0]); nex += 1
        s[i] = 1 if b > 0 else (-1 if b < 0 else 0)
        if stop_at_neg and s[i] < 0: break
    return s, nex

def passes(n, q, mod, ks, Ncache=None):
    r, e = evaluate(n, q, mod, ks, Ncache=Ncache)
    s, nex = classify(n, q, mod, ks, r, e, stop_at_neg=True)
    return (not np.any(s < 0)), r, e, s, nex

def hdepth_at(n, mod, hp, fac=1.8, Ncache=None):
    """h(n) given h(n-1) = hp.  Returns h, ks, (r, s) at h, (r, s) at h+1, number of exact evaluations."""
    ks = window(n, mod[3], fac)
    R, E = evaluate(n, hp + 1, mod, ks, dqs=(0, 1), Ncache=Ncache)
    res = {}; nex = 0
    def get(d):
        nonlocal nex
        if d not in res:
            if 0 <= d <= 1: r, e = R[d], E[d]
            else: r, e = evaluate(n, hp + 1 + d, mod, ks, Ncache=Ncache)
            s, x = classify(n, hp + 1 + d, mod, ks, r, e, stop_at_neg=True); nex += x
            rm = np.where(np.isfinite(e) & (np.abs(r) > e), r, np.nan)   # margins decided by quadrature
            res[d] = (rm, s, not np.any(s < 0))
        return res[d]
    if get(0)[2]:
        d = 0
        while get(d + 1)[2]: d += 1
    else:
        d = -1
        while not get(d)[2]: d -= 1
    h = hp + 1 + d
    rh, sh, _ = get(d); rf, sf, _ = get(d + 1)
    # the full window at q = h must be classified completely (stop_at_neg only stops on a negative)
    return h, ks, (rh, sh), (rf, sf), nex

def run(N0, N1, out, tlimit):
    t0 = time.time()
    state = {}
    if os.path.exists(out) and os.path.getsize(out) > 0:
        with open(out) as f:
            lines = [l for l in f if l.strip()]
        last = json.loads(lines[-1]); N0 = last['n'] + 1
        for mod in MODS: state[mod[0]] = last['h' + mod[0]]
    else:
        # starting values h(N0-1) from the exact B-BC-1 data
        base = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'B-BC-1')
        for fn in ('hd2000.jsonl', 'hd4000.jsonl'):
            for l in open(os.path.join(base, fn)):
                d = json.loads(l)
                if d['n'] == N0 - 1:
                    for mod in MODS: state[mod[0]] = d['h' + mod[0]]
        assert state, 'no start values'
    f = open(out, 'a')
    Nc = {mod[0]: [1024] for mod in MODS}
    for n in range(N0, N1 + 1):
        rec = {'n': n}
        for mod in MODS:
            name = mod[0]; fac = FAC0
            while True:
                h, ks, (rh, sh), (rf, sf), nexact = hdepth_at(n, mod, state[name], fac, Nc[name])
                L = len(ks); inner = slice(L // 10, L - L // 10)
                negs = np.nonzero(sf < 0)[0]
                # every negative at q = h+1 must lie in the inner 80% of the window, else widen
                if len(negs) and negs.min() >= L // 10 and negs.max() < L - L // 10: break
                fac *= 1.5
                if fac > 20: raise RuntimeError('window too wide at n=%d %s' % (n, name))
            iw = int(np.nanargmin(np.where(sf < 0, rf, np.inf)))
            im = int(np.nanargmin(rh))
            edge = np.r_[0:L // 10, L - L // 10:L]
            rec['h' + name] = int(h)
            rec['w' + name] = [int(ks[iw]), float(rf[iw])]                        # witness k, margin at q = h+1
            rec['s' + name] = [int(ks[negs.min()]), int(ks[negs.max()]), int(len(negs))]  # negatives at q = h+1
            rec['m' + name] = [int(ks[im]), float(rh[im])]                        # minimal margin at q = h
            rec['e' + name] = float(np.nanmin(rh[edge])) if np.any(np.isfinite(rh[edge])) else None                             # minimal margin, window edges, q = h
            rec['x' + name] = int(nexact)                                          # exact fallbacks
            if fac != FAC0: rec['f' + name] = fac
            state[name] = h
        f.write(json.dumps(rec) + '\n'); f.flush()
        if n % 500 == 0: print(n, time.time() - t0, {k: rec[k] for k in ('hI', 'hJ', 'hSI', 'hSJ')}, flush=True)
        if time.time() - t0 > tlimit: print('time limit at n =', n, flush=True); break
    f.close()

if __name__ == '__main__':
    N0, N1, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    tl = float(sys.argv[4]) if len(sys.argv) > 4 else 1500
    run(N0, N1, out, tl)
