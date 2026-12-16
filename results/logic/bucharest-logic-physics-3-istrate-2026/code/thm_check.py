# Theorem check: H connected and linear closure full  =>  reachability(w1,w2) iff w1 == w2 or (w1^w2 in span(E), w1 != 0, w2 != ALL)
import random, sys; sys.path.insert(0, '.')
from hlib import *
from lclosure import lclosure
from collections import Counter
random.seed(int(sys.argv[1])); TR = int(sys.argv[2]); NM = int(sys.argv[3])
res = Counter()
for _ in range(TR):
    n = random.randint(2, NM)
    E = list({sum(1 << v for v in random.sample(range(n), random.randint(1, n))) for _ in range(random.randint(1, 6))})
    if not connected(n, E): continue
    full = lclosure(n, E)
    if not full: res['closure not full'] += 1; continue
    A = (1 << n)-1; W = span(E); ok = True
    for w1 in range(1 << n):
        R = reach(E, w1)
        for w2 in range(1 << n):
            pred = w1 == w2 or ((w1 ^ w2) in W and w1 != 0 and w2 != A)
            if pred != (w2 in R): ok = False; break
        if not ok: break
    res[('full', ok)] += 1
    if not ok and res[('full', False)] <= 3: print('FAIL', n, [bits(e, n) for e in E], bits(w1, n))
print(res)
