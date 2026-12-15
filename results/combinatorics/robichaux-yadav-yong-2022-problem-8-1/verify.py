"""Check the rule against multiplication by the divisor, as polynomial identities."""

from itertools import product

from rule import coefficient, parts, roots, size, within, words


def plus(target, row):
    for e, x in row.items():
        target[e] = target.get(e, 0) + x


def by_weight(n, row, shape):
    # The divisor has restriction sum_{i in shape} t_i.
    result = {}
    for i in parts(shape):
        for j in range(i):
            for e, x in row.items():
                m = list(e)
                m[j] += 1
                plus(result, {tuple(m): x})
    return result


def verify(n):
    shapes = list(range(1 << n))
    triples = list(product(shapes, repeat=3))
    c = {(a, b, v): coefficient(n, a, b, v) for a, b, v in triples}
    covers = [
        (a, b)
        for a, b in product(shapes, repeat=2)
        if size(b) == size(a) + 1 and within(a, b)
    ]
    empty = {(0,) * n: 1}
    for a, b, v in triples:
        assert c[a, b, v] == c[b, a, v]
        if a == 0:
            assert c[a, b, v] == (empty if b == v else {})
        lhs = by_weight(n, c[a, b, v], v)
        rhs = by_weight(n, c[a, b, v], a)
        for low, high in covers:
            if high == v:
                plus(lhs, c[a, b, low])
            if low == a:
                plus(rhs, c[high, b, v])
        assert lhs == rhs, (a, b, v, lhs, rhs)
    print(
        f"n={n}: all {len(triples)} triples passed the unit, symmetry and divisor tests."
    )


if __name__ == "__main__":
    for n in (1, 2, 3):
        verify(n)
    print("Certificates for O_(2),(2)^(2,1) at n=2:")
    for index, omitted, u in words(2, 2, 2, 3):
        print(
            f"  index {parts(index)}, missing roots {[roots(2)[j] for j in omitted]}, powers {u}"
        )
