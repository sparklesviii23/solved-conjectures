# Growth lemma check: H' (on V' = union of its edges) full; new edge e with A = e & V' satisfying:
#  exists old f: (f & A) and (A & ~f);  A != V';  A not an old edge;  A != V' \ g for old g.   => H' + e full (on V' u e).
import random, sys; sys.path.insert(0, '.')
from hlib import *
from lclosure import lclosure
from collections import Counter
def relabel(E):
    Vp = 0
    for e in E: Vp |= e
    vs = [v for v in range(Vp.bit_length()) if Vp >> v & 1]
    idx = {v: i for i, v in enumerate(vs)}
    return len(vs), [sum(1 << idx[v] for v in vs if e >> v & 1) for e in E]
def full(E):
    n, F = relabel(E)
    return connected(n, F) and lclosure(n, F)
random.seed(int(sys.argv[1])); TR = int(sys.argv[2]); NM = int(sys.argv[3])
res = Counter()
for _ in range(TR):
    n = random.randint(4, NM)
    E = list({sum(1 << v for v in random.sample(range(n), random.randint(2, max(2, n-1)))) for _ in range(random.randint(1, 5))})
    if not full(E): continue
    Vp = 0
    for g in E: Vp |= g
    e = sum(1 << v for v in random.sample(range(n+2), random.randint(2, 5)))
    A = e & Vp
    if not A or e in E: continue
    cond = any((f & A) and (A & ~f) for f in E) and A != Vp and A not in E and all(A != (Vp & ~g) for g in E)
    if not cond: continue
    res[full(E + [e])] += 1
print('growth lemma instances, result full:', res)
