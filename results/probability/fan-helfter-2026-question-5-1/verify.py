"""Check the record diameter on piecewise linear lattice paths.

Use one spatial unit per step and threshold four units. A time bin
contains two steps. The first hit of a new level is at a grid point.
Linear interpolation attains its maximum difference at an endpoint.
"""

from itertools import product, accumulate

n = 11
classes = {}
for steps in product((-1, 0, 1), repeat=n):
    f = list(accumulate(steps, initial=0))
    times = [0]
    code = []
    for t, x in enumerate(f):
        move = x - f[times[-1]]
        if abs(move) == 4:
            assert t - times[-1] >= 4
            code.append((t // 2, move // 4))
            times.append(t)
    count = [sum(t <= i for t in times) - 1 for i in range(n + 1)]
    cls = classes.setdefault(tuple(code), [[x, x, k, k] for x, k in zip(f, count)])
    for bounds, x, k in zip(cls, f, count):
        lo, hi, c, d = bounds
        bounds[:] = min(lo, x), max(hi, x), min(c, k), max(d, k)

for bounds in classes.values():
    for lo, hi, c, d in bounds:
        assert d - c <= 1 and hi - lo <= 12
print(f"{3**n} paths, {len(classes)} time and direction records.")
print("All classes passed the move count and diameter checks.")
