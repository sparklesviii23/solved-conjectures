# t2explore.py ENUMLOG : statistics of the canonical data (D, delta, gamma, B') for type-2 NG non-AS.
import sys, collections
sys.path.insert(0, '../../ALGEBRA-43')
from nsg import NS
C = collections.Counter(); ex = {}
for line in open(sys.argv[1]):
    if not (line.startswith('NG ') and ' t=2 ' in line): continue
    p = line.split(); n = list(map(int, p[1:5])); B = p[9][2:]
    S = NS(n); inH = S.inH
    f, F = map(int, p[8][3:].split(','))
    D = F - f; de = 2 * f - F; ga = de - D
    Bp = tuple(i for i in range(4) if inH(de - n[i]))
    AB = tuple(i for i in range(4) if i not in Bp and inH(n[i] - D))
    hs = tuple(n[i] - D for i in Bp)
    # is D a difference n_i - n_j ?
    dif = any(n[i] - n[j] == D for i in range(4) for j in range(4))
    key = (B, len(Bp), Bp, len(AB), inH(ga), dif)
    C[key] += 1; ex.setdefault(key, n)
for k, v in sorted(C.items()): print(k, v, ex[k])
