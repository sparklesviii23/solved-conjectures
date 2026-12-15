from math import comb, factorial
from pathlib import Path
from fractions import Fraction as F
from itertools import product
from collections import Counter


def tv(a, b):
    return sum(abs(a.get(k, 0) - b.get(k, 0)) for k in set(a) | set(b)) / 2


def prod(ps):
    d = {(): F(1)}
    for A in ps:
        d = {k + (x,): v * w for k, v in d.items() for x, w in A.items()}
    return d


def bar(ps):
    return {k: sum(p.get(k, 0) for p in ps) / len(ps) for k in set().union(*ps)}


for t in range(2, 101):
    u = F(1, t)
    p = [{"A": F(1)}, {"C": 1 - u, "D": u}, {"E": F(1)}]
    q = [{"A": 1 - u, "B": u}, {"C": F(1)}, {"E": F(1)}]
    assert tv(prod(p), prod(q)) == u
    g = tv(prod([bar(p)] * 3), prod([bar(q)] * 3))
    assert 27 * g == sum(
        1 - (1 - u) ** max(w.count(1), w.count(2)) for w in product((1, 2, 3), repeat=3)
    )
    assert g == F(14, 9) * u - F(2, 3) * u**2 + F(2, 27) * u**3
print("99 rational cases passed")

tex = Path("paper.tex").read_text()
for n in range(2, 10):
    den = n ** (n - 1)
    count = sum(
        comb(n - 1, j) * comb(j, j // 2) * (n - 2) ** (n - 1 - j) for j in range(n)
    )
    s = F(count, den)
    assert s <= F(5, 9) and (s == F(5, 9)) == (n == 3)
    shifted = sum(
        comb(n, i) * comb(n - i, j) * (n - 2) ** (n - i - j) * max(i, j)
        for i in range(n + 1)
        for j in range(n - i + 1)
    )
    assert 1 + s == F(shifted, n**n)
    assert (
        rf"\frac{{{s.numerator}}}{{{s.denominator}}}" in tex
        or rf"\frac{s.numerator}{s.denominator}" in tex
    )
    print(n, "draws, expected maximum =", 1 + s)

taylor = sum(
    (-F(9, 10)) ** j * comb(2 * j, j) / ((j + 1) * factorial(j)) for j in range(11)
)
assert taylor == F(61259778137029, 112000000000000) < F(5, 9)
print("Tail bound for n >= 10 on expected maximum minus one =", taylor)
counts = Counter(max(w.count(1), w.count(2)) for w in product((1, 2, 3), repeat=3))
assert counts == {0: 1, 1: 12, 2: 12, 3: 2}
for eps in (F(0), F(1, 1000)):
    u = F(1, 10)
    p = [{"A": F(1)}, {"C": 1 - u, "D": u}, {"E": F(1)}]
    q = [{"A": 1 - u, "B": u}, {"C": F(1)}, {"E": F(1)}]

    def smooth(a):
        return [{x: (1 - eps) * row.get(x, 0) + eps / 5 for x in "ABCDE"} for row in a]

    p, q = smooth(p), smooth(q)
    d = tv(prod(p), prod(q))
    h = tv(prod([bar(p)] * 3), prod([bar(q)] * 3))
    assert 9 * d < 8 * h
    print("Smoothing weight", eps, "ratio", d / h)
