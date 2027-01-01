"""Independent Burnside count on matchings of vertex slots, with fixed legs."""
from collections import Counter
from functools import cache
from math import factorial

# A permutation on k slots. Each pair is (class size, cycle multiplicities).
CLASSES = {
    3: ((1, (3, 0, 0)), (3, (1, 1, 0)), (2, (0, 0, 1))),
    4: ((1, (4, 0, 0, 0)), (6, (2, 1, 0, 0)), (3, (0, 2, 0, 0)),
        (8, (1, 0, 1, 0)), (6, (0, 0, 0, 1))),
}


@cache
def pairings(a, s):
    """Match s cycles of length a, commuting with the permutation."""
    if s == 0:
        return 1
    # Match the first cycle internally at the antipodes, or to another cycle.
    total = pairings(a, s - 1) if a % 2 == 0 else 0
    if s >= 2:
        total += a * (s - 1) * pairings(a, s - 2)
    return total


@cache
def choices(k, r):
    """Aggregate cycle multiplicities of r independent permutations in S_k."""
    if not r:
        return {(0,) * k: 1}
    out = Counter()
    for shape, weight in choices(k, r - 1).items():
        for size, delta in CLASSES[k]:
            out[tuple(x + y for x, y in zip(shape, delta))] += weight * size
    assert sum(out.values()) == factorial(k) ** r
    return out


@cache
def fixed_sum(k, n, a, pending):
    """n vertices remain. pending[i] counts slot cycles of length a+i."""
    if n == 0:
        value = 1
        for i, t in enumerate(pending):
            if t:
                value *= pairings(a + i, t)
        return value
    if a > n:
        return 0
    total = 0
    count = pending[0] if pending else 0
    for r in range(n // a + 1):
        left = n - r * a
        if 0 < left <= a:
            continue
        # Choose r disjoint a-cycles of vertices, then the first a-1 slot
        # permutations along each cycle. Their product with the last is free.
        weight, rem = divmod(factorial(n), factorial(left) * a**r * factorial(r))
        assert not rem
        weight *= factorial(k) ** ((a - 1) * r)
        for shape, mult in choices(k, r).items():
            coeff = pairings(a, count + shape[0])
            if not coeff:
                continue
            child = list(pending[1:])
            # A j-cycle in a product of slot permutations induces one
            # cycle of length a*j. Future vertex cycles have length > a.
            for j, q in enumerate(shape[1:], 2):
                if q:
                    index = (j - 1) * a - 1
                    if len(child) <= index:
                        child += [0] * (1 + index - len(child))
                    child[index] += q
            total += weight * mult * coeff * fixed_sum(k, left, a + 1, tuple(child))
    return total


def diagrams(k, n, legs):
    total = fixed_sum(k, n, 1, (legs,))
    count, rem = divmod(total, factorial(n) * factorial(k) ** n)
    assert not rem
    return count


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    from pathlib import Path
    table = Path(__file__).with_name("table.txt").read_text().splitlines()
    result = {}
    for line in table[1:]:
        model, n, k, legs, value, _digest = line.split()
        assert model == "legs"
        n, k, legs, value = map(int, (n, k, legs, value))
        result[n, k, legs] = diagrams(k, n, legs)
        assert result[n, k, legs] == value
    assert result
    print("Independent slot-pairing counts agree for", len(result), "cases.")
    if (25, 4, 2) in result:
        conn = []
        for n in range(26):
            value = result[n, 4, 2]
            conn.append(value - sum(x * result[n - j, 4, 0] for j, x in enumerate(conn)))
        assert conn[-1] == 17691050893685216982327
        print("Connected quartic count", conn[-1])
    else:
        assert result[42, 3, 2] == 1979214790015767772029249
        print("Total cubic count", result[42, 3, 2])


if __name__ == "__main__":
    main()
