import random, sys; sys.path.insert(0, '.')
from hlib import *
from cstar3 import overlap
from lclosure import lclosure
from collections import Counter
def witness_edge(n, E, f):
    out = [v for v in range(n) if not f >> v & 1]
    if len(out) <= 1: return True
    par = {v: v for v in out}
    def find(x):
        while par[x] != x: x = par[x]
        return x
    for i, u in enumerate(out):
        for v in out[i+1:]:
            allowed = [e for e in E if ((e >> u) & 1) == ((e >> v) & 1)]
            comp = {f}; st = [f]
            while st:
                x = st.pop()
                for g in allowed:
                    if g not in comp and overlap(x, g): comp.add(g); st.append(g)
            if any(overlap(h, g) and (g >> u & 1) and (g >> v & 1) and not (h >> u & 1) for h in comp for g in E):
                par[find(u)] = find(v)
    return len({find(v) for v in out}) == 1
def criterion(n, E):
    seen = set()
    for f in E:
        if f in seen: continue
        comp = {f}; st = [f]
        while st:
            x = st.pop()
            for g in E:
                if g not in comp and overlap(x, g): comp.add(g); st.append(g)
        seen |= comp
        if not any(witness_edge(n, E, f0) for f0 in comp): return False
    return True
if __name__ == '__main__':
    random.seed(int(sys.argv[1])); TR = int(sys.argv[2]); NM = int(sys.argv[3])
    res = Counter(); ex = None
    for _ in range(TR):
        n = random.randint(5, NM)
        E = list({sum(1 << v for v in random.sample(range(n), random.choice([3, 3, 3, 4]))) for _ in range(random.randint(n//2, n))})
        if not connected(n, E): continue
        memb = [tuple(e >> v & 1 for e in E) for v in range(n)]
        if not (len(set(memb)) == n and all(sum(m) >= 2 for m in memb)): continue
        c = criterion(n, E)
        if c: assert lclosure(n, E)
        res[c] += 1
        if not c and ex is None: ex = (n, [bits(e, n) for e in E])
    print('component-witness criterion:', res, ex)
