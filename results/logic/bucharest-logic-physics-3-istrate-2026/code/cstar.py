# Condition C*: for every edge f != V, the pieces g\f of edges g splitting f (g&f != 0, f&~g != 0) cover V\f and are connected.
# Lemma: C* => linear closure full (Phi_f contains pairs inside f and inside every piece). Check implication + frequency.
import random, sys; sys.path.insert(0, '.')
from hlib import *
from lclosure import lclosure
from collections import Counter
def cstar(n, E):
    A = (1 << n)-1
    for f in E:
        if f == A: continue
        out = A & ~f; pieces = [g & ~f for g in E if (g & f) and (f & ~g) and (g & ~f)]
        cov = 0
        for p in pieces: cov |= p
        if cov != out: return False
        comp = pieces[0] if pieces else 0; ch = True
        while ch:
            ch = False
            for p in pieces:
                if p & comp and p & ~comp: comp |= p; ch = True
        if comp != out: return False
    return True
if __name__ == '__main__':
  random.seed(int(sys.argv[1])); TR = int(sys.argv[2]); NM = int(sys.argv[3])
  res = Counter()
  for _ in range(TR):
    n = random.randint(3, NM)
    E = list({sum(1 << v for v in random.sample(range(n), random.randint(3, max(3, n//2+1)))) for _ in range(random.randint(n//2, n+2))})
    if not connected(n, E): continue
    memb = [tuple(e >> v & 1 for e in E) for v in range(n)]
    core = len(set(memb)) == n and all(sum(m) >= 2 for m in memb)
    c = cstar(n, E); full = lclosure(n, E)
    assert not c or full
    res[(core, c, full)] += 1
  print('(core, C*, full):', res)
