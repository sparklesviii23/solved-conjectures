"""Validate exact finite primal simulators and global matrix-majorant certificates."""

from dataclasses import dataclass
from fractions import Fraction
from itertools import combinations_with_replacement, product


def rational(value):
    if type(value) not in (int, str, Fraction):
        raise ValueError("use integers or exact strings for rational scalars")
    return Fraction(value)


@dataclass(frozen=True)
class Gaussian:
    re: Fraction = Fraction(0)
    im: Fraction = Fraction(0)

    @staticmethod
    def read(value):
        if isinstance(value, Gaussian):
            return value
        if isinstance(value, list) and len(value) == 2:
            return Gaussian(*map(rational, value))
        return Gaussian(rational(value))

    def __add__(self, other):
        other = self.read(other)
        return Gaussian(self.re + other.re, self.im + other.im)

    __radd__ = __add__

    def __neg__(self):
        return Gaussian(-self.re, -self.im)

    def __sub__(self, other):
        return self + -self.read(other)

    def __mul__(self, other):
        other = self.read(other)
        return Gaussian(self.re * other.re - self.im * other.im, self.re * other.im + self.im * other.re)

    __rmul__ = __mul__

    def conjugate(self):
        return Gaussian(self.re, -self.im)

    def real(self):
        if self.im:
            raise ValueError("expected a real Gaussian rational")
        return self.re


ZERO = Gaussian()
I = [[Gaussian.read(int(j == k)) for k in range(4)] for j in range(4)]


def matrix(data):
    if len(data) != 4 or any(len(row) != 4 for row in data):
        raise ValueError("expected a 4 by 4 matrix")
    return [[Gaussian.read(entry) for entry in row] for row in data]


def scale(A, c):
    return [[entry * c for entry in row] for row in A]


def add(*matrices):
    return [[sum(A[i][j] for A in matrices) for j in range(4)] for i in range(4)]


def adjoint(A):
    return [[entry.conjugate() for entry in col] for col in zip(*A)]


def multiply(A, B):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*B)] for row in A]


def cayley(chart, denominator):
    require(type(denominator) is int and denominator > 0, "invalid Cayley denominator")
    K = scale(matrix(chart), Fraction(1, denominator))
    require(adjoint(K) == scale(K, -1), "Cayley chart must be skew-Hermitian")
    left = add(I, scale(K, -1))
    augmented = [a + b for a, b in zip(left, I)]
    for col in range(4):
        try:
            pivot = next(row for row in range(col, 4) if augmented[row][col] != ZERO)
        except StopIteration as exc:
            raise ValueError("Cayley denominator matrix is singular") from exc
        augmented[col], augmented[pivot] = augmented[pivot], augmented[col]
        scalar = augmented[col][col]
        inverse = scalar.conjugate() * (1 / (scalar.re**2 + scalar.im**2))
        augmented[col] = [x * inverse for x in augmented[col]]
        for row in range(4):
            if row != col:
                multiplier = augmented[row][col]
                augmented[row] = [x - multiplier*y for x, y in zip(augmented[row], augmented[col])]
    return add(scale([row[4:] for row in augmented], 2), scale(I, -1))


def trace(A):
    return sum(A[i][i] for i in range(4)).real()


def pairing(A, B):
    return sum(A[i][j] * B[j][i] for i in range(4) for j in range(4)).real()


def positive(A):
    if A != adjoint(A):
        return False
    A = [row.copy() for row in A]
    for k in range(4):
        pivot = A[k][k].real()
        if pivot < 0:
            return False
        if pivot == 0:
            if any(A[k][j] != ZERO for j in range(k+1, 4)):
                return False
            continue
        for i in range(k+1, 4):
            for j in range(k+1, 4):
                A[i][j] = A[i][j] - A[i][k] * A[k][j] * (1 / pivot)
    return True


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def depolarize(A, v):
    return add(scale(A, v), scale(I, (1-v)*trace(A)/4))


def pauli_matrices():
    i = Gaussian.read([0, 1])
    pauli = [
        [[1, 0], [0, 1]],
        [[0, 1], [1, 0]],
        [[0, -i], [i, 0]],
        [[1, 0], [0, -1]],
    ]
    return [matrix([[P[r//2][s//2] * Q[r%2][s%2] for s in range(4)] for r in range(4)])
            for by, (P, Q) in enumerate(product(pauli, repeat=2)) if by]


def certify_primal(E, cert):
    v = rational(cert["visibility"])
    mixture = rational(cert.get("scale", 1))
    require(0 <= v <= 1 and 0 <= mixture <= 1, "invalid visibility or mixture scale")
    outcomes = [add() for _ in E]
    total = Fraction(0)
    for entry in cert["strategies"]:
        weight = rational(entry["weight"])
        unitary = (cayley(entry["chart"], cert["chart_denominator"])
                   if "chart" in entry else matrix(entry["unitary"]))
        require(weight >= 0 and multiply(adjoint(unitary), unitary) == I, "invalid weight or basis")
        labels = entry["labels"]
        require(len(labels) == 4 and all(type(a) is int and 0 <= a < len(E) for a in labels), "invalid labels")
        for k, a in enumerate(labels):
            projector = [[unitary[i][k] * unitary[j][k].conjugate() for j in range(4)] for i in range(4)]
            outcomes[a] = add(outcomes[a], scale(projector, weight))
        total += weight
    require(total == 1, "strategy weights must sum to one")

    pauli = pauli_matrices()
    for A, M in zip(E, outcomes):
        residual = add(depolarize(A, v), scale(M, -mixture))
        c = trace(residual) / 4
        size = max(abs(pairing(residual, P)) for P in pauli) / 4
        require(c >= len(pauli) * size, "Pauli correction has a negative postprocessing coefficient")
    return v


def certify_dual(E, cert):
    W = [matrix(data) for data in cert["witness"]]
    require(len(W) == len(E) and all(A == adjoint(A) for A in W), "invalid witness")
    cap = rational(cert["cap"])
    expected = set(combinations_with_replacement(range(len(E)), 4))
    for record in cert["majorants"]:
        pat = tuple(record["labels"])
        require(pat in expected, "unexpected or duplicate label multiset")
        expected.remove(pat)
        Y = matrix(record["matrix"])
        labels = sorted(set(pat))
        shifts = list(map(rational, record["shifts"]))
        require(len(shifts) == len(labels), "missing scalar shift")
        for a, shift in zip(labels, shifts):
            require(positive(add(Y, scale(I, shift), scale(W[a], -1))), "matrix does not dominate witness")
        require(trace(Y) + sum(pat.count(a) * t for a, t in zip(labels, shifts)) <= cap,
                "majorant exceeds supplied ceiling")
    require(not expected, "missing majorants for label multisets")
    white = sum(pairing(depolarize(A, 0), B) for A, B in zip(E, W))
    slope = sum(pairing(A, B) for A, B in zip(E, W)) - white
    require(slope > 0 and cap >= white, "witness must have positive slope and cap at least its white score")
    return min(Fraction(1), (cap - white) / slope)


def verify_candidate(cert):
    E = [matrix(data) for data in cert["effects"]]
    require(add(*E) == I and all(positive(A) for A in E), "effects must be a POVM")
    require("primal" in cert or "dual" in cert, "provide a primal or dual certificate")
    lo = certify_primal(E, cert["primal"]) if "primal" in cert else Fraction(0)
    hi = certify_dual(E, cert["dual"]) if "dual" in cert else Fraction(1)
    require(lo <= hi, "primal and dual bounds disagree")
    return lo, hi
