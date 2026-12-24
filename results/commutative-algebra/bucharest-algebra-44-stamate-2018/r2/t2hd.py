# t2hd.py ENUMLOG : for type-2 NG non-AS H, the semigroup H[D] = <H, D> (D = F - f): embedding dim, type, AS
import sys, collections
sys.path.insert(0, '../../ALGEBRA-43')
from nsg import NS
C = collections.Counter(); ex = {}
for line in open(sys.argv[1]):
    if not (line.startswith('NG ') and ' t=2 ' in line): continue
    p = line.split(); n = list(map(int, p[1:5])); B = p[9][2:]
    f, F = map(int, p[8][3:].split(',')); D = F - f
    S2 = NS(n + [D])
    key = (B, S2.e, len(S2.PF), S2.AS(), S2.F == f - D or S2.F)
    key = (B, S2.e, len(S2.PF), S2.AS(), 'F(H[D]) = f-D' if S2.F == f - D else ('F(H[D])=f-2D' if S2.F==f-2*D else 'other'))
    C[key] += 1; ex.setdefault(key, (n, D, S2.gens, S2.PF))
for k, v in sorted(C.items()): print(k, v, ex[k])
