# Sanity check of Proposition 5 (generators of degree >= n-2): all 1-dimensional complexes G on [n] (any vertex
# set V, any edge set on V), D = Alexander dual of G, printed for `sdm batch`.  Replay: python -I graphdual.py N | ./sdm batch
import sys, itertools
N = int(sys.argv[1])
for n in range(3, N + 1):
    full = (1 << n) - 1
    for V in range(1 << n):
        vs = [v for v in range(n) if V >> v & 1]
        E = list(itertools.combinations(vs, 2))
        for em in range(1 << len(E)):
            G = {0} | {1 << v for v in vs} | {(1 << a) | (1 << b) for i, (a, b) in enumerate(E) if em >> i & 1}
            if full in G: continue
            D = [full & ~T for T in range(1 << n) if T not in G]
            Ds = set(D)
            fac = [T for T in D if not any((T | 1 << v) in Ds for v in range(n) if not T >> v & 1)]
            print(n, " ".join("%x" % f for f in fac))
