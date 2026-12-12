"""Exact rational qutrit mixture arithmetic over Q(sqrt(-d)), d a positive integer.
Run python3 -IS mixture.py to verify the Hesse example.
"""

from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
from math import lcm
import json

PAIRS = list(combinations(range(3), 2))
I = [1, 1, 1] + [0] * 6


def mul(x, y, d):
    a, b = x
    c, e = y
    return (a * c - d * b * e, a * e + b * c)


def dot(x, y, d):
    terms = [mul((a, -b), z, d) for (a, b), z in zip(x, y)]
    return tuple(map(sum, zip(*terms)))


def projector(x, d):
    diag = [a * a + d * b * b for a, b in x]
    n = sum(diag)
    if n == 0:
        raise ValueError("zero ray")
    off = [a for i, j in PAIRS for a in mul(x[i], (x[j][0], -x[j][1]), d)]
    return [F(a, n) for a in diag + off]


def basis(x, y, d):
    n = dot(x, x, d)[0]
    c = dot(x, y, d)
    z = [(n * a - r, n * b - s) for (a, b), (r, s) in zip(y, [mul(t, c, d) for t in x])]
    if dot(x, z, d) != (0, 0):
        raise ArithmeticError("orthogonalization failed")
    A = projector(x, d)
    B = projector(z, d)
    return [A, B, [e - a - b for e, a, b in zip(I, A, B)]]


def target(E, v=F(18, 25)):
    if list(map(sum, zip(*E))) != I:
        raise ValueError("incomplete POVM")
    return [
        [v * a + (1 - v) * b * sum(row[:3]) / 3 for a, b in zip(row, I)] for row in E
    ]


def hesse():
    rays = []
    for k in range(3):
        for t in [(-2, 0), (1, -1), (1, 1)]:
            x = [(0, 0), (2, 0), t]
            rays.append(x[k:] + x[:k])
    return [[a / 3 for a in projector(x, 3)] for x in rays]


def verify(E, d, items):
    if not isinstance(d, int) or d <= 0:
        raise ValueError("invalid field")
    M = [[F(0)] * 9 for _ in E]
    mass = F(0)
    for weight, labels, x, y in items:
        if len(labels) != 3 or len(x) != 3 or len(y) != 3:
            raise ValueError("dimension")
        if not all(type(a) == int and type(b) == int for a, b in x + y):
            raise ValueError("rays")
        w = F(weight)
        if w <= 0:
            raise ValueError("nonpositive probability")
        mass += w
        for label, R in zip(labels, basis(x, y, d)):
            if not isinstance(label, int) or not 0 <= label < len(E):
                raise ValueError("label")
            for j in range(9):
                M[label][j] += w * R[j]
    if mass != 1 or M != target(E):
        raise ArithmeticError("simulation mismatch")
    return True


def vector(labels, B, n):
    out = [0] * (9 * (n - 1)) + [1]
    for i, P in zip(labels, B):
        if i < n - 1:
            for j, a in enumerate(P):
                out[i * 9 + j] += a
    return out


def solve(cols, b):
    # Solve an independent set of columns exactly by clearing denominators
    # columnwise and using fraction-free elimination. Return None if unsuitable.
    m, n = len(b), len(cols)
    if n > m:
        return
    scale = [lcm(*(x.denominator for x in col)) for col in cols + [b]]
    A = [
        [x.numerator * (s // x.denominator) for x, s in zip(row, scale)]
        for row in zip(*(cols + [b]))
    ]
    prev = 1
    for j in range(n):
        k = next((k for k in range(j, m) if A[k][j]), None)
        if k is None:
            return
        A[k], A[j] = A[j], A[k]
        pivot = A[j][j]
        for k in range(j + 1, m):
            a = A[k][j]
            for t in range(j + 1, n + 1):
                z, rem = divmod(pivot * A[k][t] - a * A[j][t], prev)
                if rem:
                    raise ArithmeticError("non-exact quotient")
                A[k][t] = z
        prev = pivot
    if any(row[-1] for row in A[n:]):
        return
    x = [F(0)] * n
    for j in reversed(range(n)):
        x[j] = (F(A[j][-1]) - sum(A[j][k] * x[k] for k in range(j + 1, n))) / A[j][j]
        if x[j] <= 0:
            return
    return [a * s / scale[-1] for a, s in zip(x, scale)]


if __name__ == "__main__":
    items = json.loads(Path(__file__).with_name("hesse.json").read_text())
    verify(hesse(), 3, items)
    print(
        "Hesse at 18/25:",
        len(items),
        "labelled bases, positive rational probabilities summing to one, all 81 Hermitian coordinates exact",
    )
    items[0][0] = str(F(items[0][0]) + F(1, 10**9))
    try:
        verify(hesse(), 3, items)
    except ArithmeticError:
        print("Rejected perturbed weight")
    else:
        raise ArithmeticError("mutation accepted")
