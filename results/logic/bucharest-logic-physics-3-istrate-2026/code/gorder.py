import random, sys; sys.path.insert(0, '.')
from hlib import *
from collections import Counter
def ok_add(cur, Vp, e):
    A = e & Vp
    return bool(A) and any((f & A) and (A & ~f) for f in cur) and A != Vp and A not in cur and all(A != (Vp & ~g) for g in cur)
def growable(E):
    for s in E:
        cur = [s]; Vp = s; rest = [e for e in E if e != s]; prog = True
        while rest and prog:
            prog = False
            for e in rest:
                if ok_add(cur, Vp, e): cur.append(e); Vp |= e; rest.remove(e); prog = True; break
        if not rest: return True
    return False
random.seed(int(sys.argv[1])); TR = int(sys.argv[2]); NM = int(sys.argv[3]); SP = len(sys.argv) > 4
res = Counter()
for _ in range(TR):
    n = random.randint(5, NM)
    if SP: E = list({sum(1 << v for v in random.sample(range(n), random.choice([3, 3, 3, 4]))) for _ in range(random.randint(n//2, n))})
    else: E = list({sum(1 << v for v in random.sample(range(n), random.randint(3, max(3, n//2+1)))) for _ in range(random.randint(n//2, n+2))})
    if not connected(n, E): continue
    memb = [tuple(e >> v & 1 for e in E) for v in range(n)]
    if not (len(set(memb)) == n and all(sum(m) >= 2 for m in memb)): continue
    res[growable(E)] += 1
print('growable from one edge:', res)
