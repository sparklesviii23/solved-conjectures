"""Enumerate labelled right serial quivers with at most four vertices
and projective lengths at most four, including sinks and loops."""

from itertools import product


def check(f, c):
    states = {(i, k) for i in range(len(f)) for k in range(1, c[i])}
    syz = {}
    pred = {v: set() for v in states}
    for i in range(len(f)):
        v = i
        for j in range(1, c[i]):
            v = f[v]
            assert v != -1
            r = c[i] - j
            if r < c[v]:
                syz[i, j] = v, r
            # A path of length j from i to v annihilates an outgoing
            # k-path minimally if j+k >= c[i] and j-1+k < c[f[i]].
            for k in range(1, c[v]):
                if j + k >= c[i] and j - 1 + k < c[f[i]]:
                    pred[v, k].add((i, j))
    pd = {}
    while True:
        t = len(pd)
        for v in states - pd.keys():
            if pred[v] <= pd.keys():
                pd[v] = 1 + max((pd[u] for u in pred[v]), default=-1)
        if t == len(pd):
            break
    bound = 1 + max(pd.values(), default=-1)
    # Restrict possible witnesses to uniserials. This gives an upper bound.
    images = states
    active = {v for v in states if v[1] == 1}
    d = 0
    while active:
        images = {syz[v] for v in images if v in syz}
        if active <= images:
            break
        active = {syz[v] for v in active - images if v in syz}
        d += 1
        assert d <= len(states)
    assert d <= bound + 1
    return d - bound


for n in range(1, 5):
    total = tight = 0
    for f in product(range(-1, n), repeat=n):
        for c in product(*[(1,) if v < 0 else (2, 3, 4) for v in f]):
            if any(v >= 0 and c[i] > c[v] + 1 for i, v in enumerate(f)):
                continue
            total += 1
            tight += int(check(f, c) == 1)
    print(
        n,
        "vertices:",
        total,
        "models,",
        tight,
        "with difference one between the computed bounds",
    )
