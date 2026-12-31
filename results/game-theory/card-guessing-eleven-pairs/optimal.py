"""Exact finite Bayes control for a deck with two copies of each label."""
from functools import lru_cache
from math import factorial
from fractions import Fraction

fac = [factorial(k) for k in range(23)]


@lru_cache(None)
def decks(single, double):
    """Count complete words consistent with the named hits and misses."""
    m = len(single) + 2 * len(double)
    p = [1]
    for f in single:
        if f:
            p = [a - f*b for a, b in zip(p + [0], [0] + p)]
    for f in double:
        if f:
            p = [a - 2*f*b + f*(f-1)*c for a,b,c in
                 zip(p + [0,0], [0] + p + [0], [0,0] + p)]
    total = sum(v * fac[m-i] for i, v in enumerate(p))
    assert total >= 0 and total % (1 << len(double)) == 0
    return total >> len(double)


def solve(n):
    @lru_cache(None)
    def value(t, a, b):
        # t future positions. a and b record miss counts at multiplicities 1, 2.
        if not t or decks(a, b) == 0:
            return 0
        best = value(t-1, a, b) if len(a) + len(b) < n else 0
        for r, group in [(1,a), (2,b)]:
            for i, f in enumerate(group):
                if i+1 < len(group) and group[i+1] == f:
                    continue
                fewer = group[:i] + group[i+1:]
                more = group[:i] + (f+1,) + group[i+1:]
                hit = (fewer,b) if r == 1 else (tuple(sorted(a + (f,))), fewer)
                miss = (more,b) if r == 1 else (a,more)
                assert decks(*hit) + decks(*miss) == decks(a,b)
                score = decks(*hit) + value(t-1,*hit) + value(t-1,*miss)
                best = max(best, score)
        return best
    start = ((), (0,)*n)
    total = value(2*n, *start)
    count = decks(*start)
    assert count == fac[2*n] // (1 << n)
    print(f'n={n:2d} total={total} words={count} optimum={Fraction(total,count)} '
          f'decimal={total/count:.12f} states={value.cache_info().currsize}', flush=True)
    value.cache_clear()
    return Fraction(total, count)


if __name__ == '__main__':
    for labels in range(1,12):
        result = solve(labels)
    assert result == Fraction(137912544707079557,45735706696680000)
