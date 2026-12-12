"""Replay with python3 -IS, in any working directory."""

from pathlib import Path
import sys, json

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here))
from flag import F, net, polynomials, setup, objective, mix, I, tr, dot, permutations


def verify(data):
    l = F(0)
    P = polynomials()
    for right, w in data:
        h = F(right)
        assert l < h <= 1
        assert min(net(P, l, h, [(idx, F(c)) for idx, c in w])) > F(1, 100000)
        l = h
    assert l == 1
    print("Exact flag family at 3001/4000:", len(data), "cells cover [0,1]")
    print("Moment functional > (sum of three traces) / 10240000 on every losing triple")


def positive(M):
    assert M[2][2] > 0 and M[0][0] > 0 and M[0][0] * M[1][1] > M[0][1] ** 2
    assert M[0][2] == M[1][2] == 0 and M == list(map(list, zip(*M)))


def negative():
    u = F(59, 125)
    v = F(601, 800)
    alpha = (1 - v) / 3
    d = [F(t, 10**8) for t in (2027698, 5912707, 36460665, 9569133)]
    p, y = setup(u)
    A = [
        [[sum(d[t] * B[t][i][j] for t in range(4)) for j in range(3)] for i in range(3)]
        for B in y
    ]
    z = [F(t, 10**8) for t in (13132933, -9522820)]
    Z = [[z[0], 0, 0], [0, z[1], 0], [0, 0, -sum(z)]]
    h = F(-2136962, 10**8)
    s = [tr(I, M) for M in A]
    for i in range(3):
        assert tr(A[i], p[i]) == 0
        positive(
            mix(1, mix(1, A[i], 1, Z), (-2 if i == 0 else 1) * h - alpha * s[i], I)
        )
    for i, j in permutations(range(3), 2):
        positive(
            mix(1, mix(1, A[j], -1, A[i]), (1 - 2 * alpha) * s[i] - alpha * s[j], I)
        )
    score = dot(objective(u), d) / sum(s)
    assert score < F(-29, 100000)
    print(
        "601/800: losing flag triple with normalized functional", score, "< -29/100000"
    )
    print("This refutes extrapolation of the fixed fit only.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    data = json.loads((here / "flag.json").read_text())
    verify(data)
    negative()
    for bad in (data[:-1], [[data[0][0], []]] + data[1:]):
        try:
            verify(bad)
        except AssertionError:
            pass
        else:
            raise RuntimeError("unexpected pass")
    print("Rejected truncation and removal of first cell multipliers")
