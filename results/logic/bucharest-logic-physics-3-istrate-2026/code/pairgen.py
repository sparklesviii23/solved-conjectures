# Is the final Phi_f spanned by the pairs it contains? (=> K_f = colorings constant on classes of a partition P_f)
import random, sys; sys.path.insert(0, '.')
from hlib import *
import lclosure as LC
from collections import Counter
random.seed(int(sys.argv[1])); TR = int(sys.argv[2]); NM = int(sys.argv[3])
def final_phi(n, E):
    Phi = {}
    for f in E:
        S = LC.Space(); vs = [v for v in range(n) if f >> v & 1]
        for w in vs[1:]: S.add((1 << vs[0]) | (1 << w))
        Phi[f] = S
    ch = True
    while ch:
        ch = False
        for f in E:
            for g in E:
                if g == f or not any(LC.par(a & g) for a in Phi[f].vecs()): continue
                bs = Phi[g].vecs(); odd = [b for b in bs if LC.par(b & f)]; even = [b for b in bs if not LC.par(b & f)]
                for b in even + ([odd[0] ^ b for b in odd[1:]] if odd else []):
                    if Phi[f].add(b): ch = True
    return Phi
res = Counter(); shown = 0
for _ in range(TR):
    n = random.randint(2, NM)
    E = list({sum(1 << v for v in random.sample(range(n), random.randint(1, n))) for _ in range(random.randint(1, 7))})
    if not connected(n, E): continue
    Phi = final_phi(n, E); allpair = True
    for f in E:
        P = LC.Space()
        for u in range(n):
            for v in range(u+1, n):
                pv = (1 << u) | (1 << v)
                if Phi[f].reduce(pv) == 0: P.add(pv)
        if P.dim() != Phi[f].dim():
            allpair = False
            if shown < 3: shown += 1; print('non-pair Phi_f: n', n, 'E', [bits(e, n) for e in E], 'f', bits(f, n), 'dim', Phi[f].dim(), 'pair-dim', P.dim())
    res[allpair] += 1
print(res)
