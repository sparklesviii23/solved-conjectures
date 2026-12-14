"""Finite path identities. Recurrence and disintegration are proved in the PDF."""
from fractions import Fraction as Q
from itertools import product

if not __debug__:
    raise RuntimeError("Run without -O.")


def test(w, h, flips):
    N = len(h)
    l = [flips.get(i, 0) for i in range(N)]
    z = [Q(0)]
    for i in range(N):
        z.append(z[-1]+h[i]*l[i])
    assert z[-1] == 0
    d = [z[i]+l[i]/w[i] for i in range(N)]
    # Edge i has weight w[i+1], with one extra edge at either end.
    assert min(d) >= -1
    if next(h[i] for i in range(N) if l[i]) >= 0:
        assert min(d) >= 0
    for i in range(N+1):
        left = w[i+1]*(d+[0])[i]+([0]+l)[i]
        right = w[i]*([0]+d)[i]+(l+[0])[i]
        assert left*w[i] == right*w[i+1]

    G = [Q((i+1)**2, 7) for i in range(N)]
    H = [G[i]+(-1)**i for i in range(N)]
    partial = [Q(0)]
    for i in range(N):
        partial.append(partial[-1]+w[i+1]*G[i])
    actual = sum(w[i+1]*d[i]*G[i]+l[i]*H[i] for i in range(N))
    parts = sum(l[i]*(w[i+1]/w[i]*G[i]+H[i]-h[i]*partial[i+1])
                for i in range(N))
    assert actual == parts


pairs = singles = 0
for raw in product(range(1, 4), repeat=7):
    w = list(map(Q, raw))
    h = [1/w[i]-1/w[i+2] for i in range(5)]
    for i in range(5):
        if h[i] == 0:
            test(w, h, {i: Q(1)})
            singles += 1
        if h[i] > 0:
            for j in range(5):
                if h[j] < 0:
                    test(w, h, {i: 1/h[i], j: -1/h[j]})
                    pairs += 1
print(pairs, "pair changes and", singles, "single changes.")
print("Join balances, lower bounds and summation by parts passed.")
