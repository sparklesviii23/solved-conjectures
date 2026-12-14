"""Exact finite checks of one color in the cover-gluing argument."""
from itertools import combinations


def distance(A, B):
    return min(abs(a-b) for a in A for b in B)


def separated(family, gap):
    return all(distance(A, B) >= gap for A, B in combinations(family, 2))


def mesh(family):
    return max(max(A)-min(A) for A in family)


old = [{0, 3}, {23, 24}, {49, 50}]
t = 20
assert separated(old, t)
examples = 0
for u in (1, 2, 4):
    candidates = [{x, x+2} for x in (-5, -3, 0, 4, 5, 6, 8, 19, 20, 23, 25, 30, 47, 51, 53)]
    for new in combinations(candidates, 4):
        if not separated(new, u):
            continue
        enlarged = [set(A) for A in old]
        separate = []
        for F in new:
            hits = [i for i, A in enumerate(old) if distance(F, A) < t//10]
            assert len(hits) <= 1
            if hits:
                enlarged[hits[0]].update(F)
            else:
                separate.append(F)
        result = enlarged + separate
        assert set().union(*result) == set().union(*old, *new)
        assert mesh(result) <= mesh(old) + 2*t//5
        assert separated(result, min(t//10, u))
        examples += 1
print("One-color gluing examples:", examples)
