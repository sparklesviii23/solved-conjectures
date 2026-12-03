"""Exact finite obstruction for the two specified dual power-law weight laws.

The rare label duplicates the first coordinate ray. Its cost has trace N,
whereas all ordinary costs have trace 1. Common positive normalization makes
sum_i c_i tr(A_i) = d and leaves the bound unchanged.

For each column with quadratic form a_i and each ordinary label,
(1 - gamma*a_i)^k >= 1 - k/(N*(d-1)) = p by Bernoulli's inequality.
All factors are at most one. The column sum is at least p*(1-w_rare).
Consequently the canceled sum of costs over the basis is at least
p**d*(1-w_rare)**(d-1)*sum_ordinary w_i*s_i, because the column quadratic
forms sum to s_i. The canceled sum of traces is at most d*sum_i w_i*s_i.
Both pointwise estimates persist under Haar integration.
"""

from fractions import Fraction as F


def data(d, N):
    rare = F(1, N**4)
    c = (rare, 1-rare) + (F(1),)*(d-1)
    rays = (0, 0) + tuple(range(1, d))
    costs = ((F(0), F(N)) + (F(0),)*(d-2),)
    costs += tuple(tuple(F(i != j, d-1) for j in range(d)) for i in rays[1:])
    s = tuple(map(sum, costs))
    normalizer = F(d, sum(a*b for a, b in zip(c, s)))
    return c, rays, costs, s, normalizer


def ceiling(d, k, N, law):
    c, _, _, s, _ = data(d, N)
    w = tuple(x/d for x in c) if law == 'c' else tuple(x*y for x, y in zip(c, s))
    w = tuple(x/sum(w) for x in w)
    total = sum(x*y for x, y in zip(w, s))
    ordinary = total-w[0]*s[0]
    p = 1-F(k, N*(d-1))
    assert p > 0 and ordinary > 0
    return 1-p**d*(1-w[0])**(d-1)*ordinary/total


def verify():
    caps = {}
    for d in (3, 4):
        for N in (100, 1000):
            c, rays, costs, s, normalizer = data(d, N)
            assert all(x > 0 for x in c+s)
            assert sum(x*y*normalizer for x, y in zip(c, s)) == d
            for j in range(d):
                assert sum(c[i] for i in range(d+1) if rays[i] == j) == 1
            for i, j in enumerate(rays):
                assert costs[i][j] == 0 and all(x >= 0 for x in costs[i])
                assert max(costs[i]) == (N if i == 0 else F(1, d-1))
            for k in (1, 2, 3, 4, 6, 8):
                for law in ('c', 'cs'):
                    cap = ceiling(d, k, N, law)
                    limit = F(13, N)
                    assert 0 < cap < limit
                    if k in (2, 3, 4, 6):
                        caps[f'd{d}_N{N}_k{k}_{law}'] = str(cap)
    return caps


if __name__ == '__main__':
    import json
    print(json.dumps(verify(), indent=2))
