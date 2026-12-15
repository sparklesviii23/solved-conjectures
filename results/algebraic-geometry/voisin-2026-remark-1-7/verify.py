"""Examples for Lemma 2 in odd characteristic. The geometry is proved in the paper."""

from itertools import combinations, combinations_with_replacement, product

P = 3


def rank(rows, g):
    basis = {}
    for row in rows:
        a = [x % P for x in row]
        for j in range(g):
            if a[j] == 0:
                continue
            if j in basis:
                a = [(x - a[j] * y) % P for x, y in zip(a, basis[j])]
            else:
                f = pow(a[j], -1, P)
                basis[j] = [(f * x) % P for x in a]
                break
    return len(basis)


def planes(g, d):
    for pivots in combinations(range(g), d):
        places = [
            (i, j)
            for i, col in enumerate(pivots)
            for j in range(col + 1, g)
            if j not in pivots
        ]
        for values in product(range(P), repeat=len(places)):
            rows = [[int(j == p) for j in range(g)] for p in pivots]
            for (i, j), x in zip(places, values):
                rows[i][j] = x
            yield rows


def check(k):
    g = 2 * k
    scalar = tuple((1 + i) % P for i in range(g))

    def q(v, terms):
        value = sum(x * y for x, y in zip(v, scalar))
        out = [value * x for x in v]
        for i in range(terms):
            out[i + k] += v[i] ** 2
        return out

    def restriction(rows, terms):
        images = [
            q([x + y for x, y in zip(a, b)], terms)
            for a, b in combinations_with_replacement(rows, 2)
        ]
        return rank(rows + images, g) - len(rows)

    def lifts(terms):
        # Coefficients of Q(v)-lambda(v)v, one row per degree-two monomial.
        good = []
        for lam in product(range(P), repeat=g):
            coeff = []
            for i, j in combinations_with_replacement(range(g), 2):
                v = [0] * g
                v[j] += scalar[i] - lam[i]
                if i != j:
                    v[i] += scalar[j] - lam[j]
                elif i < terms:
                    v[i + k] += 1
                coeff.append(v)
            if rank(coeff, g) < k:
                good.append(lam)
        return good

    base = [[int(i == j) for j in range(g)] for i in range(k)]
    assert restriction(base, k - 1) == k - 1
    assert restriction(base, k) == k
    assert lifts(k - 1) == [scalar]
    assert lifts(k) == []
    count = 0
    for plane in planes(g, k):
        assert restriction(plane, k - 1) < k
        count += 1
    num = den = 1
    for i in range(k):
        num *= P**g - P**i
        den *= P**k - P**i
    assert count * den == num
    print(
        f"g={g}, k={k}: {count} planes, {P**g} scalar forms for each example, unique lift and failed control confirmed."
    )


if __name__ == "__main__":
    for k in (2, 3):
        check(k)
    for g in range(4, 51):
        for r in range((g - 2) // 2 + 1):
            for h in range(1, g + 1):
                assert g - r + h - 1 > r + h
            assert g - r > r
    print(
        "Dimension inequalities checked through g=50. These tests are illustrative only."
    )
