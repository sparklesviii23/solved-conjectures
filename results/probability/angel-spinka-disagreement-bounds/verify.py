"""Exact finite checks of the two lemmas."""
from math import comb
from fractions import Fraction as Q
from itertools import combinations, product


def spectral(n, k):
    s, rem = divmod(k*k, n)
    assert not rem and k <= n//2
    N = comb(n, k)
    D = comb(k, s)*comb(n-k, k-s)
    assert D == max(comb(k, j)*comb(n-k, k-j) for j in range(k+1))
    trace = 0
    for j in range(k+1):
        # Inclusion probabilities given intersection with a fixed j-set.
        vals = [Q(comb(s, i)*comb(k-s, j-i),
                  comb(k, i)*comb(n-k, j-i)) for i in range(j+1)]
        for _ in range(j):
            vals = [y-x for x,y in zip(vals, vals[1:])]
        mult = comb(n, j) - (comb(n, j-1) if j else 0)
        if j:
            assert 2*mult >= n-1
        trace += mult*vals[0]**2
    assert trace == Q(N, D)


def selectors(n,k):
    sets = list(combinations(range(n), k))
    s = k*k//n
    pairs = [(i,j) for i,a in enumerate(sets) for j,b in enumerate(sets)
             if len(set(a).intersection(b)) == s]
    first = tuple(map(min, sets))
    def collision(g):
        return sum(g.count(i)**2 for i in range(n))
    tested = best = 0
    for g in product(*sets):
        tested += 1
        assert collision(g) <= collision(first)
        best = max(best, sum(g[i] == g[j] for i,j in pairs))
    print(n,k,tested,"selectors. Largest exact agreement:",Q(best,len(pairs)))


cases = [(n,k) for n in range(4,101) for k in range(1,n//2+1) if k*k%n == 0]
for n,k in cases:
    spectral(n,k)
print(len(cases), "exact trace identities through n=100")
selectors(4,2)
