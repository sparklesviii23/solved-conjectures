"""Finite exact checks for the nonintegral rational tie group in two-growing.md.

These are checks of the local arithmetic. The asymptotic separation argument
and the treatment of irrational price ratios are in the proof.
"""
from fractions import Fraction as Q
from math import ceil, floor
from random import Random


def balanced(m, n):
    d, a = divmod(m, n)
    return [d + (j < a) for j in range(n)]


def rational(n, m, k, rho, v, s):
    a, b = rho.numerator, rho.denominator
    e = s*v*b
    L, U = ceil(e), floor(e+b)
    D = m*b + k*a
    q, remainder = divmod(D - (n-1)*L, n)
    sizes = [q] + [q+L]*(n-1)
    for i in range(1, n):
        change = min(remainder, U-L)
        sizes[i] += change
        remainder -= change
    assert remainder == 0
    cheap, costly = balanced(m, n), balanced(k, n)
    for i in range(1, n):
        change = sizes[i] - cheap[i]*b - costly[i]*a
        y = change*pow(a, -1, b) % b
        x = (change-y*a)//b
        cheap[i] += x
        costly[i] += y
        cheap[0] -= x
        costly[0] -= y
    assert [b*x + a*y for x, y in zip(cheap, costly)] == sizes
    return list(zip(cheap, costly, [s] + [0]*(n-1)))


def check(n, m, k, rho, v, s, rows):
    alloc = rational(n, m, k, rho, v, s)
    assert min(min(a) for a in alloc) >= 0
    assert list(map(sum, zip(*alloc))) == [m, k, s]
    price = [x + rho*y + v*z for x, y, z in alloc]
    assert price[0] == min(price)
    assert max(price) <= price[0]+1
    for i, value in enumerate(rows):
        def utility(a):
            return a[0]+rho*a[1]+value*a[2]
        assert utility(alloc[i]) == price[i]
        for a in alloc:
            assert utility(a) - min(w for z, w in zip(a, [1, rho, value]) if z) <= utility(alloc[i])


def test():
    rng = Random(5012027)
    for _ in range(4000):
        n = rng.randint(2, 8)
        m = 10**5 + rng.randrange(100)
        k = 10**5 + rng.randrange(100)
        rho = rng.choice([Q(3, 2), Q(8, 3), Q(25, 7), Q(123, 10), Q(49, 48)])
        v = Q(rng.randint(1, 23), 24)
        s = rng.randint(1, 30)
        rows = [v] + [v * Q(rng.randint(1, 20), 20) for _ in range(n-1)]
        check(n, m, k, rho, v, s, rows)
    print('Two growing stocks, nonintegral rational tie-group checks', 4000)


if __name__ == '__main__':
    test()
