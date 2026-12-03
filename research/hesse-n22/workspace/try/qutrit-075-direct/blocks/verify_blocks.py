"""Exact qutrit visibility-3/4 branch predicates over Gaussian rationals."""

from dataclasses import dataclass
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement
from math import isqrt


VISIBILITY = F(3, 4)
BUDGET = F(1, 12)
REDUCIBLE_FLOOR = F(793253, 10**6)
TRACE_RATIO = 10


@dataclass(frozen=True)
class Z:
    re: F = F(0)
    im: F = F(0)

    def __add__(self, other):
        other = gaussian(other)
        return Z(self.re + other.re, self.im + other.im)

    __radd__ = __add__

    def __neg__(self):
        return Z(-self.re, -self.im)

    def __sub__(self, other):
        return self + -gaussian(other)

    def __mul__(self, other):
        other = gaussian(other)
        return Z(self.re * other.re - self.im * other.im,
                 self.re * other.im + self.im * other.re)

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = gaussian(other)
        return self * other.conjugate() * (F(1) / other.norm2())

    def conjugate(self):
        return Z(self.re, -self.im)

    def norm2(self):
        return self.re**2 + self.im**2


def gaussian(value):
    return value if isinstance(value, Z) else Z(F(value))


def matrix(entry, size=3):
    return tuple(tuple(gaussian(entry(i, j)) for j in range(size))
                 for i in range(size))


IDENTITY = matrix(lambda i, j: i == j)


def add(left, right):
    return matrix(lambda i, j: left[i][j] + right[i][j], len(left))


def scale(weight, mat):
    return matrix(lambda i, j: weight * mat[i][j], len(mat))


def multiply(left, right):
    size = len(left)
    return matrix(lambda i, j: sum(left[i][k] * right[k][j] for k in range(size)), size)


def trace(mat):
    return sum(mat[i][i] for i in range(len(mat)))


def real(value):
    value = gaussian(value)
    assert value.im == 0
    return value.re


def inner(left, right):
    return real(trace(multiply(left, right)))


def projector(ray):
    ray = tuple(map(gaussian, ray))
    norm2 = sum(coord.norm2() for coord in ray)
    assert norm2
    return matrix(lambda i, j: ray[i] * ray[j].conjugate() / norm2)


def positive_definite(mat):
    """Hermitian LDL via Schur complements, with no numerical pivots."""
    while mat:
        pivot = real(mat[0][0])
        if pivot <= 0:
            return False
        mat = matrix(
            lambda i, j: mat[i + 1][j + 1] - mat[i + 1][0] * mat[0][j + 1] / pivot,
            len(mat) - 1,
        )
    return True


def pinching_threshold(total_trace, floor=REDUCIBLE_FLOOR):
    assert VISIBILITY <= floor <= 1
    return total_trace * (floor - VISIBILITY) / (6 * floor)


def analytic_pinching_comparison(total_trace, leakage):
    # Exact comparison of (5S-12J)sqrt(2/3) with 4S+12J.
    left = 5 * total_trace - 12 * leakage
    right = 4 * total_trace + 12 * leakage
    return left >= 0 and 2 * left**2 >= 3 * right**2


def axial_with_archived_split_passes(weights, rays, costs, axis):
    """Original analytic B3 using h=(1+sqrt(2/3))/(4-2sqrt(2/3))."""
    leakage = axial_leakage(weights, rays, costs, axis)
    total_trace = sum(w * real(trace(a)) for w, a in zip(weights, costs))
    return analytic_pinching_comparison(total_trace, leakage)


def axial_leakage(weights, rays, costs, axis):
    return sum(w * inner(p, axis) * inner(a, axis)
               for w, p, a in zip(weights, rays, costs))


def root_upper(value):
    assert value >= 0
    denominator = 10**20
    scaled = value * denominator**2
    root = isqrt(scaled.numerator // scaled.denominator)
    return F(root if root * root == scaled else root + 1, denominator)


def pair_data_axial_upper(weights, traces, x, determinants, costs_left, costs_right):
    """B3 leakage upper bound on the common B2 plane normal, using only scalar data."""
    assert 0 <= x < 1
    separation = 1 - x
    upper = F(0)
    for weight, s, det, left, right in zip(
        weights, traces, determinants, costs_left, costs_right, strict=True
    ):
        t = det / separation
        assert 0 <= t <= 1 and min(left, right) >= 0
        cost_bound = min(s * (1 - t), s - (left + right - 2 * root_upper(x * left * right))
                         / separation)
        upper += weight * t * cost_bound
    return upper


SYMMETRIC_BASIS = (
    ((0, 0),), ((1, 1),), ((2, 2),),
    ((0, 1), (1, 0)), ((0, 2), (2, 0)), ((1, 2), (2, 1)),
)


def axial_pinching_excluded(weights, rays, costs, floor=REDUCIBLE_FLOOR):
    """Sufficient strict all-axis exclusion of the un-reweighted pinching gate."""
    total_trace = sum(w * real(trace(a)) for w, a in zip(weights, costs))
    threshold = pinching_threshold(total_trace, floor)

    def entry(i, j):
        value = sum(w * p[a][c] * cost[b][d]
                    for w, p, cost in zip(weights, rays, costs)
                    for a, b in SYMMETRIC_BASIS[i]
                    for c, d in SYMMETRIC_BASIS[j])
        return value - (len(SYMMETRIC_BASIS[i]) * threshold if i == j else 0)

    return positive_definite(matrix(entry, 6))


def conditioned_pole_passes(k, epsilon):
    assert 0 < k <= 1 and 0 <= epsilon < F(1, 2)
    pure_squared = F(16, 21) * k * (8 + k) / (2 + k)**2
    return (VISIBILITY + epsilon)**2 <= (1 - 2 * epsilon)**2 * pure_squared


def all_poles_above(costs, epsilon):
    """Exact strict test: every secondary eigenvalue fraction exceeds epsilon."""
    assert 0 <= epsilon < F(1, 2)
    return all(
        2 * inner(a, a) < (1 + (1 - 2 * epsilon)**2) * real(trace(a))**2
        for a in costs
    )


def cap_pole_excluded(top_rays, common_ray, epsilon):
    """Exclude an entire low-secondary label set via a shared top-cost cap."""
    overlap = min(inner(p, common_ray) for p in top_rays)
    assert 0 <= overlap <= 1
    if overlap == 0:
        return not conditioned_pole_passes(F(1), epsilon)
    ratio_upper = min(F(1), 2 * (1 - overlap) / overlap)
    return ratio_upper == 0 or not conditioned_pole_passes(ratio_upper, epsilon)


def pure_triangle_passes(top_rays, traces, epsilons, probabilities):
    """Certify a three-slot strategy via the weighted pure-triple purity bound."""
    assert len(top_rays) == len(traces) == len(epsilons) == len(probabilities) == 3
    assert sum(probabilities) == 1 and min(probabilities) >= 0
    assert min(traces) > 0 and 0 <= min(epsilons) <= max(epsilons) < F(1, 2)
    total_budget = sum(s * (BUDGET - eps) for s, eps in zip(traces, epsilons))
    if total_budget < 0:
        return False
    harmonic = sum(p / (s * (1 - 2 * eps))
                   for p, s, eps in zip(probabilities, traces, epsilons))
    purity = sum(probabilities[i] * probabilities[j] * inner(top_rays[i], top_rays[j])
                 for i in range(3) for j in range(3))
    required = 1 - harmonic * total_budget
    return required <= 0 or required**2 <= 2 * (1 - purity)


def normal_to_pair(first, second):
    separation = 1 - inner(first, second)
    if separation == 0:
        return None
    plane_numerator = add(add(first, second), scale(
        -1, add(multiply(first, second), multiply(second, first)),
    ))
    return add(IDENTITY, scale(-1 / separation, plane_numerator))


def best_axial_margins(costs, axis):
    """Yield (r,g) with exact best score for each plane label pair (r+sqrt(g))/2."""
    plane = add(IDENTITY, scale(-1, axis))
    scores = tuple(add(scale(real(trace(a)) * BUDGET, IDENTITY), scale(-1, a))
                   for a in costs)
    normal_score = max(inner(axis, d) for d in scores)
    for first, second in combinations_with_replacement(scores, 2):
        difference = add(first, scale(-1, second))
        compressed = multiply(multiply(plane, difference), plane)
        gap_squared = 2 * inner(compressed, compressed) - real(trace(compressed))**2
        assert gap_squared >= 0
        center = inner(plane, first) + inner(plane, second) + 2 * normal_score
        yield center, gap_squared


def pure_pair_axes_pass(costs, top_rays):
    """Exact finite fallback seeded by normals to two distinct top cost rays."""
    for first, second in combinations(top_rays, 2):
        axis = normal_to_pair(first, second)
        if axis is None:
            continue
        for center, gap_squared in best_axial_margins(costs, axis):
            if center >= 0 or center**2 <= gap_squared:
                return True
    return False


def reweighted_pinching_score(rays, costs, axis, plane_weights, floor=REDUCIBLE_FLOOR):
    """Score an exact plane decomposition and the best flag label at fixed axis."""
    assert len(rays) == len(costs) == len(plane_weights)
    plane = add(IDENTITY, scale(-1, axis))
    total_plane = matrix(lambda i, j: 0)
    q = (floor - VISIBILITY) / 3
    score = max(q * real(trace(a)) - floor * inner(a, axis) for a in costs)
    for p, a, weight in zip(rays, costs, plane_weights):
        assert weight >= 0
        normal_mass = inner(p, axis)
        if not weight:
            continue
        assert normal_mass < 1
        u = scale(1 / (1 - normal_mass), multiply(multiply(plane, p), plane))
        total_plane = add(total_plane, scale(weight, u))
        score += weight * (q * real(trace(a)) - floor * inner(u, a))
    assert total_plane == plane
    return score


def large_contact_gate(weight, floor=REDUCIBLE_FLOOR):
    """Frame-only slab from keeping the plane measurement and relabeling the flag."""
    assert 0 < weight <= 1 and VISIBILITY <= floor <= 1
    delta = 1 - weight
    beta = (floor - VISIBILITY) / (3 * floor)
    norm_term = TRACE_RATIO * (TRACE_RATIO - 1) * beta
    assert ((TRACE_RATIO - 1) * (1 + beta))**2 >= 4 * norm_term
    left = delta * (TRACE_RATIO * (1 + beta) - beta) - 3 * beta
    return left <= 0 or left**2 <= 4 * delta**2 * norm_term


def replay():
    for k, epsilon in [(F(57, 100), F(1, 5000)), (F(3, 5), F(49, 10000)),
                       (F(7, 10), F(184, 10000)), (F(4, 5), F(29, 1000)),
                       (F(9, 10), F(376, 10000)), (F(1), F(44749838, 10**9))]:
        assert conditioned_pole_passes(k, epsilon)
    assert not conditioned_pole_passes(F(1), F(44749839, 10**9))
    assert pinching_threshold(F(3)) == F(43253, 1586506)
    assert analytic_pinching_comparison(F(3), F(1135192, 10**8))
    assert not analytic_pinching_comparison(F(3), F(1135193, 10**8))
    assert TRACE_RATIO == 1 / BUDGET - 2
    assert large_contact_gate(F(992831, 10**6))
    assert not large_contact_gate(F(992830, 10**6))
    analytic_floor_upper = F(7675, 10000)
    assert ((4 * analytic_floor_upper - 1) / (1 + 2 * analytic_floor_upper))**2 > F(2, 3)
    assert analytic_floor_upper < REDUCIBLE_FLOOR
    assert F(3, 4) < (1 + F(8164, 10000)) / (4 - 2 * F(8164, 10000))

    basis = tuple(projector(tuple(a == i for a in range(3))) for i in range(3))
    isotropic_basis_costs = tuple(scale(F(1, 2), add(IDENTITY, scale(-1, p))) for p in basis)
    assert axial_with_archived_split_passes([F(1)] * 3, basis, isotropic_basis_costs, basis[0])
    assert not axial_pinching_excluded([F(1)] * 3, basis, isotropic_basis_costs)

    # A complex contact tuple with exactly nine positive weights.
    rays = list(basis)
    for i, j in combinations(range(3), 2):
        for sign in (-1, 1):
            phase = Z(F(0), F(sign)) if (i, j) == (0, 1) else Z(F(sign))
            rays.append(projector(tuple(1 if a == i else phase if a == j else 0
                                        for a in range(3))))
    weights = [F(1, 3)] * 9
    resolution = matrix(lambda i, j: sum(w * p[i][j] for w, p in zip(weights, rays)))
    assert resolution == IDENTITY
    costs = tuple(scale(F(1, 2), add(IDENTITY, scale(-1, p))) for p in rays)
    assert all(multiply(a, p) == matrix(lambda i, j: 0) for a, p in zip(costs, rays))
    assert axial_pinching_excluded(weights, rays, costs)
    assert all_poles_above(costs, F(44749839, 10**9))

    # Strict improvement to the all-axis pinching branch on the same nine rays.
    # Put z = sum of pair products of coordinate masses. The uniform overlap
    # bound is sum(c_i t_i^2) <= 1-a + (5a-2) z, with equality at any coordinate.
    pair_weight = F(1, 25)
    weights = [1 - 2 * pair_weight] * 3 + [pair_weight] * 6
    assert matrix(lambda i, j: sum(w * p[i][j] for w, p in zip(weights, rays))) == IDENTITY
    assert 5 * pair_weight - 2 <= 0
    minimum_leakage = pair_weight / 2
    assert axial_leakage(weights, rays, costs, basis[0]) == minimum_leakage
    assert not analytic_pinching_comparison(F(3), minimum_leakage)
    assert minimum_leakage < pinching_threshold(F(3))
    # Use the first two coordinate contacts as the common B2/B3 plane.
    axis = normal_to_pair(rays[0], rays[1])
    leakage = axial_leakage(weights, rays, costs, axis)
    assert pair_data_axial_upper(
        weights, [F(1)] * len(rays), F(0), [inner(axis, p) for p in rays],
        [inner(a, rays[0]) for a in costs], [inner(a, rays[1]) for a in costs],
    ) == leakage == minimum_leakage
    plane_weights = [w * (1 - inner(p, basis[0])) for w, p in zip(weights, rays)]
    assert reweighted_pinching_score(rays, costs, basis[0], plane_weights) > 0

    # A strict actual-triple improvement beyond the full-frame pole cutoff.
    epsilon = F(3, 50)
    assert not conditioned_pole_passes(F(1), epsilon)
    assert pure_triangle_passes(basis, [F(1)] * 3, [epsilon] * 3, [F(1, 3)] * 3)
    assert conditioned_pole_passes(F(1), F(0))
    assert cap_pole_excluded([basis[0], projector((3, 1, 0))], basis[0], F(0))
    mixed_costs = tuple(add(scale(1 - epsilon, basis[(i + 1) % 3]),
                            scale(epsilon, basis[(i + 2) % 3]))
                        for i in range(3))
    assert pure_pair_axes_pass(mixed_costs, basis)
    assert normal_to_pair(basis[0], basis[1]) == basis[2]
    assert normal_to_pair(basis[0], basis[0]) is None
    print("Exact qutrit B3/B4 checks at visibility 3/4 passed.")


if __name__ == "__main__":
    replay()
