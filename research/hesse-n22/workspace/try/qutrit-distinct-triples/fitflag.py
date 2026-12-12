from flag import *
import numpy as np
from scipy.optimize import linprog
import json


def fit(u):
    P, Y = setup(float(u))
    Y = np.array(Y, float)
    traces = np.trace(Y, axis1=-1, axis2=-2)
    dirs = [(a, b) for k in range(-50, 51) for a, b in ((50, k), (k, 50))]
    ids = []
    m = []
    for n in range(2):
        for i, j in combinations_with_replacement(range(3), 2):
            R = np.array(
                [np.outer([a, b, 0], [a, b, 0]) / (a * a + b * b) for a, b in dirs]
            )
            vals = (
                np.einsum("iab,kab->ki", Y[i] - Y[j], R)
                + Y[n, :, 2, 2]
                + Y[j, :, 0, 0]
                + Y[j, :, 1, 1]
                - (1 - 0.75025) / 3 * (traces[n] + traces[i] + traces[j])
            )
            m.extend(vals)
            ids.extend([(n, i, j, a, b) for a, b in dirs])
    for x, y in (
        [(s, 0) for s in range(1001)]
        + [(0, s) for s in range(1001)]
        + [(s, 1000 - s) for s in range(1001)]
    ):
        from math import isqrt

        w = isqrt((1000 - x) * (1000 - y) * 10**12)
        ids.append((3, x, y, w, 10**9))
        r = float(u)
        m.append(
            np.array(
                [
                    x / 1000,
                    y / 1000,
                    ((1 - x / 1000) * r * r + 1 - y / 1000 - 2 * r * w / 1e9)
                    / (1 + r * r),
                    (x + y) / 1000,
                ]
            )
            - (1 - 0.75025) / 3 * np.array([1, 1, 2, 2])
        )
    obj = np.array(list(map(float, objective(u))))
    res = linprog(
        np.r_[np.zeros(len(m)), -1],
        A_ub=np.vstack([np.c_[np.array(m).T, [1, 1, 2, 2]], np.r_[np.ones(len(m)), 0]]),
        b_ub=np.r_[obj, 30.0],
    )
    if not res.success:
        raise ValueError((u, res.message))
    return res.x[-1], [
        (idx, F(round(y * 10**8), 10**8)) for idx, y in zip(ids, res.x[:-1]) if y > 0
    ]


P = polynomials()
out = []


def visit(l, h):
    value, w = fit((l + h) / 2)
    if value <= 0:
        raise ValueError((l, h, value))
    if min(net(P, l, h, w)) > F(1, 100000):
        out.append([str(h), [(idx, str(c)) for idx, c in w]])
    elif h - l > F(1, 2**18):
        visit(l, (l + h) / 2)
        visit((l + h) / 2, h)
    else:
        raise ValueError((l, h))


visit(F(0), F(1))
print("cells", len(out))
json.dump(out, open("flag.json", "w"))
