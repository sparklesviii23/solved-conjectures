"""Compare short game forms through birthday three with dyadic candidates."""
from functools import lru_cache
from fractions import Fraction


@lru_cache(None)
def le(x, y):
    return not any(le(y, l) for l in x[0]) and not any(le(r, x) for r in y[1])


def equal(x, y):
    return le(x, y) and le(y, x)


def antichains(games):
    yield ()
    for i, g in enumerate(games):
        tail = [h for h in games[i+1:] if not le(g, h) and not le(h, g)]
        for rest in antichains(tail):
            yield (g,) + rest


def cuts(games):
    sides = list(antichains(games))
    for left in sides:
        for right in sides:
            yield (left, right)


@lru_cache(None)
def number(q):
    p, d = q.numerator, q.denominator
    left = () if d == 1 and p <= 0 else (number(Fraction(p-1, d)),)
    right = () if d == 1 and p >= 0 else (number(Fraction(p+1, d)),)
    return (left, right)


games = [((), ())]
for day in (1, 2):
    reduced = []
    for g in cuts(games):
        if not any(equal(g, h) for h in reduced):
            reduced.append(g)
    games = reduced
    print("Values through day", day, len(games))

# Dominated options can be removed. The strict inequalities, when
# present, are inherited by the remaining options.
grid = [Fraction(i, 4) for i in range(-12, 13)]
total = strict = 0
values = set()
for g in cuts(games):
    total += 1
    if all(le(l, g) for l in g[0]) and all(le(g, r) for r in g[1]):
        hits = [q for q in grid if equal(g, number(q))]
        assert len(hits) == 1
        strict += 1
        values.add(hits[0])
    le.cache_clear()
print("Day 3 cuts after option reductions:", total)
print("Strict cuts:", strict)
print("Dyadic values:", ", ".join(map(str, sorted(values))))
