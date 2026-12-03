"""Rational interval checks for the directional pair-cost envelope at v=3/4."""

from fractions import Fraction as Q
from itertools import combinations
from math import isqrt


class Interval:
    def __init__(self, lo, hi=None):
        self.lo = Q(lo)
        self.hi = self.lo if hi is None else Q(hi)
        assert self.lo <= self.hi

    def __add__(self, other):
        other = interval(other)
        return Interval(self.lo + other.lo, self.hi + other.hi)

    __radd__ = __add__

    def __neg__(self):
        return Interval(-self.hi, -self.lo)

    def __sub__(self, other):
        return self + (-interval(other))

    def __rsub__(self, other):
        return interval(other) - self

    def __mul__(self, other):
        other = interval(other)
        products = (self.lo * other.lo, self.lo * other.hi,
                    self.hi * other.lo, self.hi * other.hi)
        return Interval(min(products), max(products))

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = interval(other)
        assert other.lo > 0
        return self * Interval(1 / other.hi, 1 / other.lo)

    def square(self):
        lower = min(self.lo * self.lo, self.hi * self.hi)
        upper = max(self.lo * self.lo, self.hi * self.hi)
        return Interval(0 if self.lo <= 0 <= self.hi else lower, upper)


def interval(value):
    return value if isinstance(value, Interval) else Interval(value)


def sqrt_bounds(value):
    scale = 1 << 120
    lower = Q(isqrt(value.numerator * scale**2 // value.denominator), scale)
    return lower, lower if lower * lower == value else lower + Q(1, scale)


def sqrt(value):
    value = interval(value)
    assert value.hi >= 0
    return Interval(sqrt_bounds(max(Q(0), value.lo))[0],
                    sqrt_bounds(value.hi)[1])


def singular_value_sum(trace, second, product):
    lo, hi = sqrt(trace).lo, sqrt(3 * trace).hi
    for _ in range(90):
        mid = (lo + hi) / 2
        if mid * mid < trace:
            lo = mid
            continue
        sign = (mid * mid - trace)**2 / 4 - second - 2 * mid * product
        if sign.hi < 0:
            lo = mid
        elif sign.lo > 0:
            hi = mid
        else:
            break
    return Interval(lo, hi)


def polar_coefficients(x, y, z, volume, weights):
    """Return the two squared coefficients and phase-invariant cross terms."""
    wi, wj, wk = weights
    trace = wi + wj + wk
    second = wi * wj * (1 - x) + wi * wk * (1 - y) + wj * wk * (1 - z)
    product = sqrt(wi * wj * wk * volume)
    singular_sum = singular_value_sum(trace, second, product)
    pair_sum = (singular_sum.square() - trace) / 2
    denominator = singular_sum * pair_sum - product
    common = singular_sum * product / (sqrt(wi) * volume)
    projected_overlap = (1 - x) * (1 - y) - volume
    triple_real = (volume + x + y + z - 1) / 2 - x * y
    triple_imaginary = sqrt(x * y * projected_overlap - triple_real**2)

    cj = sqrt(wi) * wj + common * (1 - y)
    ck = sqrt(wi) * wk + common * (1 - x)
    norm_j = cj.square() * x + common.square() * projected_overlap * y
    norm_j -= 2 * cj * common * triple_real
    norm_k = ck.square() * y + common.square() * projected_overlap * x
    norm_k -= 2 * ck * common * triple_real
    cross_real = (cj * ck + common.square() * projected_overlap) * triple_real
    cross_real -= common * projected_overlap * (cj * x + ck * y)
    cross_imaginary = (cj * ck - common.square() * projected_overlap) * triple_imaginary
    assert cross_imaginary.lo >= 0
    square = denominator.square()
    return (projected_overlap, norm_j / square, norm_k / square,
            cross_real / square, cross_imaginary / square)


def tangent_anchor(overlaps, volume, costs, trace, floor, regularizer):
    """Freeze a positive support matrix at reference costs, independently of future costs."""
    x, y, _ = overlaps
    a, b = costs
    R = (1-x)*(1-y)-volume
    w = ((1-y)*a+(1-x)*b-volume*trace)/2 - floor*trace*R
    u0 = a-floor*trace*(1-x)+regularizer
    v0 = R*(b-floor*trace*(1-y))+regularizer
    assert u0>0 and u0*v0>w*w
    return floor, u0, v0, w


def local_envelope(overlaps, volume, costs, trace, cost_determinant,
                   weights=(Q(1), Q(1), Q(1)), tangent=None, zero_phase_scale=Q(1)):
    """Two-cost directional upper bound for a nonsingular subset."""
    x, y, z = overlaps
    a, b = costs
    if volume == 0:
        return Interval(0)
    overlap, nj, nk, cross_real, cross_imaginary = polar_coefficients(
        x, y, z, volume, weights
    )
    diagonal = nj * a + nk * b
    if overlap == 0:
        if tangent is not None:
            floor = tangent[0]
            assert zero_phase_scale > 0
            u, v = a-floor*trace*(1-x), b-floor*trace*(1-y)
            return diagonal + sqrt(nj*nk)*(zero_phase_scale*u + v/zero_phase_scale)
        return diagonal + 2 * sqrt(nj * nk * (a * b - volume * cost_determinant))
    cross_cost = ((1 - y) * a + (1 - x) * b - volume * trace) / 2
    if tangent is None:
        radius = sqrt(overlap * (a * b - volume * cost_determinant) - cross_cost**2)
    else:
        floor, u0, v0, w0 = tangent
        u = a - floor * trace * (1 - x)
        v = overlap * (b - floor * trace * (1 - y))
        w = cross_cost - floor * trace * overlap
        assert u0 > 0 and u0*v0 > w0**2
        radius = interval(v0 * u + u0 * v - 2 * w0 * w) / (2 * sqrt(u0 * v0 - w0**2))
    return diagonal + 2 * (cross_real * cross_cost + cross_imaginary * radius) / overlap


def eisenstein_multiply(a, b):
    ar, ai = a
    br, bi = b
    return ar * br - ai * bi, ar * bi + ai * br - ai * bi


def eisenstein_inner(a, b):
    terms = [eisenstein_multiply((xr - xi, -xi), y) for (xr, xi), y in zip(a, b)]
    return Q(sum(term[0] for term in terms), 2), Q(sum(term[1] for term in terms), 2)


def real(a):
    return a[0] - a[1] / 2


def determinant3(matrix):
    a, b, c = matrix
    return (a[0] * (b[1] * c[2] - b[2] * c[1])
            + a[1] * (b[2] * c[0] - b[0] * c[2])
            + a[2] * (b[0] * c[1] - b[1] * c[0]))


def hesse_checks():
    powers = ((1, 0), (0, 1), (-1, -1))
    vectors = []
    for shift in range(3):
        for a, b in powers:
            v = ((0, 0), (1, 0), (-a, -b))
            vectors.append(tuple(v[(j - shift) % 3] for j in range(3)))
    gram = [[eisenstein_inner(a, b) for b in vectors] for a in vectors]
    for a in range(3):
        for b in range(3):
            terms = [eisenstein_multiply(v[a], (v[b][0] - v[b][1], -v[b][1]))
                     for v in vectors]
            assert tuple(sum(term[j] for term in terms) for j in range(2)) == (
                6 if a == b else 0, 0
            )
    # Every pair-normal basis costs at least (79/100)(3-sqrt(3))/4.
    assert 3 * 79 > 100 and (3 * 79 - 100)**2 > 3 * 79**2
    total = Interval(0)
    tangent_total = Interval(0)
    for i in range(9):
        weighted_mass = Q(0)
        volumes = {}
        row = Interval(0)
        tangent_row = Interval(0)
        for j, k in combinations((j for j in range(9) if j != i), 2):
            cycle = ((i, j), (j, k), (k, i))
            overlaps = [real(eisenstein_multiply(gram[a][b], gram[b][a]))
                        for a, b in cycle]
            assert overlaps == [Q(1, 4)] * 3
            cycle_product = eisenstein_multiply(
                eisenstein_multiply(gram[i][j], gram[j][k]), gram[k][i]
            )
            determinant = 1 - sum(overlaps) + 2 * real(cycle_product)
            assert determinant in (0, Q(3, 8))
            volumes[j, k] = volumes[k, j] = determinant
            weighted_mass += determinant / 9
            if determinant:
                costs = tuple(Q(237, 800) if i // 3 == t // 3 else Q(321, 800)
                              for t in (j, k))
                det_cost = Q(79, 200) * Q(121, 200)
                value = local_envelope(overlaps, determinant, costs, Q(1), det_cost)
                tangent = local_envelope(
                    overlaps, determinant, costs, Q(1), det_cost,
                    tangent=tangent_anchor(overlaps, determinant, costs, Q(1), Q(79,200), Q(1,40000)),
                )
                row += determinant / 9 * value
                tangent_row += determinant / 9 * tangent
        assert weighted_mass == 1
        assert any(
            determinant3([[Q(9, 32) - volumes.get((j, k), 0) for k in trial]
                          for j in trial]) > 0
            for trial in combinations((j for j in range(9) if j != i), 3)
        )
        assert Q(746, 10000) < row.lo <= row.hi < Q(747, 10000)
        assert tangent_row.hi < Q(3, 40)
        total += row / 3
        tangent_total += tangent_row / 3
    assert total.hi < Q(1, 4) and tangent_total.hi < Q(1, 4)
    print("Hesse directional upper bound < 747/10000 per label")
    print("Hesse affine upper bound < 3/40 per label; all projected rows span")


def both_disconnected(overlaps):
    return overlaps[0] == 0 and overlaps[1] == 0


def connecting_checks():
    # Raw rays use coordinates in (e_0, sqrt(2)e_1, e_2).
    rays = ((1, 0, 0), (1, 0, 1), (1, 0, -1), (0, 1, 1), (0, 1, -1))
    metric = (1, 2, 1)
    scales = (Q(1, 2), Q(1, 4), Q(1, 4), Q(1, 4), Q(1, 4))
    for a in range(3):
        for b in range(3):
            coordinate_sum = sum(scale * ray[a] * ray[b]
                                 for scale, ray in zip(scales, rays))
            assert coordinate_sum == (Q(1, metric[a]) if a == b else 0)
    dots = [[sum(t * a * b for t, a, b in zip(metric, ar, br)) for br in rays]
            for ar in rays]
    norms = [dots[i][i] for i in range(5)]
    weights = [norms[i] * scales[i] for i in range(5)]
    overlaps = [[Q(dots[i][j]**2, norms[i] * norms[j]) for j in range(5)]
                for i in range(5)]
    costs = [Q(2 * ray[1]**2, norm) for ray, norm in zip(rays, norms)]
    for j in range(1, 5):
        assert overlaps[0][j] * costs[j] == 0

    mass = Q(0)
    loss = Interval(0)
    for j, k in combinations(range(1, 5), 2):
        pair_overlaps = (overlaps[0][j], overlaps[0][k], overlaps[j][k])
        cycle = Q(dots[0][j] * dots[j][k] * dots[k][0], norms[0] * norms[j] * norms[k])
        volume = 1 - sum(pair_overlaps) + 2 * cycle
        probability = weights[j] * weights[k] * volume
        mass += probability
        if j < 3 <= k:
            assert pair_overlaps == (Q(1, 2), Q(0), Q(1, 6))
            assert volume == Q(1, 3)
        # Either one projected cost vanishes or both overlaps with the pivot
        # vanish. There is no unknown mixed contribution.
        assert costs[j] * costs[k] == 0 or both_disconnected(pair_overlaps)
        loss += probability * local_envelope(
            pair_overlaps, volume, (costs[j], costs[k]), Q(1), Q(0)
        )
    assert mass == 1
    assert Q(1, 108) < loss.lo <= loss.hi < Q(1, 12)
    for j in range(1, 5):
        overlap = overlaps[0][j]
        a = costs[j]
        b = Q(3, 4) if j == 3 else (1 - overlap) / 2
        radicand = (1 - overlap) * (a + b)**2 + overlap * (a - b)**2
        assert radicand == (a + b)**2
    # The default has trace 1 and a_bi=3/4. The three trace credits total 1/4.
    assert Q(1, 4) - (1 - Q(3, 4)) / 2 == Q(1, 8)
    print("Indirect connecting loss > 1/108 with zero direct moments")
    print("Optimized pivot/default surplus = 1/8 on the connecting fixture")


def orthogonal_projection_check():
    value = local_envelope(
        (Q(1, 2), Q(1, 2), Q(1, 4)), Q(1, 4),
        (Q(1, 4), Q(1, 4)), Q(1), Q(0), weights=(Q(4), Q(1), Q(1)),
    )
    assert Q(0) < value.lo <= value.hi < Q(1)


def main():
    hesse_checks()
    connecting_checks()
    orthogonal_projection_check()


if __name__ == "__main__":
    main()
