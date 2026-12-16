# Splitting-only dual iteration: K0_f = C_f (constant on f); K_{t+1,f} = K_t,f  cap  cap_{g splits f} (K_t,g + <1_f>).
# Subspaces represented by basis (bitmask vectors). Check: final K_f = <1_f, 1_V> for all f; record rounds.
import random, sys; sys.path.insert(0, '.')
from hlib import *
from collections import Counter
def rref(vs):
    B = {}
    for v in vs:
        for p in sorted(B, reverse=True):
            if v >> p & 1: v ^= B[p]
        if v:
            p = v.bit_length()-1
            for q in list(B):
                if B[q] >> p & 1: B[q] ^= v
            B[p] = v
    return list(B.values())
def intersect(U, Wv, n):
    # U, W spans; intersection via kernel of [U | W]
    m = len(U)
    rows = [(u, 1 << i) for i, u in enumerate(U)] + [(w, 0) for w in Wv]
    # eliminate on first component, track combos of U
    piv = {}; res = []
    for vec, tag in rows:
        for p in sorted(piv, reverse=True):
            if vec >> p & 1: vec ^= piv[p][0]; tag ^= piv[p][1]
        if vec: piv[vec.bit_length()-1] = (vec, tag)
        elif tag: res.append(tag)
    out = []
    for tag in res:
        v = 0
        for i in range(m):
            if tag >> i & 1: v ^= U[i]
        out.append(v)
    return rref(out)
def const_on(f, n):
    A = (1 << n)-1; vs = [1 << v for v in range(n) if not f >> v & 1] + [f]
    return rref(vs)
def run(n, E, maxr=50):
    A = (1 << n)-1
    K = {f: const_on(f, n) for f in E}
    for r in range(1, maxr):
        newK = {}
        for f in E:
            S = K[f]
            for g in E:
                if g != f and (g & f) and (f & ~g):
                    S = intersect(S, rref(K[g] + [f]), n)
            newK[f] = S
        if all(len(newK[f]) == len(K[f]) for f in E): break
        K = newK
    minimal = all(len(K[f]) == (1 if f == A else 2) for f in E)
    return minimal, r
if __name__ == '__main__':
    random.seed(int(sys.argv[1])); TR = int(sys.argv[2]); NM = int(sys.argv[3])
    res = Counter()
    for _ in range(TR):
        n = random.randint(4, NM)
        E = list({sum(1 << v for v in random.sample(range(n), random.randint(3, max(3, n//2+1)))) for _ in range(random.randint(n//2, n+2))})
        if not connected(n, E): continue
        memb = [tuple(e >> v & 1 for e in E) for v in range(n)]
        if not (len(set(memb)) == n and all(sum(m) >= 2 for m in memb)): continue
        res[run(n, E)] += 1
    print('(minimal via splitting-only, rounds):', sorted(res.items()))
