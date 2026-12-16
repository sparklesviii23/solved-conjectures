"""Reference implementation of the algebraic formula, with SymPy 1.14.

This describes the finite expression. Sizes for 3 <= n-d < d are prohibitive.
Run this module without arguments for two small tests of root selection.
"""

from functools import lru_cache
from itertools import combinations, pairwise, product
from math import comb, prod

import sympy as sp

u, e = sp.symbols("u e")


@lru_cache(None)
def upper(d, k):
    if k == 1:
        return comb(d, d // 2)
    return min(comb(b, b // 2) * upper(d - b, k - 1) for b in range(1, d - k + 2))


def systems(d, n, x):
    """Enumerate the strict polynomial tests. Merge proportional determinants."""
    V = sp.eye(d).row_join(sp.Matrix(d, n - d, x))
    forms = {}

    def add(expr):
        q = sp.Poly(expr, *x, domain=sp.ZZ)
        assert not q.is_zero
        m = sp.sign(q.LC())
        if q.total_degree() == 0:
            return (None, m)
        canonical = m * q.primitive()[1].as_expr()
        return (forms.setdefault(canonical, len(forms)), m)

    faces = []
    for F in combinations(range(n), d):
        for signs in product((-1, 1), repeat=d):
            W = sp.Matrix.hstack(*(s * V.col(i) for i, s in zip(F, signs)))
            D = W.det()
            side = {
                (j, s): (W - s * V.col(j) * sp.ones(1, d)).det()
                for j in range(n)
                if j not in F
                for s in (-1, 1)
            }
            faces.append(
                (
                    0 not in F and min(signs) == 1,
                    D,
                    add(D),
                    {key: (value, add(value)) for key, value in side.items()},
                )
            )

    for word in product((-1, 1), repeat=len(forms)):

        def sign(index, word=word):
            j, m = index
            return m if j is None else m * word[j]

        f = g = sp.S.Zero
        for use, D, idx, sides in faces:
            val = sign(idx)
            if all(sign(q) == val for _, q in sides.values()):
                f += val * D
            if use:
                col, slot = sides[0, 1]
                direction = sign(slot)
                if all(
                    sign(q) == direction for (j, s), (_, q) in sides.items() if s == 1
                ):
                    g += direction * col
        if sp.expand(g) == 0:  # Impossible for any genuine configuration in the cell.
            continue
        yield [a * b for a, b in zip(word, forms)] + [sp.expand(u * g - f)]


def signatures(x, k, q):
    """Return characteristic coefficient lists in descending y, ascending e."""
    m, h = len(x), len(q)
    D = 2 * k + 1
    basis = list(product(range(D), repeat=m))
    L = 6 * k * m + 2 * k * h

    def terms(b):
        return sp.Poly(sp.expand(b), *x, domain="EX").terms()

    def plus(*indices):
        return tuple(map(sum, zip(*indices)))

    for active in product((False, True), repeat=h):
        rhs = [
            terms(
                -sum((a - e) * sp.diff(a, v) for a, flag in zip(q, active) if flag)
                / ((k + 1) * e**3)
            )
            for v in x
        ]

        @lru_cache(None)
        def reduce_monomial(alpha, rhs=rhs):
            for i, t in enumerate(alpha):
                if t >= D:
                    beta = list(alpha)
                    beta[i] -= D
                    out = {}
                    for r, weight in rhs[i]:
                        if weight:
                            for key, value in reduce_monomial(plus(beta, r)).items():
                                out[key] = out.get(key, 0) + weight * value
                    return {key: sp.expand(value) for key, value in out.items()}
            return {alpha: sp.S.One}

        @lru_cache(None)
        def trace(alpha):
            return sp.expand(
                sum(reduce_monomial(plus(alpha, g)).get(g, 0) for g in basis)
            )

        for eta in product((1, 2), repeat=h):
            coeffs = terms(prod(a**b for a, b in zip(q, eta)))

            @lru_cache(None)
            def entry(ab, coeffs=coeffs):
                value = sum(c * trace(plus(ab, i)) for i, c in coeffs)
                return sp.expand(e ** (3 * L) * value)

            T = sp.Matrix([[entry(plus(a, b)) for b in basis] for a in basis])
            result = []
            for c in T.charpoly().all_coeffs():
                # Gaps between nonzero powers of e do not affect the sign.
                ordered = sp.Poly(c, e).terms()
                result.append(
                    [
                        sp.Poly(v, u, domain=sp.QQ)
                        for _, v in reversed(ordered)
                        if v != 0
                    ]
                )
            yield result
        reduce_monomial.cache_clear()
        trace.cache_clear()


def signature(coeffs, point):
    vals = []
    for row in coeffs:
        vals.append(
            next((sp.sign(f.eval(point)) for f in row if f.eval(point) != 0), 0)
        )

    def variations(signs):
        v = [s for s in signs if s]
        return sum(1 for a, b in pairwise(v) if a != b)

    # A common factor (-1)^degree has no effect on variations.
    return variations(vals) - variations([s * (-1) ** i for i, s in enumerate(vals)])


def select(x, k, branches, U):
    """Return a univariate polynomial and a rational isolating interval."""
    data = []
    roots = {sp.Poly(u - 1, u), sp.Poly(u - (U + 1), u)}
    for branch in branches:
        for matrix in signatures(x, k, branch):
            data.append(matrix)
            for column in matrix:
                for f in column:
                    if f.degree() > 0:
                        for factor, _ in f.factor_list()[1]:
                            roots.add(factor.monic().clear_denoms(convert=True)[1])
    accuracy = sp.S.One
    while True:
        intervals = sorted(
            ((pair, f) for f in roots for pair, _ in f.intervals(eps=accuracy)),
            key=lambda item: item[0],
        )
        if all(a[1] < b[0] for (a, _), (b, _) in pairwise(intervals)):
            break
        accuracy /= 2
    for (a, poly), (b, _) in pairwise(intervals):
        sample = (a[1] + b[0]) / 2
        if 1 < sample < U + 1 and sum(signature(mat, sample) for mat in data) > 0:
            return poly, a
    raise ArithmeticError("No positive gap in the specified range")


def answer(d, n):
    k = n - d
    if not 1 <= k < d:
        raise ValueError("Expected d < n < 2d")
    x = sp.symbols("x:" + str(d * k))
    return select(x, k, systems(d, n, x), upper(d, k))


if __name__ == "__main__":
    X = sp.Symbol("X")
    for branch, expected in [([X - 2, u - X], 2), ([u - (X - 1) ** 2 - 2], 2)]:
        k = max(sp.degree(g, X) for g in branch)
        f, (a, b) = select((X,), int(k), [branch], 3)
        assert a <= expected <= b and f.eval(expected) == 0
        print("Degree", k, "test. Selected root", expected, "in", (a, b))
