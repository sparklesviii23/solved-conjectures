"""Orthogonal check of the Birkhoff twist from a real interval Taylor jet.

No imports from the propagator or the normal-form solver. Calculations use
spectral projectors in real phase space complexified, symmetric tensors and
shifted 4-by-4 linear systems. No numerical eigensolver or jet composition.
"""
from functools import lru_cache
from itertools import permutations, product
from math import prod
from flint import acb, acb_mat, arb, ctx, fmpq
import json
from pathlib import Path
import sys


def require(ok, message):
    if not ok:
        raise ArithmeticError(message)


def box(pair):
    a, b = map(fmpq, pair)
    require(a <= b, "endpoint order")
    return arb(a).union(arb(b))


def read_jet(data):
    keys = {"".join(map(str, k)) for k in product(range(4), repeat=4) if 1 <= sum(k) <= 3}
    require(len(data["jet"]) == 4 and all(set(r) == keys for r in data["jet"]),
            "incomplete jet")
    return [{tuple(map(int, key)): box(pair) for key, pair in row.items()}
            for row in data["jet"]]


def linear(F):
    return [[row[tuple(int(i == k) for i in range(4))] for k in range(4)]
            for row in F]


def omega(v, w):
    return sum(v[i] * w[i+2] - v[i+2] * w[i] for i in range(2))


def conj(v):
    return [z.conjugate() for z in v]


def tensor(F, *vectors):
    """Symmetric polarization of homogeneous part F_d, d = len(vectors)."""
    d = len(vectors)
    ans = [acb(0) for _ in range(4)]
    for m in F[0]:
        if sum(m) != d:
            continue
        indices = tuple(i for i, a in enumerate(m) for _ in range(a))
        words = sorted(set(permutations(indices)))
        factor = sum(prod(u[j] for u, j in zip(vectors, p)) for p in words) / len(words)
        for i in range(4):
            ans[i] += F[i][m] * factor
    return ans


def twist(F):
    L = linear(F)
    A = acb_mat(L)
    I = acb_mat(4, 4, [int(i == j) for i in range(4) for j in range(4)])
    J = acb_mat([[0, 0, 1, 0], [0, 0, 0, 1], [-1, 0, 0, 0], [0, -1, 0, 0]])
    inv = -J * A.transpose() * J
    require(all(x.contains(0) for x in (inv * A - I).entries()), "symplectic residual")

    # A + A^{-1} has each trace root with multiplicity two. Use its
    # power sums to recover the roots without forming the characteristic
    # polynomial of A.
    T = A + inv
    s1 = T.trace().real / 2
    s2 = (T * T).trace().real / 2
    gap = 2 * s2 - s1 * s1
    require(gap > 0, "spectral gap")
    s = [(s1 + gap.sqrt()) / 2, (s1 - gap.sqrt()) / 2]
    require(-2 < s[1] and s[1] < s[0] and s[0] < 2, "simple ellipticity")
    angles = [(t / 2).acos() / (2 * arb.pi()) for t in s]
    lam = [acb(t / 2, (1 - t*t / 4).sqrt()) for t in s]
    mu = lam + conj(lam)
    gaps = []
    for k, l in product(range(-4, 5), repeat=2):
        if 1 <= abs(k) + abs(l) <= 4:
            g = k * angles[0] + l * angles[1]
            gaps.append(min((g - j).abs_lower() for j in range(-2, 3)))
    require(len(gaps) == 40 and min(gaps) > 0, "nonresonance")

    v = []
    signs = []
    for j in range(2):
        other = s[1-j]
        P = (T - I * other) * (A - I * mu[j+2])
        P = P * (1 / ((s[j] - other) * (mu[j] - mu[j+2])))
        col = [[P[i, k] for i in range(4)] for k in range(4)]
        w = max(col, key=lambda x: omega(x, conj(x)).imag.abs_lower())
        norm = omega(w, conj(w)).imag
        require(norm.abs_lower() > 0, "symplectic normalization")
        signs.append(1 if norm > 0 else -1)
        v.append([x / abs(norm).sqrt() for x in w])
    v += [conj(w) for w in v]
    for j in range(4):
        residual = (A - I * mu[j]) * acb_mat([[x] for x in v[j]])
        require(all(x.contains(0) for x in residual.entries()), "spectral projection")

    @lru_cache(None)
    def h(p, q):
        rhs = tensor(F, v[p], v[q])
        M = I * (mu[p] * mu[q]) - A
        x = M.solve(acb_mat([[z] for z in rhs])).entries()
        require(all(z.is_finite() for z in x), "quadratic solve")
        return x

    def entry(i, j):
        C = [acb(0) for _ in range(4)]
        for p, q, r in sorted(set(permutations((i, j, j+2)))):
            cubic = tensor(F, v[p], v[q], v[r])
            corr = tensor(F, v[p], h(q, r))
            for k in range(4):
                C[k] += cubic[k] + 2 * corr[k]
        c = omega(C, v[i+2]) / acb(0, signs[i])
        d = signs[i] * c / (acb(0, 2 * arb.pi()) * lam[i])
        require(d.is_finite() and d.imag.contains(0), "reality")
        return d.real

    D = [[entry(i, j) for j in range(2)] for i in range(2)]
    require(D[0][1].overlaps(D[1][0]), "signed symmetry")
    det = D[0][0] * D[1][1] - D[1][0] * D[0][1]
    require(det.is_finite() and not det.contains(0), "singular twist")
    return s, angles, min(gaps), signs, D, det


if __name__ == "__main__":
    ctx.prec = 352
    F = read_jet(json.loads(Path(sys.argv[1]).read_text()))
    print("trace roots, angles, min gap, signs, twist, det")
    for result in twist(F):
        print(result)
