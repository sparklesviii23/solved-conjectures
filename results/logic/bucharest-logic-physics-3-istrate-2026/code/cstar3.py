# C***: every component of the proper-overlap graph O contains an edge f0 whose overlap pieces {g\f0 : g properly overlaps f0}
# cover and connect V\f0 (or V\f0 empty).  Theorem: C*** => closure full.  Check implication and coverage of the core class.
import random, sys; sys.path.insert(0, '.')
from hlib import *
from lclosure import lclosure
from collections import Counter
def overlap(f, g): return bool(f & g) and bool(f & ~g) and bool(g & ~f)
def pieces_ok(n, E, f):
    A = (1 << n)-1; out = A & ~f
    if out == 0: return True
    ps = [g & ~f for g in E if overlap(f, g)]
    cov = 0
    for p in ps: cov |= p
    if cov != out: return False
    comp = ps[0]; ch = True
    while ch:
        ch = False
        for p in ps:
            if p & comp and p & ~comp: comp |= p; ch = True
    return comp == out
def cstar3(n, E):
    seen = set()
    for f in E:
        if f in seen: continue
        comp = {f}; st = [f]
        while st:
            x = st.pop()
            for g in E:
                if g not in comp and overlap(x, g): comp.add(g); st.append(g)
        seen |= comp
        if not any(pieces_ok(n, E, f0) for f0 in comp): return False
    return True
if __name__ == '__main__':
    random.seed(int(sys.argv[1])); TR = int(sys.argv[2]); NM = int(sys.argv[3]); SPARSE = len(sys.argv) > 4
    res = Counter()
    for _ in range(TR):
        n = random.randint(5, NM)
        if SPARSE: E = list({sum(1 << v for v in random.sample(range(n), random.choice([3, 3, 3, 4]))) for _ in range(random.randint(n//2, n))})
        else: E = list({sum(1 << v for v in random.sample(range(n), random.randint(3, max(3, n//2+1)))) for _ in range(random.randint(n//2, n+2))})
        if not connected(n, E): continue
        memb = [tuple(e >> v & 1 for e in E) for v in range(n)]
        if not (len(set(memb)) == n and all(sum(m) >= 2 for m in memb)): continue
        c3 = cstar3(n, E); full = lclosure(n, E)
        assert (not c3) or full
        res[c3] += 1
    print('core instances: C*** holds:', res)
