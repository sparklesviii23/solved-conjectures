"""All-minimum Hesse control. Run under python3 -IS."""

from fractions import Fraction as Q
from itertools import product


E = Q(2, 5)
ZERO = (0, 0)
PHASES = [(1, 0), (0, 1), (-1, -1)]
PLANTED_FLOOR = Q(109, 400)


def check(condition, description):
    if not condition:
        raise ArithmeticError(description)


def times(left, right):
    a, b = left
    c, d = right
    return a * c - b * d, a * d + b * c - b * d


def norm(value):
    a, b = value
    return a * a - a * b + b * b


def inner(left, right):
    terms = [times((a - b, -b), value) for (a, b), value in zip(left, right)]
    return tuple(map(sum, zip(*terms)))


def rays():
    contacts = []
    for group, (a, b) in product(range(3), PHASES):
        ray = [ZERO] * 3
        ray[(group + 1) % 3] = (1, 0)
        ray[(group + 2) % 3] = (-a, -b)
        complement = ray.copy()
        complement[(group + 2) % 3] = (a, b)
        contacts.append((group, ray, complement))
    return contacts


def compressed_cost(pivot, label):
    group, _, complement = pivot
    target_group, ray, _ = label
    overlap = inner(ray, complement)
    coordinate_cost = E * (1 - Q(norm(ray[group]), 2))
    coordinate_cost += (1 - 2 * E) * (group == target_group)
    other_cost = E * (1 - Q(norm(overlap), 4))
    other_cost += (1 - 2 * E) * Q(norm(complement[target_group]), 2)
    return coordinate_cost, other_cost, times(ray[group], overlap)


def replay():
    # Archived mixed and isotropic sharp-envelope bounds, valid at every pivot.
    convex_weight = (Q(1, 2) - E) / (Q(1, 2) - Q(79, 200))
    check(convex_weight == Q(20, 21), "convex decomposition")
    true_bound = convex_weight * Q(7461, 100000) + (1 - convex_weight) * Q(6896, 100000)
    check(true_bound < Q(1, 12), "genuine polar success")

    # Every low-cost neighbor enters seven unordered pairs in its pivot's sum.
    low = 3 * E / 4
    nodes = (Q(237, 800), Q(3, 8), Q(321, 800))
    error = 1
    for node in nodes:
        error *= (low - node) ** 2
    spectral_majorant_lower = Q(14, 9) * 10**30 * error
    check(spectral_majorant_lower > Q(1, 12), "spectral majorant failure")

    # The pair plane contributes an isotropic deficit >= 1-sqrt(3)/2.
    # Its normal contributes deficit >= 1/2. Every A_i dominates E*(I-P_i).
    pair_slack = 3 - 2 * (Q(1, 4) / E)
    check(pair_slack > 0 and pair_slack**2 > 3, "pair-normal failure")

    contacts = rays()
    for pivot in contacts:
        cache = [compressed_cost(pivot, label) for label in contacts]
        for first, second in product(cache, repeat=2):
            a, b, (u, v) = first
            c, d, (w, t) = second
            # Discriminant of the compressed difference. Its off-diagonal has
            # a common factor -E/(2*sqrt(2)), removed from the field arithmetic.
            gap_squared = ((a - c) - (b - d)) ** 2 + E**2 * norm((u - w, v - t)) / 2
            slack = a + b + c + d - 2 * PLANTED_FLOOR
            check(slack > 0 and slack**2 > gap_squared, "planted-contact-axis failure")

    print("Hesse control e=2/5, all m: true polar score <", true_bound)
    print("Hesse control e=2/5, all m: spectral majorant score >", spectral_majorant_lower)
    print("Hesse control m=1: all pair-normal costs > 1/4")
    print("Hesse control m=1: all planted-contact-axis costs >", PLANTED_FLOOR)


if __name__ == "__main__":
    replay()
