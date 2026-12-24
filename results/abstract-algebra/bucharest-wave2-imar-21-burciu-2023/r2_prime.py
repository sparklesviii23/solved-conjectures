"""Round 2: list ALL fusion subcategories (join-closure of singly generated ones) of the
(G)-failing modular quantum-group categories and test each for modularity (Kac-Peterson
block nondegenerate).  A modular category with no proper nontrivial modular subcategory is
prime.  Usage: python -I r2_prime.py TYPE l1,l2,..."""
import sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
import numpy as np
import r2_scan as R
t = sys.argv[1]
for l in [int(x) for x in sys.argv[2].split(',')]:
    alc, T, pair = R.build(t, l)
    ok, N, nj = R.ring(T)
    n = len(alc)
    subs = {tuple(R.closure([a], N)) for a in range(n)}
    while True:
        new = set(subs)
        L = list(subs)
        for i in range(len(L)):
            for j in range(i + 1, len(L)):
                new.add(tuple(R.closure(list(set(L[i]) | set(L[j])), N)))
        if new == subs:
            break
        subs = new
    mod = [s for s in subs if 1 < len(s) < n and
           np.linalg.svd(T[np.ix_(s, s)], compute_uv=False).min() > 1e-9]
    print(t, l, 'rank', n, 'fusion subcategory ranks', sorted(len(s) for s in subs),
          'proper modular ones', sorted(len(s) for s in mod), flush=True)
