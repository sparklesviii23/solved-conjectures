"""Type U25 = [1, 6^5, 12, 15^3, 20^2, 30^2, 60^6] at N = 25200 (answer_r2.md, Section 7).

Step 1. The unique simple X12 has exactly one admissible integer row (r2_rows.py):
   6:[-8,2,2,2,2] 12:[2] 15:[-4,0,8] 20:[-3,0] 30:[0,0] 60:[0^6].
A rational row is constant on Galois orbits (c^X_{sigma W} = c^X_W), so every object on which this row
takes a value not taken elsewhere in its dimension class is Galois-fixed:  Y6 (value -8), Y15a (-4),
Y15b (0), Y15c (8), Y20a (-3), Y20b (0).  Each is then self-dual and has an integer row c^Y_W = h_W(Y).
Step 2. For each such Y this script searches integer rows with
   c^Y_1 = d_Y, |c^Y_W| < d_Y, (d_Y/gcd(d_Y,d_W)) | c^Y_W, S1 = 0, S2 = N,
   (1/N) sum d^2 (c^Y)^3 = n >= 0 integer, (1/N) sum d^2 (c^Y)^4 = E integer, (n, E) realised by a
   decomposition of Y (x) Y in which Y itself has multiplicity n,
   the symmetry pin d_Y c^{12}_Y = 12 c^Y_{X12} (s is symmetric),
   orthogonality with the X12 row:  sum_W d_W^2 c^{12}_W c^Y_W = 0, and
   Verlinde: (1/N) sum d^2 (c^{12})^2 c^Y = N_{12,12}^Y >= 0 and (1/N) sum d^2 (c^Y)^2 c^{12} = N_{Y,Y}^{12} >= 0
   integers.  Objects are labelled: the X12 row fixes which object of each class carries which value.
Exact integer arithmetic; prints the number of admissible rows per Y."""
import os, sys
from math import gcd
from itertools import product
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

N = 25200
# labelled objects: (name, dim, value of the X12 row)
objs = [("1", 1, 12)]
objs += [("Y6", 6, -8)] + [("6_%d" % i, 6, 2) for i in range(4)]
objs += [("X12", 12, 2)]
objs += [("Y15a", 15, -4), ("Y15b", 15, 0), ("Y15c", 15, 8)]
objs += [("Y20a", 20, -3), ("Y20b", 20, 0)]
objs += [("30_%d" % i, 30, 0) for i in range(2)]
objs += [("60_%d" % i, 60, 0) for i in range(6)]
assert sum(d * d for _, d, _ in objs) == N
c12 = {nm: v for nm, _, v in objs}
dim = {nm: d for nm, d, _ in objs}
assert sum(dim[x] ** 2 * c12[x] for x in c12) == 0 and sum(dim[x] ** 2 * c12[x] ** 2 for x in c12) == N


def decomposable(Y, n, E):
    a = dim[Y]
    target = a * a - 1 - n * a
    e0 = E - 1 - n * n
    if target < 0 or e0 < 0:
        return False
    full = (1 << (e0 + 1)) - 1
    st = {0: 1}
    for nm, b, _ in objs[1:]:
        if nm == Y:
            continue
        new = {}
        for u, m in st.items():
            k = 0
            while u + k * b <= target and k * k <= e0:
                new[u + k * b] = new.get(u + k * b, 0) | ((m << (k * k)) & full)
                k += 1
        st = new
    return bool((st.get(target, 0) >> e0) & 1)


def search(Y):
    a = dim[Y]
    pin = dim[Y] * c12[Y]
    assert pin % 12 == 0
    pinv = pin // 12                       # c^Y_{X12}
    rest = [o for o in objs[1:] if o[0] != "X12"]
    # state: (S1, S2, S3, S4, P (orth with X12), V1 = sum d^2 c12^2 cY, V2 = sum d^2 cY^2 c12)
    def add(s, b, v12, c):
        w = b * b
        return (s[0] + w * c, s[1] + w * c * c, s[2] + w * c ** 3, s[3] + w * c ** 4,
                s[4] + w * v12 * c, s[5] + w * v12 * v12 * c, s[6] + w * c * c * v12)
    s0 = add((0,) * 7, 1, 12, a)
    s0 = add(s0, 12, 2, pinv)
    # split the labelled objects into two halves, meet in the middle on (S1, S2, P)
    half = len(rest) // 2
    def enum(part, start):
        st = {start}
        for nm, b, v in part:
            vals = [c for c in range(1 - a, a) if c % (a // gcd(a, b)) == 0]
            st = {add(s, b, v, c) for s in st for c in vals if s[1] + b * b * c * c <= N}
        return st
    A = enum(rest[:half], s0)
    B = enum(rest[half:], (0,) * 7)
    idx = {}
    for s in B:
        idx.setdefault((s[0], s[1], s[4]), []).append(s)
    found = set()
    for s in A:
        for u in idx.get((-s[0], N - s[1], -s[4]), []):
            S = [x + y for x, y in zip(s, u)]
            if any(S[i] % N for i in (2, 3, 5, 6)) or S[2] < 0 or S[5] < 0 or S[6] < 0:
                continue
            n, E = S[2] // N, S[3] // N
            if decomposable(Y, n, E):
                found.add((n, E, S[5] // N, S[6] // N))
    return found


for Y in ["Y6", "Y15a", "Y15b", "Y15c", "Y20a", "Y20b"]:
    f = search(Y)
    print("%s: admissible (N_YY^Y, dim End(Y(x)Y), N_{12,12}^Y, N_{YY}^{12}) = %s" % (Y, sorted(f)), flush=True)
