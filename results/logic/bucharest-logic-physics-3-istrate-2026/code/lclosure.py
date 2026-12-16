# Full linear closure. Phi_f = subspace of functionals (bitmask B: psi(x) = |B & x| mod 2) with t_{psi,1_f} in Gamma.
# Init Phi_f = span{pairs inside f}. Rule: b in Phi_g, |b & f| even, and some a in Phi_f with |a & g| odd => b in Phi_f.
# Full: Phi_f = Psi_f = {B : |B| even, |B & f| even}.
import random, sys; sys.path.insert(0, '.')
from hlib import *
from collections import Counter
par = lambda z: bin(z).count('1') & 1
class Space:
    def __init__(s): s.basis = {}   # pivot -> vector
    def reduce(s, v):
        for p in sorted(s.basis, reverse=True):
            if v >> p & 1: v ^= s.basis[p]
        return v
    def add(s, v):
        v = s.reduce(v)
        if v == 0: return False
        p = v.bit_length()-1
        for q in list(s.basis):
            if s.basis[q] >> p & 1: s.basis[q] ^= v
        s.basis[p] = v; return True
    def vecs(s): return list(s.basis.values())
    def dim(s): return len(s.basis)
def lclosure(n, E):
    Phi = {}
    for f in E:
        S = Space(); vs = [v for v in range(n) if f >> v & 1]
        for w in vs[1:]: S.add((1 << vs[0]) | (1 << w))
        Phi[f] = S
    ch = True
    while ch:
        ch = False
        for f in E:
            for g in E:
                if g == f: continue
                if not any(par(a & g) for a in Phi[f].vecs()): continue
                # b in Phi_g with b(1_f)=0: subspace of Phi_g; add a basis of it
                bs = Phi[g].vecs(); odd = [b for b in bs if par(b & f)]; even = [b for b in bs if not par(b & f)]
                cand = even + ([odd[0] ^ b for b in odd[1:]] if odd else [])
                for b in cand:
                    if Phi[f].add(b): ch = True
    def target_dim(f):
        return n-1 if f == (1 << n)-1 else n-2
    return all(Phi[f].dim() == target_dim(f) for f in E)
def single_orbit(n, E):
    G = gens(E, n); W = span(E); seen = set()
    for x in range(1 << n):
        if x in seen: continue
        C = {x ^ w for w in W}; seen |= C
        nc = {y for y in C if any((y & e) and (y & e) != e for e in E)}
        if nc and orbit(G, next(iter(nc))) != nc: return False
    return True
if __name__ == '__main__':
    random.seed(int(sys.argv[1])); TR = int(sys.argv[2]); NM = int(sys.argv[3])
    res = Counter()
    for _ in range(TR):
        n = random.randint(3, NM)
        E = list({sum(1 << v for v in random.sample(range(n), random.randint(3, n))) for _ in range(random.randint(2, 7))})
        if not connected(n, E): continue
        memb = [tuple(e >> v & 1 for e in E) for v in range(n)]
        core = len(set(memb)) == n and all(sum(m) >= 2 for m in memb)
        res[(core, lclosure(n, E), single_orbit(n, E))] += 1
    print('(core, closure full, single orbit):', res)
