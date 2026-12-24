# Exact hdepth of I_n, S/I_n (path) and J_n, S/J_n (cycle), arXiv:2411.10844, Section 3.
# B_n(t) := (1-t)^n H(t) (polynomial, deg <= n). beta^q_k = [t^k] B_n(t)/(1-t)^(n-q), k <= q.
# Path: B^{S/I}_n = (1-t)B_{n-1} + t(1-t)B_{n-2}, B_0 = B_1 = 1 (from I(P_n) = I(P_{n-1}) + u I(P_{n-2}), u = t/(1-t)).
# Cycle: B^{S/J}_n = (1-t)B^{S/I}_{n-1} + t(1-t)^2 B^{S/I}_{n-3} (I(C_n) = I(P_{n-1}) + u I(P_{n-3})).
# Ideals: B^{I} = 1 - B^{S/I}, B^{J} = 1 - B^{S/J} (since (1-t)^n (1+u)^n = 1).
# hdepth = max q with beta^q_k >= 0 for all k <= q; found by descending q from n (beta^{q-1} = prefix sums of beta^q).
# Replay: python3 -I hd_fast.py NMIN NMAX OUT.jsonl
import sys, json
from itertools import accumulate
from fractions import Fraction
from math import comb

def mul1mt(P):  # (1-t)P
    return [a - b for a, b in zip(P + [0], [0] + P)]
def shift(P, s): return [0]*s + P
def addp(P, Q):
    L = max(len(P), len(Q)); P = P + [0]*(L-len(P)); Q = Q + [0]*(L-len(Q))
    return [a + b for a, b in zip(P, Q)]
def one_minus(P): R = [-x for x in P]; R[0] += 1; return R
def pad(P, n): return (P + [0]*(n+1-len(P)))[:n+1]

def descend(B, n, qstop):
    """beta^q for q = n down; return (hdepth, dict of beta^q for q in {hdepth, hdepth+1, qstop})."""
    beta = pad(B, n); q = n; h = None; keep = {}
    while True:
        cur = beta[:q+1]
        if h is None and min(cur) >= 0:
            h = q
        if q in (qstop,) or (h is not None and q == h) or (h is None) and False: pass
        keep[q] = cur
        if h is not None and q <= qstop: break
        if q == 0:
            if h is None: h = 0
            break
        beta = list(accumulate(cur[:q]))  # beta^{q-1}_k = sum_{i<=k} beta^q_i, k <= q-1
        q -= 1
        # drop memory of large q
        for qq in [x for x in keep if x > q + 2 and x != qstop and (h is None or x > h + 1)]: del keep[qq]
    return h, keep

def ratio_profile(beta, n, q, kmin):
    m = n - q; best = None; bk = None
    c = 1  # C(m+k-1, k) at k=0
    for k in range(0, q+1):
        if k > 0: c = c * (m + k - 1) // k
        if k >= kmin:
            r = Fraction(beta[k], c)
            if best is None or r < best: best, bk = r, k
    return bk, best

def firstneg(b):
    for k, x in enumerate(b):
        if x < 0: return k
    return None

if __name__ == '__main__':
    N0, N1, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    BSI = {0: [1], 1: [1]}
    for n in range(2, N1+1):
        BSI[n] = addp(mul1mt(BSI[n-1]), shift(mul1mt(BSI[n-2]), 1))
    f = open(out, 'w')
    for n in range(max(N0, 3), N1+1):
        bsi = BSI[n]
        bsj = addp(mul1mt(BSI[n-1]), shift(mul1mt(mul1mt(BSI[n-3] if n >= 3 else [1])), 1))
        rec = {'n': n}
        for name, B, qs, kmin in (('I', one_minus(bsi), (2*n+1)//3, 2), ('SI', bsi, (n+2)//3, 0),
                                  ('J', one_minus(bsj), (2*n)//3, 2), ('SJ', bsj, (n+2)//3, 0)):
            h, keep = descend(B, n, qs)
            rec['h'+name] = h
            if h < n and (h+1) in keep:
                rec['fn'+name] = firstneg(keep[h+1])   # first failing k at q = h+1
            if qs in keep:
                bk, r = ratio_profile(keep[qs], n, qs, kmin)
                rec['rk'+name] = bk; rec['r'+name] = float(r); rec['ok'+name] = min(keep[qs]) >= 0
        f.write(json.dumps(rec) + '\n'); f.flush()
        if n % 100 == 0: print(n, rec, flush=True)
        if n >= 4: del BSI[n-4]
