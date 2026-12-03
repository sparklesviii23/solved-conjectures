"""Rational replay of local 84-clock primal certificates."""

from fractions import Fraction as F
from itertools import combinations
from math import isqrt
import gzip
import json
import pkgutil


class Complex:
    def __init__(self, re=0, im=0):
        self.re, self.im = F(re), F(im)

    def __add__(self, other):
        other = promote(other)
        return Complex(self.re + other.re, self.im + other.im)

    __radd__ = __add__

    def __neg__(self):
        return Complex(-self.re, -self.im)

    def __sub__(self, other):
        return self + -promote(other)

    def __rsub__(self, other):
        return promote(other) + -self

    def __mul__(self, other):
        other = promote(other)
        return Complex(self.re*other.re - self.im*other.im,
                       self.im*other.re + self.re*other.im)

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = promote(other)
        mul = self * other.conj()
        denom = other.abs2()
        return Complex(mul.re/denom, mul.im/denom)

    def __rtruediv__(self, other):
        return promote(other)/self

    def conj(self):
        return Complex(self.re, -self.im)

    def abs2(self):
        return self.re*self.re + self.im*self.im

    def __bool__(self):
        return bool(self.re or self.im)

    def __eq__(self, other):
        other = promote(other)
        return self.re == other.re and self.im == other.im


def promote(value):
    return value if isinstance(value, Complex) else Complex(value)


def sqrt_up(value, denom=10**30):
    scaled = value * denom**2
    return F(isqrt(scaled.numerator // scaled.denominator) + 1, denom)


def sqrt_down(value, denom=10**30):
    scaled = value * denom**2
    return F(isqrt(scaled.numerator // scaled.denominator), denom)


def add(A, B):
    return [[a+b for a, b in zip(row_a, row_b)] for row_a, row_b in zip(A, B)]


def sub(A, B):
    return [[a-b for a, b in zip(row_a, row_b)] for row_a, row_b in zip(A, B)]


def scale(c, A):
    return [[a*c for a in row] for row in A]


def identity(n=3):
    return [[Complex(i == j) for j in range(n)] for i in range(n)]


def dagger(A):
    return [[a.conj() for a in row] for row in zip(*A)]


def dot(A, B):
    return [[sum(a*b for a, b in zip(row, column)) for column in zip(*B)] for row in A]


def trace(A):
    return sum(A[j][j] for j in range(len(A)))


def frob_up(A):
    return sqrt_up(sum(a.abs2() for row in A for a in row))


def invert(A):
    n = len(A)
    augmented = [list(row) + [int(i == j) for j in range(n)] for i, row in enumerate(A)]
    for i in range(n):
        pivot = next(j for j in range(i, n) if augmented[j][i])
        augmented[i], augmented[pivot] = augmented[pivot], augmented[i]
        value = augmented[i][i]
        augmented[i] = [a/value for a in augmented[i]]
        for j in range(n):
            if j != i:
                multiplier = augmented[j][i]
                augmented[j] = [a-multiplier*b for a, b in zip(augmented[j], augmented[i])]
    return [row[n:] for row in augmented]


def det3(A):
    a, b, c = A
    return a[0]*(b[1]*c[2]-b[2]*c[1]) - a[1]*(b[0]*c[2]-b[2]*c[0]) + a[2]*(b[0]*c[1]-b[1]*c[0])


def positive_definite(A):
    assert A == dagger(A)
    assert A[0][0].re > 0
    assert A[0][0].re*A[1][1].re > A[0][1].abs2()
    assert det3(A).re > 0


def from_tokens(vector, denom):
    return [Complex(F(re, denom), F(im, denom)) for re, im in vector]


def matrix_sum(matrices):
    total = scale(0, identity())
    for matrix in matrices:
        total = add(total, matrix)
    return total


def inner(a, b):
    return sum(x.conj()*y for x, y in zip(a, b))


def projector(ray):
    denom = inner(ray, ray).re
    assert denom > 0
    return [[a*b.conj()/denom for b in ray] for a in ray]


def rounded_basis(vectors, denom):
    a, b = (from_tokens(row, denom) for row in vectors)
    h = inner(a, b)/inner(a, a)
    b = [y-x*h for x, y in zip(a, b)]
    P, Q = projector(a), projector(b)
    assert dot(P, Q) == scale(0, P)
    return P, Q, sub(sub(identity(), P), Q)


def hermitian_coords(A):
    return [A[0][0].re, A[1][1].re, A[2][2].re,
            A[0][1].re, A[0][1].im, A[0][2].re, A[0][2].im,
            A[1][2].re, A[1][2].im]


def from_coords(coords):
    a, b, c, re01, im01, re02, im02, re12, im12 = coords
    z01, z02, z12 = Complex(re01, im01), Complex(re02, im02), Complex(re12, im12)
    return [[Complex(a), z01, z02],
            [z01.conj(), Complex(b), z12],
            [z02.conj(), z12.conj(), Complex(c)]]


def inf_norm(A):
    return max(sum(abs(value) for value in row) for row in A)


def frame_certificate(data):
    rays = [from_tokens(row, data.get("rays_denom", data["denom"])) for row in data["rays"]]
    P = [projector(ray) for ray in rays]
    if data.get("exact_hesse"):
        omega = Complex(F(-1, 2), sqrt_down(F(3))/2)
        hesse = []
        for j in range(3):
            for phase in [Complex(1), omega, omega.conj()]:
                ray = [Complex(0), Complex(1), -phase]
                ray = ray[-j:] + ray[:-j]
                hesse.append([[a*b.conj()/2 for b in ray] for a in ray])
        # Replace the rounded square root by its algebraic value. The
        # unnormalized ray has norm sqrt(2) and moves by < 10^-30.
        return P, max(frob_up(sub(p, q)) for p, q in zip(P, hesse)) + F(1, 10**29)

    defect = sub(matrix_sum(P), scale(3, identity()))
    if not any(hermitian_coords(defect)):
        return P, F(0)

    # Solve for a true Parseval center using a common Hermitian perturbation.
    # In the real case restrict to real symmetric matrices so existence also
    # guarantees a jointly real center.
    real_frame = all(not value.im for ray in rays for value in ray)
    axes = [0, 1, 3, 5, 7] if real_frame else [0, 1, 3, 4, 5, 6, 7, 8]
    jacobian_columns = []
    for axis in axes:
        direction = [int(j == axis) for j in range(9)]
        direction[2] = -sum(direction[:2])
        H = from_coords(direction)
        derivative = []
        for Q in P:
            HQ = dot(H, Q)
            derivative.append(sub(add(HQ, dagger(HQ)), scale(2*trace(HQ), Q)))
        coords = hermitian_coords(matrix_sum(derivative))
        jacobian_columns.append([coords[j] for j in axes])
    jacobian_inverse = invert([list(row) for row in zip(*jacobian_columns)])
    defect_coords = [hermitian_coords(defect)[j] for j in axes]
    newton_step = max(abs(sum(a*b for a,b in zip(row, defect_coords))) for row in jacobian_inverse)
    radius = F(data["center_radius"])
    assert 0 < 6*radius <= F(1, 4)
    inverse_norm = inf_norm(jacobian_inverse)
    assert newton_step + inverse_norm*6480*radius**2 < radius
    assert inverse_norm*11664*radius < 1
    return P, 48*radius


def contrast(P, triple):
    i, j, k = triple
    root = sqrt_down(F(3))/2
    omega = Complex(F(-1, 2), root)
    return add(P[i], add(scale(omega.conj(), P[j]), scale(omega, P[k])))


def check_contrast_location(data, P, center_error):
    if "contrast_location" not in data:
        return
    row = data["contrast_location"]
    error = F(1, 10**30) + 6*center_error
    C = contrast(P, row["triple"])
    v = from_tokens(row["direction"], data["denom"])
    image = dot(C, [[x] for x in v])
    threshold = F(row["threshold"])
    bound = frob_up(image)/sqrt_down(inner(v, v).re) + error
    assert bound < threshold
    print("  triple {} has least singular value < {}".format(tuple(row["triple"]), threshold))
    if row["full_rank"]:
        # Expand the three column replacements in det(C_actual)-det(C_nom).
        # The rounded omega values give nominal column norms <= 3.
        det_error = 3*error*(3+error)**2
        for triple in combinations(range(9), 3):
            assert det3(contrast(P, triple)).abs2() > det_error**2
        print("  all 84 contrasts are invertible at the center")


def polar_bound(P, triple, row, total_radius, denom):
    C = contrast(P, triple)
    S = [from_tokens(values, denom) for values in row["cayley"]]
    assert S == scale(-1, dagger(S))
    I = identity()
    phase = [Complex(1), Complex(-1), Complex(0, 1), Complex(0, -1)][row["phase"]]
    Q = scale(phase, dot(add(I, S), invert(sub(I, S))))
    QC = dot(dagger(Q), C)
    H = scale(F(1, 2), add(QC, dagger(QC)))
    sigma = F(row["sigma"])
    assert sigma > 0
    positive_definite(sub(H, scale(sigma, I)))
    assert F(1, 10**30) + 6*total_radius < sigma
    # The two rounded omega terms total less than 10^-30 in
    # Frobenius norm. A projector displacement r contributes at most 6r.
    return Q, 2*(frob_up(sub(QC, H)) + F(1, 10**30) + 6*total_radius)/sigma


def verify_clock(P, row, total_radius, denom):
    triple = row["triple"]
    Q, polar_error = polar_bound(P, triple, row, total_radius, denom)
    B = rounded_basis(row["vectors"], denom)
    phases = from_tokens(row["eigenvalues"], denom)
    N = matrix_sum(scale(value, proj) for value, proj in zip(phases, B))
    rho = frob_up(sub(Q, N)) + polar_error
    gap = min(sqrt_down((a-b).abs2()) for a, b in combinations(phases, 2))
    assert 2*rho < gap
    return B, rho/(gap-rho)


def simulator_residuals(data, P, values, total_radius, v, a):
    N = data["denom"]
    probs = [F(row["weight"], N) for row in data["clocks"]]
    assert all(weight >= 0 for weight in probs)
    assert sum(probs) == 1
    for row in data["clocks"]:
        responses = row["responses"]
        assert len(responses) == 3
        assert all(len(q) == 9 and sum(q) == N and all(weight >= 0 for weight in q)
                   for q in responses)
    residuals = []
    for label, p in enumerate(P):
        target = add(scale(v/3, p), scale((1-v)/9, identity()))
        target = sub(target, scale((1-a)/9, identity()))
        rounded = scale(0, identity())
        error = F(0)
        for row, (basis, bound), w in zip(data["clocks"], values, probs):
            for q, projector_b in zip(row["responses"], basis):
                coefficient = a*w*F(q[label], N)
                rounded = add(rounded, scale(coefficient, projector_b))
                error += coefficient*bound
        residual = max(abs(value) for value in hermitian_coords(sub(target, rounded)))
        residuals.append(residual + error + v*total_radius/3)
    return residuals


def final_bounds(data, P, center_error, radius, v, basis_verifier=verify_clock):
    total_radius = center_error + radius
    assert radius >= 0
    N = data["denom"]
    values = [basis_verifier(P, row, total_radius, N) for row in data["clocks"]]
    h = F(data["visibility"])
    assert v < h <= 1
    a = v/h
    residuals = simulator_residuals(data, P, values, total_radius, v, a)
    reserve = data["reserve"]
    axes = [0, 1, 2, 3, 5, 7] if data["real"] else range(9)
    assert len(reserve) == len({tuple(entry) for entry in reserve}) == len(axes)
    assert all(0 <= b < len(values) and 0 <= j < 3 for b, j in reserve)
    count = len({basis for basis, _ in reserve})
    columns = [hermitian_coords(values[b][0][j]) for b, j in reserve]
    A_nom = [[col[i] for col in columns] for i in axes]
    inverse_norm = inf_norm(invert(A_nom))
    perturbation = inverse_norm*sum(values[b][1] for b, _ in reserve)
    assert perturbation < 1
    inverse_bound = inverse_norm/(1-perturbation)
    # Correct labels 0..7 independently and let label 8 absorb the
    # negative sum, preserving each basis column's total probability.
    correction = inverse_bound*sum(residuals[:8])
    budget = (1-a)/(9*count)
    assert correction < budget
    return max(residuals), correction/budget


def verify_binary_ball(data, P, center_error, radius):
    v = F(3, 4)
    a = v/F(data["visibility"])
    values = [verify_clock(P, row, center_error, data["denom"]) for row in data["clocks"]]
    residuals = simulator_residuals(data, P, values, center_error, v, a)
    # Hermitian coordinate infinity norm gives an operator norm bound with
    # factor at most six. The fixed center clocks retain these errors
    # throughout the ball. The target varies by v*radius/3.
    assert 2*(6*max(residuals) + v*radius/3) < (1-a)/8



def verify_data(data):
    P, center_error = frame_certificate(data)
    if data["real"]:
        assert all(not value.im for projector_p in P for row in projector_p for value in row)
        assert not data.get("exact_hesse")
    radius = F(data["ball_radius"])
    visibility = F(data["center_visibility"])
    assert radius > 0 and visibility > F(3, 4)
    triples = [tuple(row["triple"]) for row in data["clocks"]]
    assert len(triples) == len(set(triples))
    assert set(triples) <= set(combinations(range(9), 3))
    assert len(P) == 9
    residual, budget_used = final_bounds(data, P, center_error, radius, F(3, 4))
    final_bounds(data, P, center_error, F(0), visibility)
    scope = "real-frame clock" if data["real"] else "restricted clock"
    print("{}: center v >= {}, v=3/4 {} ball radius {}, "
          "{} retained bases, exact residual <= {}, repair budget used <= {}".format(
              data["name"], visibility, scope, radius, len(data["clocks"]),
              F(-(-residual*10**12//1), 10**12),
              F(-(-budget_used*10**6//1), 10**6)))
    check_contrast_location(data, P, center_error)
    if data.get("binary_radius"):
        binary_radius = F(data["binary_radius"])
        assert binary_radius > 0
        verify_binary_ball(data, P, center_error, binary_radius)
        print("  v=3/4 unrestricted projective ball radius {} via binary correction".format(
            binary_radius))


def verify():
    resource = pkgutil.get_data(__name__, "primal.json.gz")
    assert resource is not None, "Missing primal certificate data"
    records = json.loads(gzip.decompress(resource))
    for data in records:
        verify_data(data)
    return records


if __name__ == "__main__":
    from pathlib import Path
    for case in json.loads(gzip.decompress(Path(__file__).with_name("primal.json.gz").read_bytes())):
        verify_data(case)
