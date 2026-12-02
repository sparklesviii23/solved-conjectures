#!/usr/bin/env python3
"""Replay the invariant polygon and projective mod-3 table."""
rows = {"A": ((1, 3, 6, 8), 10, (5, 1, 1)),
        "B": ((5, 15, 2, 4), 10, (1, 5, 1)),
        "C": ((3, 5, 10, 26), 28, (7, 1, 2)),
        "D": ((21, 35, 4, 8), 28, (1, 7, 2))}
vertices = [(0, 0), (395, 0), (395, 79), (360, 99), (45, 225), (0, 225)]
for matrix, d, _ in list(rows.values())[1:]:
    a, b, c, e = matrix
    for x, y in vertices:
        u, v = a*x+b*y, c*x+e*y
        assert u <= 395*d and v <= 225*d
        assert 2*u+5*v <= 1215*d and 4*u+7*v <= 2133*d
states = {"inf": (0, 1), "zero": (1, 0), "+": (1, 1), "-": (1, 2)}
table = {}
for state, (x, y) in states.items():
    table[state] = {}
    for key, (matrix, d, (p, q, h)) in rows.items():
        u, v = x, y
        for j, k in enumerate([2]*h+[p, q]):
            if j >= h and (u+v)%3 == 0:
                break
            u, v = v, ((u+v)*pow(k, -1, 3))%3
        else:
            a, b, c, e = matrix
            assert (u, v) == ((a*x+b*y)*pow(d,-1,3)%3, (c*x+e*y)*pow(d,-1,3)%3)
            table[state][key] = next(s for s,(z,w) in states.items()
                                     if (u,v) in [(z,w),(2*z%3,2*w%3)])
assert table == {"inf":{"C":"+","D":"+"}, "zero":{"B":"+"},
                 "+":{"A":"-"},"-":{"A":"+","B":"-","C":"-","D":"-"}}
print("18 exact vertex images and all 16 mod-3 transition tests passed.")
