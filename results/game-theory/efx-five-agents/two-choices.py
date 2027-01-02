"""Reproduce the two possible final valuations obstruction using integers."""
from collections import Counter
from itertools import product

if not __debug__:
    raise RuntimeError("Enable assertions")

A = (12, 10, 1, 1, 3, 1, 4)
B = (1, 19, 11, 11, 1, 4, 2)
P = (2, 1, 0, 0, 0, 0, 0)
Q = (2, 2, 2, 2, 1, 0, 0)


def accepts(row, slots):
    total = [sum(x for x, j in zip(row, slots) if j == i)
             for i in range(3)]
    d = max(total[j] - x for x, j in zip(row, slots))
    return {i for i in range(3) if total[i] >= d}, d


def free(a, b):
    return {3-i-j for i in a for j in b if i != j}


def perturb(row):
    # Multiply the perturbed n=3 values by 256.
    return tuple(256*x + (1 << (6-i)) for i, x in enumerate(row))


counts = Counter()
mins = [sum(A), sum(B)]
witness = {}
for slots in product(range(3), repeat=7):
    if set(slots) != {0, 1, 2}:
        continue
    if not slots.index(0) < slots.index(1) < slots.index(2):
        continue
    a, da = accepts(A, slots)
    b, db = accepts(B, slots)
    mins = [min(mins[0], da), min(mins[1], db)]
    p, _ = accepts(P, slots)
    q, dq = accepts(Q, slots)
    f = free(a, b)
    if not f:
        counts["no free slot"] += 1
    elif not f & p:
        counts["p fails"] += 1
    else:
        assert dq > 2 and not f & q
        counts["q fails"] += 1

    # Check separate solvability independently on perturbed data.
    for name, row in (("p", P), ("q", Q)):
        choices = [accepts(perturb(r), slots)[0] for r in (A, B, row)]
        for order in product(*choices):
            if len(set(order)) == 3:
                bundles = [[j+1 for j, k in enumerate(slots) if k == i]
                           for i in order]
                witness.setdefault(name, bundles)

assert mins == [9, 11]
assert counts == {"no free slot": 123, "p fails": 166, "q fails": 12}
assert set(witness) == {"p", "q"}
print(dict(counts), "minima", mins)
print("Separate assignments in agent order", witness)

# A separate three-agent example with one unknown entry.
v = (10, 6, 4, 4, 1, 0, 0)
w = (6, 6, 4, 4, 1, 0, 0)
counts = Counter()
separate = set()
for slots in product(range(3), repeat=7):
    if set(slots) != {0, 1, 2}:
        continue
    if not slots.index(0) < slots.index(1) < slots.index(2):
        continue
    f = free(accepts(A, slots)[0], accepts(B, slots)[0])
    counts[(bool(f & accepts(v, slots)[0]), bool(f & accepts(w, slots)[0]))] += 1
    fp = free(accepts(perturb(A), slots)[0], accepts(perturb(B), slots)[0])
    for row in (v, w):
        if fp & accepts(perturb(row), slots)[0]:
            separate.add(row)
assert counts == {(False, False): 279, (True, False): 12, (False, True): 10}
assert separate == {v, w}
print("Single uncertain entry", dict(counts))
