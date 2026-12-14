"""Exact Laurent polynomial identity for Nabergall, Conjecture 8.9."""

from collections import defaultdict
from math import comb

if not __debug__:
    raise RuntimeError("Enable assertions")


class Poly(dict):
    # A key (i,j,h) stands for a^i b^j m^h.
    def __init__(self, val):
        if isinstance(val, int):
            val = {(0, 0, 0): val}
        super().__init__((k, c) for k, c in val.items() if c)

    def __add__(self, other):
        out = defaultdict(int, self)
        for k, c in Poly(other).items():
            out[k] += c
        return Poly(out)

    __radd__ = __add__

    def __mul__(self, other):
        out = defaultdict(int)
        for (i, j, h), c in self.items():
            for (p, q, r), d in Poly(other).items():
                out[i + p, j + q, h + r] += c * d
        return Poly(out)

    __rmul__ = __mul__

    def __pow__(self, n):
        out = Poly(1)
        for _ in range(n):
            out *= self
        return out

    def __neg__(self):
        return self * (-1)

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return -self + other

    def E(self, k):
        return Poly({key: key[k] * c for key, c in self.items()})


def term(i, j, h=0):
    return Poly({(i, j, h): 1})


# Coefficients in ascending powers of m for the two Laurent polynomials.
Udata = {
    (-3, -3): [-149040, -84240, -19260, -4218, -852, -138, -12, 0],
    (-3, -2): [-315360, -106260, -23764, -5003, -928, -122, -4, 1],
    (-3, -1): [-139392, 78198, 18451, 4253, 949, 191, 28, 2],
    (-3, 0): [26928, 52074, 11523, 2376, 426, 54, 3, 0],
    (-3, 1): [27000, -93288, -21334, -4643, -925, -167, -25, -2],
    (-3, 2): [105528, 11856, 2710, 617, 181, 44, 1, -1],
    (-3, 3): [78528, 57000, 12612, 2598, 507, 90, 9, 0],
    (-2, -3): [-155520, -88560, -20694, -4699, -1026, -196, -24, -1],
    (-2, -2): [-227088, -87060, -19880, -4349, -884, -140, -8, 1],
    (-2, -1): [-8352, 63660, 15236, 3585, 824, 180, 32, 3],
    (-2, 0): [63216, 26280, 5610, 1079, 156, 2, -6, -1],
    (-2, 1): [41688, -33960, -8174, -1945, -452, -94, -14, -1],
    (-2, 2): [44568, 11700, 2936, 683, 101, 23, 11, 2],
    (-2, 3): [2880, 2460, 936, 313, 33, -2, 3, 1],
    (-1, -3): [-6480, -4320, -1440, -474, -159, -63, -21, -3],
    (-1, -2): [-6768, -2400, -796, -270, -100, -30, -4, 0],
    (-1, -1): [2664, 3840, 1276, 422, 148, 56, 16, 2],
    (-1, 0): [2952, 0, 0, 12, 10, -10, -10, -2],
    (-1, 1): [1440, -960, -316, -106, -42, -14, -2, 0],
    (-1, 2): [1440, 384, 40, 154, 45, 2, -1, 0],
    (-1, 3): [0, -96, -156, 72, 41, 1, -5, -1],
    (0, -3): [0, 0, -18, 3, 30, 0, -12, -3],
    (0, -2): [0, -12, 20, 23, -25, -13, 5, 2],
    (0, -1): [0, 12, -2, -26, -5, 13, 7, 1],
    (0, 0): [0, 0, -18, -3, 25, 5, -7, -2],
    (0, 1): [0, 0, 12, 4, -15, -5, 3, 1],
    (0, 2): [-48, 240, -174, -5, 5, 5, 1, 0],
    (0, 3): [-48, 216, -96, 0, 0, 0, 0, 0],
    (1, -3): [0, 0, -12, -4, 15, 5, -3, -1],
    (1, -2): [0, -24, 28, 42, -35, -21, 7, 3],
    (1, -1): [0, 24, -4, -34, 5, 11, -1, -1],
    (1, 0): [0, 0, -12, -4, 15, 5, -3, -1],
    (1, 1): [0, 0, 12, 4, -15, -5, 3, 1],
    (1, 2): [-288, 240, -48, 0, 0, 0, 0, 0],
    (1, 3): [-288, 96, -24, 0, 0, 0, 0, 0],
    (2, -2): [0, -12, 8, 19, -10, -8, 2, 1],
    (2, -1): [0, 12, -8, -19, 10, 8, -2, -1],
    (2, 2): [-144, 72, 0, 0, 0, 0, 0, 0],
    (2, 3): [-144, 0, 0, 0, 0, 0, 0, 0],
}
Vdata = {
    (-3, -3): [149040, 84240, 19260, 4218, 852, 138, 12, 0],
    (-3, -2): [249480, 140490, 31755, 6816, 1326, 198, 15, 0],
    (-3, -1): [-80784, -45918, -10677, -2394, -504, -108, -15, 0],
    (-3, 0): [-218016, -121884, -26934, -5544, -984, -156, -18, 0],
    (-3, 1): [81000, 46152, 10722, 2409, 573, 111, 9, 0],
    (-3, 2): [117792, 65868, 14484, 2961, 579, 99, 9, 0],
    (-2, -3): [352080, 84240, 19260, 4218, 852, 138, 12, 0],
    (-2, -2): [487368, 114570, 25635, 5400, 1008, 138, 9, 0],
    (-2, -1): [-261072, -64170, -14973, -3387, -729, -147, -18, 0],
    (-2, 0): [-391824, -90288, -19494, -3849, -633, -87, -9, 0],
    (-2, 1): [218376, 53736, 12474, 2829, 633, 111, 9, 0],
    (-2, 2): [199200, 46800, 10302, 2121, 387, 51, 3, 0],
    (-1, -3): [209520, 0, 0, 0, 0, 0, 0, 0],
    (-1, -2): [143280, 0, 0, 0, 0, 0, 0, 0],
    (-1, -1): [-255816, 0, 0, 0, 0, 0, 0, 0],
    (-1, 0): [-55944, 0, 0, 0, 0, 0, 0, 0],
    (-1, 1): [168192, 0, 0, 0, 0, 0, 0, 0],
    (-1, 2): [5760, 1992, 744, 216, 24, 0, 0, 0],
    (0, -3): [6480, 0, 0, 0, 0, 0, 0, 0],
    (0, -2): [432, 0, 0, 0, 0, 0, 0, 0],
    (0, -1): [-8856, 0, 0, 0, 0, 0, 0, 0],
    (0, 0): [2952, 0, 0, 0, 0, 0, 0, 0],
    (0, 1): [4320, 0, 0, 0, 0, 0, 0, 0],
    (0, 2): [0, -168, -90, 81, 21, -9, -3, 0],
    (0, 3): [0, -48, -24, 0, 0, 0, 0, 0],
    (1, 2): [96, 48, -120, 0, 0, 0, 0, 0],
    (1, 3): [0, -96, -48, 0, 0, 0, 0, 0],
    (2, 2): [0, 120, -48, 0, 0, 0, 0, 0],
    (2, 3): [0, -48, -24, 0, 0, 0, 0, 0],
    (3, 2): [0, 72, 0, 0, 0, 0, 0, 0],
}


def load(data):
    return Poly(
        {(i, j, h): c for (i, j), row in data.items() for h, c in enumerate(row)}
    )


a, b, m = term(1, 0), term(0, 1), term(0, 0, 1)
U, V = load(Udata), load(Vdata)
s = 1 + a + b
P = (1 + a) * (1 + b) * s * term(-1, -1)
cycle = [a, b, (1 + b) * term(-1, 0), s * term(-1, -1), (1 + a) * term(0, -1), a]
assert all(
    (1 + x) * (1 + y) * (1 + x + y) == P * x * y for x, y in zip(cycle, cycle[1:])
)
R = sum((1 + x) * (1 + y) * (x - y) * (1 + x + y) for x, y in zip(cycle, cycle[1:]))
S = (
    -(a - b)
    * (a - b * b + 1)
    * (a * a - b - 1)
    * (a * b - a - 1)
    * (a * b - b - 1)
    * term(-3, -3)
)
assert R == P * S
D = (m - 2) * (m - 1) ** 2 * m * (m + 1)
L = D * S * s - 24 * b**3 * (1 + a) ** 2 * (1 + b) ** 2
rhs = (1 + a) * s * (U.E(0) - m * U) + (m - 2) * a * s * U + m * a * (1 + a) * U
rhs += (1 + b) * s * (V.E(1) - m * V) + m * b * s * V + m * b * (1 + b) * V
assert m * (m + 2) * (m + 3) * L == rhs
print("Exact orbit and derivative identities passed.")
print("Nonzero coefficients of U and V:", len(U), len(V))


def predicted(n):
    return (
        24
        * sum(
            comb(n - 1, j + 2) * comb(n + 1, j) * comb(n + j + 1, j + 1)
            for j in range(n)
        )
        // ((n - 2) * (n - 1) ** 2 * n * (n + 1))
    )


def count(n):
    # Direct pairing search. The order of chords is the order of openings.
    def visit(positions, ends):
        if not positions:
            return int(
                sum(
                    all(not (x < e < y) for x, y in ends[k + 1 :])
                    for k, (_, e) in enumerate(ends)
                )
                == 1
            )
        i = positions[0]
        total = 0
        for h, j in enumerate(positions[1:], 1):
            crossing = [y for x, y in ends if i < y < j]
            if all(x > y for x, y in zip(crossing, crossing[1:])):
                total += visit(positions[1:h] + positions[h + 1 :], ends + [(i, j)])
        return total

    return visit(list(range(2 * n)), [])


for n in range(3, 8):
    result = count(n)
    assert result == predicted(n)
    print(n, "chords:", result)
