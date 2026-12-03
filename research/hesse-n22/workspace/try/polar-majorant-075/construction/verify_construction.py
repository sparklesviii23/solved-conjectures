"""Exact checks for the universal polynomial and its Hesse scores."""

from fractions import Fraction
from itertools import combinations


def multiply(left, right):
    product = [Fraction(0)] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            product[i + j] += a * b
    return product


def verify_tangent():
    k = Fraction(2, 3)
    point = Fraction(4, 7)
    u = k * point
    left = multiply([u**3, 0, 1], [1, 2, 1])
    left[2] -= (1 + u)**3
    right = multiply([u**2, -2 * u, 1], [u, 2 * (1 + u), 1])
    assert left == right
    slope = 1 / (1 + u)**3
    intercept = k * point**3 * slope
    assert (slope, intercept) == (Fraction(9261, 24389), Fraction(1152, 24389))
    return slope, intercept


def verify_hesse(slope, intercept):
    weight, overlap = Fraction(1, 3), Fraction(1, 4)
    volume = Fraction(3, 8)
    # The four dependent triples through a Hesse label contribute zero volume.
    pairs = list(combinations(range(8), 2))
    dependent_pairs = {(0, 1), (2, 3), (4, 5), (6, 7)}
    assert sum(weight**2 * volume for pair in pairs if pair not in dependent_pairs) == 1
    for j in range(8):
        row = sum(
            weight * volume
            for pair in pairs
            if j in pair and pair not in dependent_pairs
        )
        assert row == 1 - overlap
    direct = sum(
        weight**2 * (2 * overlap)
        * (intercept + (slope * volume if pair not in dependent_pairs else 0))
        for pair in pairs
    )
    contracted = 8 * weight * overlap * (
        slope * (1 - overlap) + intercept * (3 - 2 * weight)
    )
    assert direct == contracted == Fraction(12845, 48778)
    assert direct / 2 == Fraction(12845, 97556)
    assert direct / 2 > Fraction(1, 12)
    return direct


def main():
    universal = verify_hesse(*verify_tangent())
    print(f"Universal polynomial, isotropic and mixed Hesse: {universal}")
    print(f"Isotropic-cost specialization: {universal / 2}")


if __name__ == "__main__":
    main()
