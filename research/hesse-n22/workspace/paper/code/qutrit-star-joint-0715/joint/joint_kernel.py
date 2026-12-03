"""Exact signed-STAR, paired-plane and planted common-data kernel."""
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import combinations
from math import isqrt
import json

from inherited import inherited

VISIBILITY = F(143, 200)
BETA = (1 - F(81649, 100000)) / 2
GATE_MIXTURE = tuple(map(F, ("24/25", "3/100", "1/200", "1/200")))
ROOT_GRID = 10**20


def radical(value):
    """Return a rational outward enclosure of the nonnegative square root."""
    assert value >= 0
    n = isqrt(value.numerator * ROOT_GRID**2 // value.denominator)
    lower = F(n, ROOT_GRID)
    upper = lower if lower**2 == value else F(n + 1, ROOT_GRID)
    assert lower**2 <= value <= upper**2
    return lower, upper


def polynomial(coeffs, x):
    result = F(0)
    for coefficient in reversed(coeffs):
        result = x * result + coefficient
    return result


@dataclass
class Contact:
    c: list
    x: list
    p: list
    s: list
    z: list

    @property
    def w(self):
        return [value / 3 for value in self.c]

    @property
    def d(self):
        return [(1 - row[i]) / 2 for i, row in enumerate(self.z)]

    def validate(self):
        n = len(self.c)
        labels = range(n)
        w, s, x, p = self.w, self.s, self.x, self.p
        assert 3 <= n <= 9 and all(0 < wi <= F(1, 3) for wi in w)
        assert len(s) == n and all(len(matrix) == n for matrix in (x, p, self.z))
        assert all(len(row) == n for matrix in (x, p, self.z) for row in matrix)
        assert sum(w) == 1 and min(s) > 0 and sum(wi * si for wi, si in zip(w, s)) == 1
        assert all(0 <= di <= F(1, 4) for di in self.d)
        excess = sum(self.c[i] * self.c[j] * x[i][j]**2 for i in labels for j in labels) - F(3, 2)
        assert excess >= 0
        for i in labels:
            assert x[i][i] == 1 and p[i][i] == 0
            assert sum(w[j] for j in labels if j != i) == 1 - w[i]
            assert sum(w[j] * x[i][j] for j in labels if j != i) == F(1, 3) - w[i]
            assert sum(w[j] * p[i][j] for j in labels if j != i) == F(1, 3)
            assert all(x[i][j] == x[j][i] and 0 <= x[i][j] and 0 <= p[i][j] <= 1 - x[i][j]
                       and self.z[i][j] == self.z[j][i] for j in labels)
            q = sum(self.c[j] * p[i][j]**2 for j in labels)
            t = sum(self.c[j] * x[i][j] * p[i][j] for j in labels)
            di = self.d[i]
            assert (di - 1 + 2 * q)**2 <= F(6, 5) * excess * (1 - 3 * di)**2
            assert (t - F(1, 4))**2 <= excess * (F(7, 40) - 2 * di / 5)


def oriented_binary(shift, s, t, a, b, d, e, u):
    """Coefficients of det(z I + shift I + A_j - A_i), after the leading 1."""
    D, L = s*s*d, t*t*e
    mid = D + L - s*t + u
    return (
        3*shift + t - s,
        3*shift**2 + 2*shift*(t-s) + mid,
        shift**3 + shift**2*(t-s) + shift*mid + D*b - L*a,
    )


def pinched_binary(shift, s, t, x, a, b):
    """Scaled characteristic coefficients of the ray plane and its normal.

    At x=1 the specified ray plane is degenerate and the 3D test applies.
    """
    if x == 1:
        return ()
    gap = 1 - x
    return (2*shift*gap+b-a, shift**2*gap+shift*(b-a)-a*b,
            (shift + t - s)*gap+a-b)


def max_local_overlap(s, t, x, a, b, d, e):
    """Upper enclosure for tr(A_i A_j) under arbitrary local phase."""
    if x == 1:
        return s*t
    y, z = a/(s*(1-x)), b/(t*(1-x))
    dy, dz = y*(1-y)-d, z*(1-z)-e
    assert min(dy, dz) >= 0
    return s*t*(x*y*z+(1-y)*(1-z)+2*radical(x*dy*dz)[1])


def binary_screen(v, data):
    """Return passing ordered binary assignments and enforce the joint failure domain."""
    alpha = (1-v)/3
    passed = []
    determinants = data.d
    for left, right in combinations(range(len(data.c)), 2):
        for i, j in ((left, right), (right, left)):
            s, t = data.s[i], data.s[j]
            x = data.x[i][j]
            a, b = s*data.p[i][j], t*data.p[j][i]
            d, e = determinants[i], determinants[j]
            u = s*t*data.z[i][j]
            shift = (1-2*alpha)*s-alpha*t
            ceiling = max_local_overlap(s, t, x, a, b, d, e)
            assert u <= ceiling
            if min(oriented_binary(shift, s, t, a, b, d, e, u)) <= 0:
                passed.append((i, j))
            else:
                assert shift > a >= 0
                assert all(coefficient > 0 for coefficient in pinched_binary(shift, s, t, x, a, b))
                assert min(oriented_binary(shift, s, t, a, b, d, e, ceiling)) > 0
    if not passed:
        assert max(data.s) < (1/alpha-2)*min(data.s)
    return passed


def plane_discriminant(x, a, b):
    return (1-x)*(a+b)**2 + x*(a-b)**2


def plane_opt(x, a, b):
    """Rational lower-score bound uses the upper enclosure for this cost."""
    lower, _ = radical(plane_discriminant(x, a, b))
    return (a+b-lower)/2


def plant_switch(alpha, x, s, t, a, b):
    return max(0, (alpha-BETA)*(1-x)*(s-t) - (1-2*BETA)*a + ((1-BETA)*x-BETA)*b)


def star_direct(wi, wj, x, p, bx, by, U, V):
    return (wj*polynomial(U, x) + wi*polynomial(V, x)
            + (wj*polynomial(by, x)-wi*polynomial(bx, x))*p)


def edge(v, coeffs, wi, si, wj, sj, x, pij, pji):
    """Return four rational parts and the common exact plane discriminant."""
    _, _, bx, by, U, V = coeffs
    alpha = (1-v)/3
    a, b = si*pij, sj*pji
    star = (si*star_direct(wi, wj, x, pij, bx, by, U, V)
            + sj*star_direct(wj, wi, x, pji, bx, by, U, V))
    half_cost = (a+b)/2
    pair = alpha*(si+sj)*(1-x)/2-half_cost
    plant = ((alpha-BETA)*(si+sj)*(1-x) + (BETA-(1-BETA)*x)*(a+b)
             + plant_switch(alpha, x, si, sj, a, b) + plant_switch(alpha, x, sj, si, b, a))
    return (star, pair, plant, -half_cost), plane_discriminant(x, a, b)


def evaluate(v, coeffs, data, theta):
    """Return the mixed bound and four branch bounds on one physical tuple."""
    assert len(theta) == 4 and min(theta) >= 0 and sum(theta) == 1
    w, s, x, p = data.w, data.s, data.x, data.p
    labels = range(len(w))
    alpha = (1-v)/3
    raw, same, *_ = coeffs
    default = min(labels, key=s.__getitem__)
    m = s[default]
    least = [m*(alpha-F(1, 2)+p[default][i]/2) for i in labels]
    switches = [max(s[r]*(alpha-F(1, 2)+p[r][i]/2)-least[i] for r in labels) for i in labels]
    # Sum_i w_i a_di/2 = m/6 by the row sum, including the zero diagonal.
    assert sum(wi*li for wi, li in zip(w, least)) == -v*m/3
    constants = (
        raw-v+3*v*same*sum(wi**3*si for wi, si in zip(w, s)),
        alpha-v*m/3+sum(wi*switch for wi, switch in zip(w, switches)),
        alpha,
        2*alpha-v*m/3,
    )
    dot = lambda values: sum(amount*value for amount, value in zip(theta, values))
    total = dot(constants)
    bounds = list(constants)
    for i, j in combinations(labels, 2):
        terms, discriminant = edge(v, coeffs, w[i], s[i], w[j], s[j], x[i][j], p[i][j], p[j][i])
        mass = 3*w[i]*w[j]
        mixed_polynomial = dot(terms)
        mixed_radical_weight = (theta[1]+theta[3])/2
        root_lower, _ = radical(discriminant)
        total += mass*(mixed_polynomial+mixed_radical_weight*root_lower)
        star, pair, plant, uncond = terms
        branch_edge = (star, pair+root_lower/2, plant, uncond+root_lower/2)
        bounds = [old+mass*term for old, term in zip(bounds, branch_edge)]
    assert total == dot(bounds)
    # Audit the directed forms against the exchanged edge accumulation.
    _, _, bx, by, U, V = coeffs
    expected_star = constants[0] + sum(3*w[i]*s[i]*w[j]*star_direct(w[i], w[j], x[i][j],
                                            p[i][j], bx, by, U, V)
                                      for i in labels for j in labels if i != j)
    assert bounds[0] == expected_star
    expected_pair = alpha+sum(w[i]*(least[i]+switches[i]) for i in labels)
    expected_pair += sum(3*w[i]*w[j]*(alpha*(1-x[i][j])*s[j]
                         - plane_opt(x[i][j], s[i]*p[i][j], s[j]*p[j][i]))/2
                         for i in labels for j in labels if i != j)
    moments = [sum(3*w[j]*x[i][j]*p[i][j] for j in labels) for i in labels]
    expected_plant = 1-v-BETA-(1-BETA)*sum(w[i]*s[i]*moments[i] for i in labels)
    expected_plant += sum(3*w[i]*w[j]*plant_switch(alpha, x[i][j], s[i], s[j],
                           s[i]*p[i][j], s[j]*p[j][i]) for i in labels for j in labels if i != j)
    assert bounds[1] == expected_pair and bounds[2] == expected_plant
    return total, tuple(bounds)


def inputs(moment):
    """Reconstruct the shared central tuple, four physical fixtures and two Hesse fixtures."""
    from deleted import m, multiply
    from replay import load
    from shared_tuple import family
    from tomography import joint_gram

    def pair_data(c, x, p, s):
        return Contact(c, x, p, s, joint_gram(x, p))

    flux = list(map(F, (".48", ".35", ".63")))
    e = [F(k, 100) for k in (48, 50, 49) for _ in range(3)]
    central = pair_data(*family(flux, e, F(63, 100)))
    assert central.d == [ei*(1-ei) for ei in e]
    yield "central", central
    for name in sorted(item for item in moment.namelist() if item.startswith("fixtures/")):
        _, P, c, A, s = load(json.loads(moment.read(name)))
        labels = range(len(c))
        x = [[m.tr(multiply(P[i], P[j])) for j in labels] for i in labels]
        p = [[m.tr(multiply(A[i], P[j]))/s[i] for j in labels] for i in labels]
        data = pair_data(c, x, p, s)
        assert all(data.z[i][j]*s[i]*s[j] == m.tr(multiply(A[i], A[j]))
                   for i in labels for j in labels)
        yield name.removeprefix("fixtures/").removesuffix(".json"), data
    for name, e in (("isotropic Hesse", F(1, 2)), ("mixed Hesse", F(79, 200))):
        data = pair_data(*family([F(1, 2)]*3, [e]*9, F(1)))
        assert data.d == [e*(1-e)]*9
        assert data.p[0][1] == 3*e/4 and data.p[0][3] == F(1, 2)-e/4
        yield name, data


def verify(archive=None):
    """Replay all seven Gate 0 fixtures and return name, mixture floor and pass count."""
    expected_counts = {
        "central": 0,
        "belt": 51,
        "heterogeneous": 50,
        "polar_failure": 48,
        "portfolio": 51,
        "isotropic Hesse": 0,
        "mixed Hesse": 0,
    }
    result = []
    with inherited(archive) as moment:
        from pairs import polynomials
        from tomography import binary

        coeffs = polynomials(VISIBILITY)
        for name, data in inputs(moment):
            data.validate()
            passes = binary_screen(VISIBILITY, data)
            assert sorted(passes) == sorted(binary(VISIBILITY, data.x, data.p, data.s)[2])
            assert len(passes) == expected_counts[name]
            lower, branches = evaluate(VISIBILITY, coeffs, data, GATE_MIXTURE)
            if name == "central":
                assert min(data.s) == F(63, 100) and branches[0] > F(201, 10000)
                assert max(branches[1:]) < 0
            rounded = lambda value: F((100000 * value).__floor__(), 100000)
            floor = rounded(lower)
            assert floor > F(3, 250)
            print("Gate 0", name, "STAR/conditional/planted/unconditional lower bounds",
                  *(str(rounded(value)) for value in branches), "mixture >=", floor,
                  "passing binaries", len(passes), flush=True)
            result.append((name, floor, len(passes)))
    assert {name for name, _, _ in result} == set(expected_counts) and len(result) == 7
    return result


if __name__ == "__main__":
    verify()
