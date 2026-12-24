# Verify the cut decomposition of m^k (tight n=(k+1)(d-1)+1) in the full polynomial ring up to degree D:
# every monomial a with |a| >= k has exactly one representation a = w + beta with
#   |w| = k - j (0 <= j <= k), beta supported on G(w) (cycle-lemma good starts of (d-1)w - 1, |G(w)| = d + j(d-1)),
#   and, if j >= 1, supp(beta) meets every set of d-1 cyclically consecutive elements of G(w);
# and monomials with |a| < k have none.
import itertools, sys
k, d, D = map(int, sys.argv[1:4]); n = (k + 1) * (d - 1) + 1
def good(w):
    c = [(d - 1) * x - 1 for x in w]; S = sum(c); G = []
    for s in range(n):
        p = 0; ok = True
        for m in range(n - 1):
            p += c[(s + m) % n]
            if p <= S: ok = False; break
        if ok: G.append(s)
    return G
def comps(n, s):
    if n == 0:
        if s == 0: yield ()
        return
    for a in range(s + 1):
        for r in comps(n - 1, s - a): yield (a,) + r
Gc = {}
for e in range(k + 1):
    for w in comps(n, e):
        G = good(w); assert len(G) == d + (k - e) * (d - 1), (w, G)
        Gc[w] = G
def ok_beta(G, beta, j):
    if any(beta[i] and i not in G for i in range(n)): return False
    if j == 0: return True
    r = len(G); sup = [beta[G[t]] > 0 for t in range(r)]
    # every cyclic window of d-1 consecutive positions of G contains a support point
    for t in range(r):
        if not any(sup[(t + s) % r] for s in range(d - 1)): return False
    return True
bad = 0; tot = 0
for s in range(0, D + 1):
    for a in comps(n, s):
        cnt = 0
        for w in itertools.product(*[range(x + 1) for x in a]):
            e = sum(w)
            if e > k: continue
            beta = tuple(a[i] - w[i] for i in range(n))
            if ok_beta(Gc[w], beta, k - e): cnt += 1
        tot += 1
        if (s >= k and cnt != 1) or (s < k and cnt != 0): bad += 1
print(f"k={k} d={d} n={n} degrees<= {D}: monomials {tot}, failures {bad}")
