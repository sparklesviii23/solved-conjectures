"""Rational certificates for two local volume-polar majorant obstructions."""

from dataclasses import dataclass
from fractions import Fraction
from itertools import combinations, permutations
from math import isqrt


Q = Fraction


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


@dataclass(frozen=True)
class Interval:
    low: Fraction
    high: Fraction

    @classmethod
    def exact(cls, value):
        return cls(Q(value), Q(value))

    def __add__(self, other):
        return Interval(self.low + other.low, self.high + other.high)

    def __sub__(self, other):
        return Interval(self.low - other.high, self.high - other.low)

    def __mul__(self, other):
        products = (
            self.low * other.low,
            self.low * other.high,
            self.high * other.low,
            self.high * other.high,
        )
        return Interval(min(products), max(products))

    def __truediv__(self, other):
        require(other.low > 0, "positive interval divisor required")
        return self * Interval(1 / other.high, 1 / other.low)

    def sqrt(self):
        require(self.low >= 0, "nonnegative square-root interval required")
        scale = 10**40

        def floor_scaled_sqrt(value):
            return isqrt(value.numerator * scale**2 // value.denominator)

        return Interval(
            Q(floor_scaled_sqrt(self.low), scale),
            Q(floor_scaled_sqrt(self.high) + 1, scale),
        )


def singular_value_sum(delta, z):
    determinant_root = Interval.exact(delta).sqrt()

    def polynomial(u):
        value = Interval.exact((u * u - 3) ** 2 / 4 - (Q(5, 2) - z))
        return value - Interval.exact(2 * u) * determinant_root

    low, high = Q(2), Q(3)
    require(polynomial(low).high < 0, "quartic lower endpoint")
    require(polynomial(high).low > 0, "quartic upper endpoint")
    for _ in range(75):
        mid = (low + high) / 2
        enclosure = polynomial(mid)
        if enclosure.high < 0:
            low = mid
        elif enclosure.low > 0:
            high = mid
        else:
            break
    return Interval(low, high)


def leakage(a, b, cost_det, delta, z):
    # Here x=y=1/4 and s_i=1. The formulas in the proof are evaluated
    # using outward interval arithmetic after checking physicality.
    exact = Interval.exact
    r_squared = Q(9, 16) - delta
    tau_real = (delta + z - Q(5, 8)) / 2
    tau_imag_squared = r_squared / 16 - tau_real * tau_real
    require(
        0 <= z <= 1 and delta > 0 and r_squared > 0 and tau_imag_squared >= 0,
        "physical triple geometry",
    )
    real_h = (Q(3, 4) * (a + b) - delta) / 2
    imag_h_squared = r_squared * (a * b - delta * cost_det) - real_h * real_h
    require(
        a > 0 and b > 0 and cost_det >= 0 and imag_h_squared >= 0,
        "physical cost compression",
    )

    determinant_root = exact(delta).sqrt()
    u = singular_value_sum(delta, z)
    pair_sum = (u * u - exact(3)) / exact(2)
    denominator = u * pair_sum - determinant_root
    denominator_squared = denominator * denominator
    C = u / determinant_root
    J = exact(1) + C * exact(Q(3, 4))
    j_squared = J * J
    c_squared_r = C * C * exact(r_squared)
    beta_squared = (
        (j_squared + c_squared_r) * exact(Q(1, 4))
        - exact(2 * tau_real) * J * C
    ) / denominator_squared
    q_real = (
        (j_squared + c_squared_r) * exact(tau_real)
        - C * J * exact(r_squared / 2)
    ) / denominator_squared
    q_imag = (
        (j_squared - c_squared_r) * exact(tau_imag_squared).sqrt()
        / denominator_squared
    )
    return beta_squared * exact(a + b) + exact(2 / r_squared) * (
        q_real * exact(real_h) + q_imag * exact(imag_h_squared).sqrt()
    )


def check_between(value, lower, upper, message):
    require(lower < value.low <= value.high < upper, message)


def field_sum(terms):
    real, omega = 0, 0
    for a, b in terms:
        real += a
        omega += b
    return real, omega


def field_product(left, right):
    a, b = left
    c, d = right
    return a * c - b * d, a * d + b * c - b * d


def field_conjugate(value):
    a, b = value
    return a - b, -b


def field_norm(value):
    a, b = value
    return a * a - a * b + b * b


def fixture_determinant(columns):
    def signed_term(perm):
        sign = (-1) ** sum(perm[i] > perm[j] for i, j in combinations(range(3), 2))
        product = field_product(columns[0][perm[0]], columns[1][perm[1]])
        a, b = field_product(product, columns[2][perm[2]])
        return sign * a, sign * b

    return Q(field_norm(field_sum(map(signed_term, permutations(range(3))))), 8)


def check_hesse_fixture():
    columns = []
    for pivot in range(3):
        for phase in [(-1, 0), (0, -1), (1, 1)]:
            column = [(0, 0)] * 3
            column[(pivot + 1) % 3] = (1, 0)
            column[(pivot + 2) % 3] = phase
            columns.append(column)

    for row in range(3):
        for col in range(3):
            entries = (
                field_product(v[row], field_conjugate(v[col])) for v in columns
            )
            require(field_sum(entries) == (6 * (row == col), 0), "Hesse tightness")

    for first, second in combinations(columns, 2):
        inner = field_sum(
            field_product(field_conjugate(a), b) for a, b in zip(first, second)
        )
        require(field_norm(inner) == 1, "Hesse squared overlap")

    for i in range(9):
        neighbors = [j for j in range(9) if j != i]
        determinant_rows = dict.fromkeys(neighbors, Q(0))
        counts = [0, 0, 0]
        for j, k in combinations(neighbors, 2):
            delta = fixture_determinant([columns[i], columns[j], columns[k]])
            require(delta in (0, Q(3, 8)), "Hesse determinant values")
            determinant_rows[j] += delta
            determinant_rows[k] += delta
            if delta:
                same_group = (i // 3 == j // 3) + (i // 3 == k // 3)
                counts[same_group] += 1
        require(counts == [12, 12, 0], "Hesse determinant class counts")
        require(set(determinant_rows.values()) == {Q(9, 4)}, "Hesse determinant rows")


def main():
    check_hesse_fixture()
    low = Q(237, 800)
    high = Q(321, 800)
    isotropic = Q(3, 8)
    quarter = Q(1, 4)
    hesse_delta = Q(3, 8)

    # Two low-cost neighbors and six high-cost neighbors per pivot.
    # Every positive-volume triple of the genuine Hesse frame has delta=3/8.
    mass_lh = Q(12, 9) * hesse_delta
    mass_hh = Q(12, 9) * hesse_delta
    require(mass_lh == mass_hh == Q(1, 2), "Hesse determinant mass")

    cost_det = Q(79 * 121, 200**2)
    true_iso = leakage(isotropic, isotropic, Q(1, 4), hesse_delta, quarter)
    true_lh = leakage(low, high, cost_det, hesse_delta, quarter)
    true_hh = leakage(high, high, cost_det, hesse_delta, quarter)
    true_mixed = Interval.exact(Q(1, 2)) * (true_lh + true_hh)
    check_between(true_iso, Q(6895, 10**5), Q(6896, 10**5), "isotropic envelope")
    check_between(true_mixed, Q(7460, 10**5), Q(7461, 10**5), "mixed envelope")

    rank_one_iso = leakage(isotropic, isotropic, 0, hesse_delta, quarter)
    rank_one_lh = leakage(low, high, 0, hesse_delta, quarter)
    rank_one_hh = leakage(high, high, 0, hesse_delta, quarter)
    rank_one_mixed = Interval.exact(Q(1, 2)) * (rank_one_lh + rank_one_hh)
    check_between(rank_one_iso, Q(13488, 10**5), Q(13489, 10**5), "isotropic obstruction")
    check_between(rank_one_mixed, Q(13390, 10**5), Q(13391, 10**5), "mixed obstruction")

    print("Scalar envelope, isotropic Hesse score in (6895/100000, 6896/100000)")
    print("Scalar envelope, mixed Hesse score in (7460/100000, 7461/100000)")
    print("Determinant-free majorant, isotropic Hesse score > 13488/100000")
    print("Determinant-free majorant, mixed Hesse score > 13390/100000")

    # Each integral count below is multiplied by the common neighbor weight 1/3.
    ll = (Q(0), Q(1))
    lh = (Q(3, 8), Q(1, 8))
    hh = (Q(3, 10), Q(3, 10))
    for field, required_sum in [(0, Q(9, 4)), (1, Q(7, 4))]:
        require(ll[field] + 6 * lh[field] == required_sum, "low-neighbor row")
        require(2 * lh[field] + 5 * hh[field] == required_sum, "high-neighbor row")
    require((ll[0] + 12 * lh[0] + 15 * hh[0]) / 9 == 1, "pivot determinant mass")
    require(low == Q(3, 4) * Q(79, 200), "degenerate LL physical minimum")

    mixed_lh = leakage(low, high, cost_det, *lh)
    mixed_hh = leakage(high, high, cost_det, *hh)
    mixed_bound = Interval.exact(Q(1, 2)) * (mixed_lh + mixed_hh)
    check_between(mixed_bound, Q(8431, 10**5), Q(8432, 10**5), "moment obstruction")
    print("Mixed fixed-spectrum first-moment majorant score > 8431/100000")


if __name__ == "__main__":
    main()
