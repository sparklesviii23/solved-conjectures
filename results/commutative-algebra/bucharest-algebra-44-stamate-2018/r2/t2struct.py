# t2struct.py ENUMLOG : checks the proved type-2 statements of answer_r2.md (Section 4) on the census,
# and the type-2 criterion (Theorem G2) on all 4-generated type-2 non-AS semigroups with n4 <= 36.
import sys, itertools
sys.path.insert(0, '../../ALGEBRA-43')
from nsg import NS
from math import gcd
from functools import reduce
bad = 0; cnt = 0
for line in open(sys.argv[1]):
    if not (line.startswith('NG ') and ' t=2 ' in line): continue
    p = line.split(); n = list(map(int, p[1:5])); S = NS(n); inH = S.inH
    f, F = S.PF; D = F - f; de = f - D; ga = de - D; cnt += 1
    ok = inH(de) and de > 0 and inH(ga) and ga > 0 and not inH(D) and not inH(2 * D)
    Bp = [i for i in range(4) if inH(de - n[i])]
    Cs = [i for i in range(4) if inH(n[i] + D)]
    ok &= sorted(Bp + Cs) == [0, 1, 2, 3] and n.index(min(n)) in Cs
    ok &= all(inH(n[i] - D) and not inH(de - (n[i] - D)) for i in Bp)
    ip = min(Bp, key=lambda i: n[i]); q = n.index(n[ip] - D) if (n[ip] - D) in n else None
    ok &= q is not None and q in Cs
    if ok:
        w2 = F + n[q]; r = [i for i in range(4) if i not in (ip, q)]
        ok &= not inH(w2 - n[ip]) and not inH(w2 - n[q]) and inH(w2)
    if not ok: bad += 1; print('FAIL', n)
print(f'type-2 NG non-AS with n4 <= 80: {cnt}; all proved statements hold: {bad == 0}')
# Theorem G2 on all type-2 non-AS 4-generated semigroups with n4 <= 36
tot = agree = 0
for g in itertools.combinations(range(4, 37), 4):
    if reduce(gcd, g) != 1: continue
    S = NS(g)
    if S.e != 4 or S.t != 2 or S.AS(): continue
    f, F = S.PF; D = F - f; tot += 1
    crit = any(g[i] - g[j] == D and all(S.inH(g[k] + D) or S.inH(g[k] - D) for k in range(4) if k not in (i, j))
               for i in range(4) for j in range(4) if i != j)
    agree += (crit == S.NG())
print(f'type-2 non-AS 4-generated with n4 <= 36: {tot}; criterion agrees with NG: {agree}')
