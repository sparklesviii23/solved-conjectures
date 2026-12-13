"""Exact example and combinatorial sanity checks. The analytic proof is in Result.md."""
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement
u = F(49, 100)
V = 2*u - 2*u*u*(1+F(1,4))
h = 1 - 2*u
assert V == F(7595, 20000)
print("V lower", V, "gap ratio divided by vB upper", h/(V-h))
# independent cross-check of six-label pair-cover lower bound
pairs = list(combinations(range(6),2))
triples = list(combinations(range(6),3))
masks = [sum(1<<j for j,(a,b) in enumerate(pairs) if a in t and b in t) for t in triples]
def union(family):
    mask = 0
    for j in family:
        mask |= masks[j]
    return mask
assert max(union(f).bit_count() for f in combinations(range(20),5)) < 15
print("minimum size of a pair cover", next(k for k in range(6,21)
      if any(union(f).bit_count()==15 for f in combinations(range(20),k))))
for n in range(6,10):
    print(n, "labels", sum(1 for _ in combinations_with_replacement(range(n),3)), "possible counts")
