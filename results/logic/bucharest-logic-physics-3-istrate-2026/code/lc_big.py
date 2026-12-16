import random, sys; sys.path.insert(0, '.')
from hlib import *
from lclosure import lclosure
from collections import Counter
random.seed(int(sys.argv[1])); TR = int(sys.argv[2]); NMIN, NM = int(sys.argv[3]), int(sys.argv[4])
res = Counter(); ex = None
for _ in range(TR):
    n = random.randint(NMIN, NM)
    E = list({sum(1 << v for v in random.sample(range(n), random.randint(3, max(3, n//2+1)))) for _ in range(random.randint(n//2, n+2))})
    if not connected(n, E): continue
    memb = [tuple(e >> v & 1 for e in E) for v in range(n)]
    if not (len(set(memb)) == n and all(sum(m) >= 2 for m in memb)): continue
    ok = lclosure(n, E); res[ok] += 1
    if not ok and ex is None: ex = (n, [bits(e, n) for e in E])
print(res, ex)
