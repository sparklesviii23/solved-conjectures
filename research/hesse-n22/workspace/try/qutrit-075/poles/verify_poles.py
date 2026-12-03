"""Rational and outward interval checks for the qutrit pole exclusions."""

from fractions import Fraction as F
from itertools import product
from math import isqrt

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

TARGET = F(3, 4)
SIMULTANEOUS_FIDELITIES = {
    6: F(8621, 10000),
    7: F(1277, 1500),
    8: F(1267, 1500),
    9: F(21, 25),
}
VOLUME_VISIBILITY = F(7577, 10000)
VOLUME_PROFILES = {
    5: (F(8225, 10000), F(768851, 10**6), -F(229394, 10**6)),
    6: (F(797, 1000), F(728504, 10**6), -F(135333, 10**6)),
    7: (F(78, 100), F(709862, 10**6), -F(95702, 10**6)),
    8: (F(7675, 10000), F(714572, 10**6), -F(71010, 10**6)),
    9: (VOLUME_VISIBILITY, F(72139, 100000), -F(55703, 10**6)),
}
EQUAL_TRACE_VOLUME_VISIBILITY = F(11573, 15000)
SHARP_ISOTROPIC_LOWER = F(793128, 1000000)


def sqrt_lower(value):
    scale = 10**20
    return F(isqrt(value.numerator * scale**2 // value.denominator), scale)


def sqrt_upper(value):
    return sqrt_lower(value) + F(1, 10**20)


def pure_pole_squared(condition_ratio):
    k = condition_ratio
    return F(16, 21) * k * (k + 8) / (k + 2)**2


def low_pole_pass(condition_ratio, secondary, target=TARGET):
    assert 0 < condition_ratio <= 1 and 0 <= secondary < F(1, 2)
    return (target + secondary)**2 <= (
        pure_pole_squared(condition_ratio) * (1 - 2 * secondary)**2
    )


def anisotropy_cap(isotropic_visibility, target=TARGET):
    return (isotropic_visibility - target) / (1 - isotropic_visibility)


def whitened_polar_pass(condition_ratio, fidelity, anisotropy, target=TARGET):
    assert 0 < condition_ratio <= 1 and 0 < fidelity <= 1
    assert 0 <= anisotropy <= 1
    root = sqrt_lower(condition_ratio)
    angle_sine = (1 - root) / (1 + root)
    if angle_sine**2 >= fidelity:
        return False
    leakage = (sqrt_upper(1 - fidelity) + sqrt_upper(fidelity) * angle_sine)**2
    return 3 * (1 + anisotropy) * leakage <= 2 * (1 - target)


def certify_volume_weights(count, visibility, a, b):
    """Check the affine moment bound on all c,x in [0,1]."""
    g = (1 - a - 3*b) / (count - 1)
    eta = F(1, 100000)
    fidelity = (1 + 2 * visibility) / 3
    threshold = sqrt_upper(fidelity / (1 - fidelity))
    assert a > 0 and 0 < a + b < 1 and b < 0 and b + g > 0

    def weight_upper(c):
        inverse_moment = 2 * (1 - c)
        if not inverse_moment:
            return eta
        bracket = max(F(0), threshold - 1 / sqrt_upper(inverse_moment))
        return eta + (1 - (a + b) * c) * bracket**2

    stack = [(F(0), F(1), 0)]
    leaves = 0
    while stack:
        lo, hi, depth = stack.pop()
        z = weight_upper(lo)
        if hi * max(F(0), z - a)**2 <= 4*z*(g + b*hi):
            leaves += 1
            continue
        assert depth < 35
        mid = (lo + hi) / 2
        stack.extend(((lo, mid, depth + 1), (mid, hi, depth + 1)))

    return leaves


def verify_poles():
    # In P=√p, Q=√q, R=√r the first identity bounds the pure dual trace.
    for p, q, r in product(range(5), repeat=3):
        lhs = (p*q+p*r-q*r)**2 - (p*p*q*q+p*p*r*r+q*q*r*r)
        assert lhs == 2*p*q*r*(p-q-r)
    # The second identity sums over the eight padded exposed-face weights.
    for p in range(4):
        assert (p-F(1, 8))**2*(6-16*p) == 10*p*p-16*p**3-F(7, 4)*p+F(3, 32)
    assert -F(7, 4) + 8*F(3, 32) == -1
    assert 1 - F(1, 2) / pure_pole_squared(F(1)) == F(11, 32) < F(3, 8)
    assert F(4, 9) * F(12, 7) == pure_pole_squared(F(1)) < F(8, 9)

    pole_rows = (
        (F(57, 100), F(2, 10000)),
        (F(3, 5), F(49, 10000)),
        (F(7, 10), F(184, 10000)),
        (F(4, 5), F(290, 10000)),
        (F(9, 10), F(376, 10000)),
        (F(1), F(447, 10000)),
    )
    for k, epsilon in pole_rows:
        r = 2 / (2 + k)
        t = r*r + (1-r)**2 / 2
        assert t == (4 + k*k/2) / (2 + k)**2
        assert pure_pole_squared(k) == F(32, 21) * (1 - t)
        assert low_pole_pass(k, epsilon)
    assert low_pole_pass(F(1), F(44749, 10**6))
    assert not low_pole_pass(F(1), F(44750, 10**6))

    # The sharp isotropic constant gives a radius for arbitrary cost tuples.
    c = (6 * SHARP_ISOTROPIC_LOWER - 1) / 4
    assert c > F(1, 2) and 8*c**3 - 6*c - 1 < 0
    near_hesse_radius_squared = (SHARP_ISOTROPIC_LOWER - TARGET) / (3*SHARP_ISOTROPIC_LOWER)
    assert F(1346, 10000)**2 < near_hesse_radius_squared < F(1347, 10000)**2
    assert near_hesse_radius_squared == F(599, 33047)

    caps = [anisotropy_cap((3*q - 1) / 2) for q in SIMULTANEOUS_FIDELITIES.values()]
    assert caps == [F(863, 4137), F(27, 223), F(17, 233), F(1, 24)]
    assert anisotropy_cap(VOLUME_VISIBILITY) == F(77, 2423)
    assert anisotropy_cap(EQUAL_TRACE_VOLUME_VISIBILITY) == F(323, 3427)
    assert anisotropy_cap(SHARP_ISOTROPIC_LOWER) == F(5391, 25859)

    # Illustrative ratio gates after discarding unrestricted labels.
    white_rows = (
        (6, F(87, 100), F(0)),
        (7, F(91, 100), F(0)),
        (8, F(95, 100), F(0)),
        (8, F(97, 100), F(1, 50)),
        (9, F(97, 100), F(0)),
        (9, F(99, 100), F(1, 50)),
    )
    for n, k, a in white_rows:
        assert whitened_polar_pass(k, SIMULTANEOUS_FIDELITIES[n], a)

    # The nominal interior is physically populated even at each fixed m.
    # For m in [1/9,1], take p_i=1/9 on the Hesse frame, traces
    # m once and (9-m)/8 eight times, spectrum fractions 3/4,1/4.
    interior = F(1, 4)
    anisotropy = 1 - 2*interior
    assert not low_pole_pass(F(1), interior)
    assert max(caps+[anisotropy_cap(SHARP_ISOTROPIC_LOWER)]) < anisotropy
    for m in (F(1, 9), F(1)):
        high = (9 - m) / 8
        assert m <= high <= 10*m and (m + 8*high)/9 == 1

    # A mixed Hesse tuple defeats both old branches and the scalar cuts.
    hesse_anisotropy = F(21, 100)
    assert hesse_anisotropy > anisotropy_cap(SHARP_ISOTROPIC_LOWER)
    sharp_upper = F(793129, 1000000)
    assert (8*((6*sharp_upper-1)/4)**3 - 6*((6*sharp_upper-1)/4) - 1) > 0
    assert hesse_anisotropy > anisotropy_cap(sharp_upper)
    normal_required_root_upper = 3 - 1 / (1 - hesse_anisotropy)
    assert normal_required_root_upper > 0 and normal_required_root_upper**2 > 3
    assert F(286391707545531, 389032572993674) < TARGET

    for n, profile in VOLUME_PROFILES.items():
        leaves = certify_volume_weights(n, *profile)
        print(f"Qutrit volume polar: n <= {n}, isotropic {profile[0]}, {leaves} interval leaves.")
    print("Qutrit v=3/4: trace-weighted mean anisotropy <=77/2423, max anisotropy <=1/24.")
    print("Qutrit v=3/4: pure-end limit in (0.044749, 0.044750); subframe gates verified.")
    print(f"Qutrit v=3/4: Hesse kernel radius squared {near_hesse_radius_squared}.")


if __name__ == "__main__":
    verify_poles()
