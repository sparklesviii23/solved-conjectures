import numpy as np
from itertools import combinations
from key4 import margin
from lock import Lock, hesse
H = hesse(); pts = [(a, b) for a in range(3) for b in range(3)]
line = lambda T: all(sum(pts[i][k] for i in T) % 3 == 0 for k in range(2))
cls = {}
for S in combinations(range(9), 4):
    has = any(line(T) for T in combinations(S, 3)); m = margin(H, S)
    cls.setdefault(has, []).append(m)
for has, ms in cls.items(): print("contains an affine line:", has, "count", len(ms), "margin range %.6f .. %.6f" % (min(ms), max(ms)))
L4 = Lock(4); good = next(S for S in combinations(range(9), 4) if not any(line(T) for T in combinations(S, 3)))
v, x = L4.best(H[list(good)], lo=0.5, hi=1.0, steps=30); print("four-label lock value on a line-free 4-subset: %.8f" % v)
for row in L4.stats(x): print("   t=%.4f s=%.5f |b|=%.5f" % row[:3])
bad = next(S for S in combinations(range(9), 4) if any(line(T) for T in combinations(S, 3)))
print("four-label lock value on a 4-subset containing a line: %.8f" % L4.best(H[list(bad)], lo=0.3, hi=1.0, steps=30)[0])
L5 = Lock(5); print("best five-label value: %.6f" % max(L5.best(H[list(S)], lo=0.6, hi=1.0, steps=18)[0] for S in list(combinations(range(9), 5))[::9]))
