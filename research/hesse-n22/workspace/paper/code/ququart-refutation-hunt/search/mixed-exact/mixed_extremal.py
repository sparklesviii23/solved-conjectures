"""Exact certificates for three mixed-rank extremal ququart POVMs."""
from dataclasses import dataclass
from fractions import Fraction as F
from math import isqrt

from rotations_exact import verify_record
from tetra_landmarks import Interval


PRIME = 1009
DIMENSION = 4
DELTA = F(1, 10**6)
T = F(1, 100)
LINES = (((1, 1), (2, -1), (-1, 2), (1, 0)),
         ((-6, 9), (4, 7), (16, 15), (-18, 14)))
PROFILES = (((0,), (2, 1, 1, 1, 1, 1, 1, 1)),
            ((0, 4), (2, 1, 1, 1, 2, 1, 1, 1)),
            ((1, 1), (1, 3, 1, 1, 1, 1, 1, 1)))


@dataclass(frozen=True)
class Residue:
    """Evaluate an algebraic entry and its conjugate at two ring homomorphisms."""

    direct: int
    conjugate: int

    @staticmethod
    def cast(x):
        if isinstance(x, Residue):
            return x
        x = F(x)
        residue = x.numerator * pow(x.denominator, -1, PRIME) % PRIME
        return Residue(residue, residue)

    def __add__(self, other):
        other = self.cast(other)
        return Residue((self.direct + other.direct) % PRIME,
                       (self.conjugate + other.conjugate) % PRIME)

    __radd__ = __add__

    def __neg__(self):
        return Residue(-self.direct % PRIME, -self.conjugate % PRIME)

    def __sub__(self, other):
        return self + -self.cast(other)

    def __mul__(self, other):
        other = self.cast(other)
        return Residue(self.direct * other.direct % PRIME,
                       self.conjugate * other.conjugate % PRIME)

    __rmul__ = __mul__

    def conj(self):
        return Residue(self.conjugate, self.direct)


IMAGINARY_UNIT = Residue(469, -469 % PRIME)
SQRT_TWO = Residue.cast(439)
SQRT_THREE = Residue.cast(149)
ZERO = Residue.cast(0)
ONE = Residue.cast(1)


def gauss_inner(x, y):
    """Exact Gaussian-integer inner product, without a floating conversion."""
    return (sum(a * c + b * d for (a, b), (c, d) in zip(x, y)),
            sum(a * d - b * c for (a, b), (c, d) in zip(x, y)))


def outer(x, y):
    return [[a * b.conj() for b in y] for a in x]


def flat(matrix):
    return [entry.direct for row in matrix for entry in row]


def rank(rows):
    matrix = [list(row) for row in rows]
    pivot = 0
    for column in range(len(matrix[0])):
        i = next((i for i in range(pivot, len(matrix)) if matrix[i][column]), None)
        if i is None:
            continue
        matrix[i], matrix[pivot] = matrix[pivot], matrix[i]
        inv = pow(matrix[pivot][column], -1, PRIME)
        for row in matrix[pivot + 1:]:
            factor = row[column] * inv % PRIME
            if factor:
                row[column:] = [(a - factor * b) % PRIME for a, b in zip(row[column:], matrix[pivot][column:])]
        pivot += 1
        if pivot == len(matrix):
            break
    return pivot


def tetra_columns():
    """Unnormalized columns, with separate rational projector weights."""
    c, s = (1 - T * T) / (1 + T * T), 2 * T / (1 + T * T)
    assert c * c + s * s == 1 and 0 < s < 1
    assert IMAGINARY_UNIT * IMAGINARY_UNIT == -ONE
    assert SQRT_TWO * SQRT_TWO == Residue.cast(2)
    assert SQRT_THREE * SQRT_THREE == Residue.cast(3)
    omega = (IMAGINARY_UNIT * SQRT_THREE - ONE) * F(1, 2)
    assert ONE + omega + omega * omega == ZERO
    phase = [ONE, omega, omega * omega]
    left = [(ONE, SQRT_TWO * x, ZERO, ZERO) for x in phase]
    right = [(ZERO, ZERO, ONE, SQRT_TWO * x) for x in phase]
    columns = [(c, 0, s, 0), *left, (-s, 0, c, 0), *right]
    return [tuple(Residue.cast(x) for x in row) for row in columns], s


def verify_geometry():
    assert all(PRIME % p for p in range(2, isqrt(PRIME) + 1))
    assert gauss_inner(*LINES) == (0, 0)
    norm = [gauss_inner(line, line)[0] for line in LINES]
    assert min(norm) > 0
    line_vectors = [[Residue.cast(a) + IMAGINARY_UNIT * b for a, b in line] for line in LINES]
    projectors = [[[entry * F(1, weight) for entry in row] for row in outer(line, line)]
                  for line, weight in zip(line_vectors, norm)]
    identity = [[Residue.cast(int(i == j)) for j in range(DIMENSION)] for i in range(DIMENSION)]
    cols, _ = tetra_columns()
    weights = [F(1, 2) if i in (0, 4) else F(1, 6) for i in range(len(cols))]
    amplitude = 2 * DELTA - DELTA * DELTA
    for owners, profile in PROFILES:
        K = [[identity[i][j] - DELTA * sum(P[i][j] for P in projectors[:len(owners)])
              for j in range(DIMENSION)] for i in range(DIMENSION)]
        rows = [[sum(a * b for a, b in zip(line, col)) for line in K] for col in cols]
        supports = [[row] for row in rows]
        for owner, line in zip(owners, line_vectors):
            supports[owner].append(line)
        assert tuple(map(len, supports)) == profile
        elementary = [flat(outer(x, y)) for space in supports for x in space for y in space]
        support_rank = rank(elementary)
        assert support_rank == sum(r * r for r in profile)
        effects = [[[entry * weight for entry in row] for row in outer(x, x)]
                   for x, weight in zip(rows, weights)]
        for k, owner in enumerate(owners):
            effects[owner] = [[effects[owner][i][j] + amplitude * projectors[k][i][j] for j in range(DIMENSION)]
                              for i in range(DIMENSION)]
        assert all(sum(effect[i][j] for effect in effects) == identity[i][j]
                   for i in range(DIMENSION) for j in range(DIMENSION))
        units = [(a, b) for a in range(DIMENSION) for b in range(DIMENSION)]
        commutators = []
        for a, b in units:
            # The exact [e_a e_b*, E] commutant map has the identity in its kernel.
            commutators.append([((effect[b][j] if i == a else ZERO)
                                 - (effect[i][a] if j == b else ZERO)).direct
                                for effect in effects for i, j in units])
        commutant_rank = rank(commutators)
        assert commutant_rank == 15
        yield profile, support_rank, commutant_rank


def verify(records):
    """Replay the exact base simulator and prove both endpoints for all profiles."""
    assert __debug__, 'The verifier requires assertions.'
    eligible = [record for record in records if F(record['t']) == T]
    assert len(eligible) == 1
    t, node = verify_record(eligible[0], tetra=True)
    base = F('0.78559')
    assert t == T and node >= base
    rho = 3 * DELTA
    assert DELTA + (2 * DELTA - DELTA * DELTA) < rho < F(1, 4000)
    lower = base * (1 - 14 * rho)
    assert lower > F('0.785557')
    assert (1 - lower / base) / (8 * 7) >= 2 * rho / 8

    x = 1 / Interval(3).sqrt()
    h = (1 - x * x).sqrt()
    k = 6 - 2 * (1 - x)
    linear = 2 * k - 4 * h * h
    q = (linear - (linear * linear - 4 * k * k * x * x).sqrt()) / (2 * k * k)
    g = (1 - x + h / (1 - 4 * q).sqrt()) / 2
    landmark = 1 - 4 * q
    assert 0 < g.lo <= g.hi < 1
    assert F('0.78558330492978') < landmark.lo <= landmark.hi < F('0.78558330492979')
    _, s = tetra_columns()
    slope = 3 - 2 * g
    loss = (1 - g) * s * s + 32 * rho
    assert (slope - loss).lo > 0
    crossing = slope * landmark / (slope - loss)
    upper = F('0.78570')
    assert crossing.hi < upper
    for profile, support_rank, commutant_rank in verify_geometry():
        print(f'Mixed-rank extremal {profile}, support rank {support_rank}, commutator rank '
              f'{commutant_rank}: exact visibility in [0.785557, 0.78570].')
    return F('0.785557'), upper
