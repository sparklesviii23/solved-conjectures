import random, sys; sys.path.insert(0, '.')
from hlib import *
from collections import Counter
random.seed(int(sys.argv[1])); TR = int(sys.argv[2]); NM = int(sys.argv[3]); MODE = sys.argv[4]
def ok_class(n, E):
    memb = [tuple(e >> v & 1 for e in E) for v in range(n)]
    tf = len(set(memb)) == n; md2 = all(sum(m) >= 2 for m in memb)
    return {'mindeg2_twins_ok': md2, 'twinfree_deg1_ok': tf, 'twinfree_mindeg2': tf and md2}[MODE]
res = Counter(); shown = 0
for _ in range(TR):
    n = random.randint(3, NM)
    E = list({sum(1 << v for v in random.sample(range(n), random.randint(3, n))) for _ in range(random.randint(2, 7))})
    if not connected(n, E) or not ok_class(n, E): continue
    G = gens(E, n); W = span(E); seen = set(); good = True
    for x in range(1 << n):
        if x in seen: continue
        C = {x ^ w for w in W}; seen |= C
        nonconst = {y for y in C if any((y & e) and (y & e) != e for e in E)}
        if nonconst and orbit(G, next(iter(nonconst))) != nonconst:
            good = False
            if shown < 3: shown += 1; print('COUNTEREX n', n, 'E', [bits(e, n) for e in E])
    res[good] += 1
print(MODE, res)
