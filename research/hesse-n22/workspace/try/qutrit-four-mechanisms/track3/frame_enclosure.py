"""Exact frame enclosure from try/qutrit-clock-84-test/cert/verify_primal.py."""

from fractions import Fraction as F
from math import isqrt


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
