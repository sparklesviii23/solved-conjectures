# lemmaG.py : test of Lemma G (any embedding dimension): if H is nearly Gorenstein and not almost
# symmetric, let C = {i : n_i + F - f' in H for all f' in PF}; then C != all, and for the smallest
# generator n_i outside C there are f in PF\{F} and j in C with F - f = n_i - n_j.
# Mode 1: ENUMLOG (4-generated census).  Mode 2: 'rand K COUNT MAXGEN SEED' random K-generated.
import sys, random
sys.path.insert(0, '../../ALGEBRA-43')
from nsg import NS
from math import gcd
from functools import reduce
def test(S):
    P, F, g = S.PF, S.F, S.gens
    C = [n for n in g if all(S.inH(n + F - fp) for fp in P)]
    out = [n for n in g if n not in C]
    if not out: return 'C=all'
    ni = min(out)
    for f in P:
        if f == F: continue
        if all(S.inH(ni + f - fp) for fp in P):
            h = ni - (F - f)
            if h in C: return 'ok'
    return 'FAIL'
res = {}
if sys.argv[1] != 'rand':
    for line in open(sys.argv[1]):
        if not line.startswith('NG '): continue
        S = NS(list(map(int, line.split()[1:5]))); r = test(S); res[r] = res.get(r, 0) + 1
else:
    K, cnt, mx, seed = map(int, sys.argv[2:6]); random.seed(seed); seen = 0; tried = 0
    while seen < cnt and tried < 10**7:
        tried += 1
        g = sorted(random.sample(range(3, mx), K))
        if reduce(gcd, g) != 1: continue
        S = NS(g)
        if S.e != K or not S.NG() or S.AS(): continue
        seen += 1; r = test(S); res[r] = res.get(r, 0) + 1
    print('random', K, 'generated NG non-AS tested:', seen, 'tries', tried)
print(res)
