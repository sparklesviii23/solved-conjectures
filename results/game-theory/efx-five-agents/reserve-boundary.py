"""Exhaust the three-slot core of reserve-boundary.md."""
from itertools import product

if not __debug__:
    raise RuntimeError("Enable assertions")

rows = [(8, 5, 10, 1, 4, 4), (7, 10, 5, 4, 2, 2)]
counts = [[0] * 3 for _ in range(3)]
mins = [sum(r) for r in rows]

for tail in product(range(3), repeat=5):
    allocation = (0,) + tail
    accepted = []
    for i, row in enumerate(rows):
        totals = [sum(v for v, j in zip(row, allocation) if j == k)
                  for k in range(3)]
        threshold = max(totals[j] - v for v, j in zip(row, allocation))
        mins[i] = min(mins[i], threshold)
        accepted.append({k for k in range(3) if totals[k] >= threshold})
    a, b = accepted
    assert a and b
    counts[len(a)-1][len(b)-1] += 1
    if len(a) >= 2 and len(b) >= 2:
        assert len(a) == len(b) == 2 and a == b

assert counts == [[117, 50, 10], [50, 8, 0], [8, 0, 0]]
assert mins == [8, 7]
print("Threshold minima", mins, "counts", counts)
