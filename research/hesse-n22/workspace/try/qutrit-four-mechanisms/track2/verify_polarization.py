"""Exact nine-outcome qutrit polarization gate. Standard library only."""
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement


@dataclass(frozen=True)
class Q3:
    """Real field Q(sqrt(3)), encoded as a + b sqrt(3)."""

    a: F = F(0)
    b: F = F(0)

    def __add__(self, other):
        if not isinstance(other, Q3):
            other = Q3(other)
        return Q3(self.a + other.a, self.b + other.b)

    __radd__ = __add__

    def __neg__(self):
        return Q3(-self.a, -self.b)

    def __sub__(self, other):
        return self + -other

    def __mul__(self, other):
        if not isinstance(other, Q3):
            other = Q3(other)
        return Q3(self.a * other.a + 3 * self.b * other.b,
                  self.a * other.b + self.b * other.a)

    __rmul__ = __mul__

    def square(self):
        result = self * self
        assert result.b == 0
        return result.a


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def rays():
    a, b = F(3, 5), F(4, 5)
    turns = ((Q3(F(1)), Q3()), (Q3(F(-1, 2)), Q3(b=F(1, 2))),
             (Q3(F(-1, 2)), Q3(b=F(-1, 2))))
    return tuple(ray for c, s in turns
                 for ray in ((a * c, a * s, Q3(b)), (-s, c, Q3()),
                             (-b * c, -b * s, Q3(a))))


def reflect(frame):
    return tuple((x, y, -z) if i % 3 == 0 else (x, y, z)
                 for i, (x, y, z) in enumerate(frame))


def triple_floor(gram):
    triples = combinations_with_replacement(range(9), 3)
    return min(max(gram[i][j].square() for i, j in combinations(ids, 2))
               for ids in triples)


def contact_floor(gram, label):
    triples = ((label, *ids) for ids in combinations_with_replacement(range(9), 2))
    return min(max(gram[i][j].square() for i, j in combinations(ids, 2))
               for ids in triples)


def pair_error(gram, i, j):
    return abs(gram[i][j].square() - F(1, 4))


def triple_error(gram, ids):
    return sum(pair_error(gram, i, j) ** 2 for i, j in combinations(ids, 2))


def bargmann_error(gram, i, j, k):
    invariant = gram[i][j] * gram[j][k] * gram[k][i]
    # Squared distance to the set {-1/8, 1/8}.
    return min((invariant + sign * F(1, 8)).square() for sign in (-1, 1))


def verify():
    original = rays()
    reflected = reflect(original)
    assert reflect(reflected) == original
    for frame in (original, reflected):
        for j in range(3):
            for k in range(3):
                assert sum(r[j] * r[k] for r in frame) == Q3(F(3 * (j == k)))
        assert all(dot(r, r) == Q3(F(1)) for r in frame)
    for block in range(0, 9, 3):
        assert all(dot(original[i], original[j]) == Q3()
                   for i, j in combinations(range(block, block + 3), 2))
    g, h = (tuple(tuple(dot(r, s) for s in frame) for r in frame)
            for frame in (original, reflected))
    for gram in (g, h):
        assert all(gram[i][j].square() < 1 for i, j in combinations(range(9), 2))
    assert triple_floor(h) == F(1, 625)
    assert contact_floor(h, 0) == F(36, 625)
    # Every labeled projective basis has sum_i <u_i,P_i u_i> <= 3-m/2.
    # For the shift on label 0, use its larger conditional gap instead.
    delta = contact_floor(h, 0) / 2
    bound = 1 - delta / 6
    assert bound == F(622, 625)
    assert 2 + 3 * delta < 3
    assert 1 - triple_floor(h) / 4 == F(2499, 2500)
    assert pair_error(g, 0, 2) == F(1, 4) < pair_error(h, 0, 2) == F(1679, 2500)
    assert pair_error(h, 0, 5) == F(481, 2500) < pair_error(g, 0, 5) == F(671, 2500)
    assert triple_error(g, (6, 7, 8)) == F(3, 16) < triple_error(h, (6, 7, 8)) == F(3600291, 6250000)
    assert triple_error(h, (2, 5, 6)) == F(848363, 6250000) < triple_error(g, (2, 5, 6)) == F(1286123, 6250000)
    assert bargmann_error(g, 4, 6, 8) == F(1, 64) < bargmann_error(h, 4, 6, 8) == F(1216609, 25000000)
    assert bargmann_error(h, 2, 4, 6) == F(37249, 25000000) < bargmann_error(g, 2, 4, 6) == F(450241, 25000000)
    print("Track 2: exact subset reflection, 1 versus <= 622/625 (primal)")
    print("Track 2: direct isotropic contact threshold, 1 versus <= 2499/2500")
    print("Track 2: pair-overlap, triple-overlap and Bargmann alignment can move either way")


if __name__ == "__main__":
    verify()
