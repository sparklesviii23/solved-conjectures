"""Enumerate observed d-separations of the five-vertex path and their fibers."""
from itertools import product

if not __debug__:
    raise RuntimeError("Run without -O.")

support = [dict(zip("XYAB", row)) for row in product(range(2), repeat=4)
           if row[2] == row[3] or row == (1, 1, 0, 1)]
assert len(support) == 9
line = "XALBY"


def active(left, right, given):
    a, b = sorted((line.index(left), line.index(right)))
    # A and B are the only colliders and have no strict descendants.
    return all((v in given) == (v in "AB") for v in line[a+1:b])


def proj(row, names):
    return tuple(row[v] for v in names)


seps = fibers = 0
for roles in product(range(4), repeat=4):
    x, y, z = [tuple(v for v, r in zip("XYAB", roles) if r == i)
               for i in (1, 2, 3)]
    if not x or not y or x >= y or any(active(a, b, z) for a in x for b in y):
        continue
    seps += 1
    for value in product(range(2), repeat=len(z)):
        pairs = {(proj(r, x), proj(r, y)) for r in support if proj(r, z) == value}
        assert pairs == set(product({a for a, _ in pairs}, {b for _, b in pairs}))
        fibers += 1
print(len(support), "events,", seps, "d-separations up to exchange,", fibers,
      "Cartesian fibers.")
for x, y in product(range(2), repeat=2):
    diffs = {r["B"]-r["A"] for r in support if r["X"] == x and r["Y"] == y}
    assert diffs == ({0, 1} if x == y == 1 else {0})
print("Three equality settings and one strict setting checked.")
