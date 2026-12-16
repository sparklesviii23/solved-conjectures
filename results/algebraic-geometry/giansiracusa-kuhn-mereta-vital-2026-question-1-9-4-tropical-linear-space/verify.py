"""Exact finite checks for the two parallelograms and the tropical Plucker vector."""

from collections import Counter
from itertools import combinations, permutations, product

p = 13
points = tuple(range(1, 13))
ground = (0,) + points
slope = {1: 0, 2: 1, 3: 5, 4: 2}
constant = {}  # exponent and leading coefficient of each large term
for b, (x, y, level) in enumerate(((1, 3, -6), (4, 9, -2))):
    for j, (dx, dy) in enumerate(((0, 0), (1, 0), (3, 2), (2, 2))):
        i = 5 + b * 4 + j
        inv = pow(x + dx, -1, p)
        slope[i] = (y + dy) * inv % p
        constant[i] = (level, inv)

assert len(set(slope.values())) == 12


def height(triple):
    # Compute det of (1,a_i,c_i) with a_4=2+z^4 and c_i
    # containing the independent powers T^i z^3. Terms use (z,T) exponents.
    terms = Counter()
    for i, j, k in permutations(triple):
        sign = 1 if (j - i) * (k - i) * (k - j) > 0 else -1
        dots = [(3, k, 1)]
        if k in constant:
            level, value = constant[k]
            dots.append((level, 0, value))
        for level, power, value in dots:
            terms[level, power] += sign * slope[j] * value
            if j == 4:
                terms[level + 4, power] += sign * value
    return min(d for (d, t), v in terms.items() if v % p)


def transform(d):
    return min(p * d, d)


def check_geometry():
    heights = {T: height(T) for T in combinations(points, 3)}
    assert set(heights.values()) == {-6, -2, 2, 3}
    print("Ordinary triple valuations:", sorted(Counter(heights.values()).items()))
    values = {
        T: 0 if 0 in T else transform(heights[T]) for T in combinations(ground, 3)
    }
    print("Tropical basis weights:", sorted(Counter(values.values()).items()))

    def weight(*indices):
        return values[tuple(sorted(indices))]

    gaps = []
    for A in (5, 9):
        B, C, D = A + 1, A + 2, A + 3
        level = weight(1, 2, A)
        assert all(weight(1, 2, i) == level for i in (A, B, C, D))
        assert weight(1, 2, 3) == weight(1, 2, 4) == 3
        for direction, U, V in [(1, A, B), (1, C, D), (2, A, D), (2, B, C), (3, A, C)]:
            assert weight(direction, U, V) == 3
        assert weight(2, A, B) == weight(1, A, D) == level
        gap = weight(4, B, D) - level
        assert 0 < gap < 3 - level
        gaps.append(gap)
        print(
            "Block",
            A,
            "level",
            level,
            "incidence precision",
            3 - level,
            "forced value",
            gap,
        )
    assert gaps == [52, 28]

    tests = 0
    for A, B in product(values, repeat=2):
        for i in set(A) - set(B):
            assert any(
                values[A] + values[B]
                >= weight(*(set(A) - {i} | {j})) + weight(*(set(B) - {j} | {i}))
                for j in set(B) - set(A)
            )
            tests += 1
    print("Valuated basis exchange checks:", tests)

    # Every cocircuit lies on every tropical hyperplane used in the proof.
    tests = 0
    for R in combinations(ground, 2):
        w = [float("inf") if i in R else weight(*R, i) for i in ground]
        for i, j, k in heights:
            terms = [w[i], w[j], w[k], w[0] + weight(i, j, k)]
            assert terms.count(min(terms)) >= 2
            tests += 1
    print("Cocircuit and hyperplane pairs:", tests)


if __name__ == "__main__":
    check_geometry()
