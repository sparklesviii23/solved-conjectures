# fam2r.py LO N ENUMLOGS... : like fam2.py, restricted to LO <= max generator <= N; generate families F1 (Betti 1,4,5,2) and F2 (Betti 1,5,6,2) with all
# generators <= N and compare with the enumerated type-2 NG non-AS semigroups (n4 <= N).
import sys
from math import gcd
from functools import reduce
LO, N, logs = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3:]
E = {'1,4,5,2': set(), '1,5,6,2': set()}
for line in (l for lg in logs for l in open(lg)):
    if line.startswith('NG ') and ' t=2 ' in line:
        p = line.split(); E[p[9][2:]].add(tuple(map(int, p[1:5])))
def F1(N):
    out = {}
    for al3 in range(1, N):
        for be3 in range(1, N):
            if min(al3, be3) != 1: continue
            if al3 + 2 * be3 > N: break
            for al4 in range(1, N):
                for be4 in range(1, N):
                    if min(al4, be4) != 1: continue
                    gp = al3 * al4 + al3 * be4 + be3 * be4
                    if 2 * gp > N: break
                    for a in range(2, N // gp + 1):
                        for b in range(2, N // gp + 1):
                            n = (b * gp, a * gp, (a + b) * al4 + a * be4, b * (al3 + be3) + a * be3)
                            if max(n) > N or max(n) < LO or reduce(gcd, n) != 1: continue
                            out.setdefault(tuple(sorted(n)), (a, b, al3, be3, al4, be4))
    return out
def F2(N):
    out = {}
    for a in range(1, N):
        for e in range(1, N):
            for f in range(2, N):
                n2 = (a + 1) * (e + 1) + f
                if n2 > N: break
                for b in range(1, N // (e + f + 1) + 1):
                    for c in range(1, N // (f + 1) + 1):
                        n1 = b * (e + f + 1) + c * (f + 1) + f
                        n3 = f * (a * b + a * c + a + c + 1) + c * (a + 1)
                        n4 = (e + 1) * (1 + a + a * b + a * c) + c * e
                        n = (n1, n2, n3, n4)
                        if max(n) > N or max(n) < LO or reduce(gcd, n) != 1: continue
                        out.setdefault(tuple(sorted(n)), (a, b, c, e, f))
    return out
for name, fam, key in (('F1', F1(N), '1,4,5,2'), ('F2', F2(N), '1,5,6,2')):
    S = set(fam)
    print(f'{name}: family members with max gen <= {N}: {len(S)}; enumerated class (1,{key[2:]}): {len(E[key])};'
          f' family-not-enumerated: {len(S - E[key])}; enumerated-not-in-family: {len(E[key] - S)}')
    for x in sorted(S - E[key])[:5]: print('  extra', x, fam[x])
    for x in sorted(E[key] - S)[:5]: print('  missing', x)
