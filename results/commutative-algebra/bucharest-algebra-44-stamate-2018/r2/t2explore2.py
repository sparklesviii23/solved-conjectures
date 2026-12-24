# t2explore2.py ENUMLOG : for type-2 NG non-AS, for each i in B' = {i : delta - n_i in H},
# is h_i = n_i - D a minimal generator?  And which pairs (i,j) have D = n_i - n_j?
import sys, collections
sys.path.insert(0, '../../ALGEBRA-43')
from nsg import NS
C = collections.Counter(); ex = {}
for line in open(sys.argv[1]):
    if not (line.startswith('NG ') and ' t=2 ' in line): continue
    p = line.split(); n = list(map(int, p[1:5])); B = p[9][2:]
    S = NS(n); inH = S.inH
    f, F = map(int, p[8][3:].split(','))
    D = F - f; de = 2 * f - F
    Bp = [i for i in range(4) if inH(de - n[i])]
    sing = tuple((i, (n[i] - D) in n) for i in Bp)
    pairs = tuple((i, j) for i in range(4) for j in range(4) if n[i] - n[j] == D)
    pairs_ok = tuple((i in Bp, j in Bp) for (i, j) in pairs)
    # factorizations of delta: which generators divide delta
    key = (B, tuple(Bp), sing, pairs_ok)
    C[key] += 1; ex.setdefault(key, (n, D, de))
for k, v in sorted(C.items()): print(k, v, ex[k])
