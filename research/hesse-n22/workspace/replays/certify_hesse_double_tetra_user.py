#!/usr/bin/env python3
"""
Standalone exact-arithmetic Certificate A verifier for E = SIC_2 (+) SIC_2
at exact visibility v0 = 3911649 / 5000000 = 0.7823298.

Proves via exact arithmetic over Q(i, sqrt(3)) using only Python's stdlib
fractions.Fraction (zero floating-point arithmetic in any assertion) that
E(v0) is a convex combination of 3 twirled labeled projective measurements
on C^4 (explicitly averaged over all 576 unitary elements of
G = (A_4 x A_4 x Z_2^sign) rtimes Z_2^swap, giving 3 x 576 = 1728 rank-1
projective measurements with strictly positive exact weights summing to 1).
"""

from fractions import Fraction
import time


# ---------------------------------------------------------------------------
# Exact arithmetic in Q(sqrt(3)), Q(i), and Q(i, sqrt(3))
# ---------------------------------------------------------------------------

class QSqrt3:
    """Exact element a + b*sqrt(3) with a, b in Q."""
    __slots__ = ("a", "b")

    def __init__(self, a, b=0):
        self.a = Fraction(a)
        self.b = Fraction(b)

    def __add__(self, other):
        if not isinstance(other, QSqrt3):
            other = QSqrt3(other)
        return QSqrt3(self.a + other.a, self.b + other.b)

    def __radd__(self, other):
        return self.__add__(other)

    def __sub__(self, other):
        if not isinstance(other, QSqrt3):
            other = QSqrt3(other)
        return QSqrt3(self.a - other.a, self.b - other.b)

    def __rsub__(self, other):
        return QSqrt3(other).__sub__(self)

    def __neg__(self):
        return QSqrt3(-self.a, -self.b)

    def __mul__(self, other):
        if not isinstance(other, QSqrt3):
            other = QSqrt3(other)
        return QSqrt3(
            self.a * other.a + 3 * self.b * other.b,
            self.a * other.b + self.b * other.a,
        )

    def __rmul__(self, other):
        return self.__mul__(other)

    def __truediv__(self, other):
        if not isinstance(other, QSqrt3):
            other = QSqrt3(other)
        denom = other.a * other.a - 3 * other.b * other.b
        if denom == 0:
            raise ZeroDivisionError("Division by zero in Q(sqrt(3))")
        return QSqrt3(
            (self.a * other.a - 3 * self.b * other.b) / denom,
            (self.b * other.a - self.a * other.b) / denom,
        )

    def __eq__(self, other):
        if not isinstance(other, QSqrt3):
            other = QSqrt3(other)
        return self.a == other.a and self.b == other.b

    def is_zero(self):
        return self.a == 0 and self.b == 0

    def is_strictly_positive(self):
        """Exact sign check for a + b*sqrt(3) > 0 using only exact rational arithmetic."""
        a, b = self.a, self.b
        if a == 0 and b == 0:
            return False
        if a >= 0 and b >= 0:
            return True
        if a <= 0 and b <= 0:
            return False
        if a > 0 and b < 0:
            return a * a > 3 * b * b
        return 3 * b * b > a * a

    def to_float(self):
        return float(self.a) + float(self.b) * (3.0 ** 0.5)


class QI:
    """Exact element re + i*im with re, im in Q."""
    __slots__ = ("re", "im")

    def __init__(self, re, im=0):
        self.re = Fraction(re)
        self.im = Fraction(im)

    def __add__(self, other):
        if not isinstance(other, QI):
            other = QI(other)
        return QI(self.re + other.re, self.im + other.im)

    def __sub__(self, other):
        if not isinstance(other, QI):
            other = QI(other)
        return QI(self.re - other.re, self.im - other.im)

    def __neg__(self):
        return QI(-self.re, -self.im)

    def __mul__(self, other):
        if not isinstance(other, QI):
            other = QI(other)
        return QI(
            self.re * other.re - self.im * other.im,
            self.re * other.im + self.im * other.re,
        )

    def conj(self):
        return QI(self.re, -self.im)

    def norm_sq(self):
        return self.re * self.re + self.im * self.im

    def __truediv__(self, other):
        if not isinstance(other, QI):
            other = QI(other)
        ns = other.norm_sq()
        if ns == 0:
            raise ZeroDivisionError("Division by zero in Q(i)")
        return QI(
            (self.re * other.re + self.im * other.im) / ns,
            (self.im * other.re - self.re * other.im) / ns,
        )

    def __eq__(self, other):
        if not isinstance(other, QI):
            other = QI(other)
        return self.re == other.re and self.im == other.im

    def to_qisqrt3(self):
        return QISqrt3(QSqrt3(self.re, 0), QSqrt3(self.im, 0))


class QISqrt3:
    """Exact element re + i*im with re, im in Q(sqrt(3))."""
    __slots__ = ("re", "im")

    def __init__(self, re, im=0):
        self.re = re if isinstance(re, QSqrt3) else QSqrt3(re)
        self.im = im if isinstance(im, QSqrt3) else QSqrt3(im)

    def __add__(self, other):
        if not isinstance(other, QISqrt3):
            other = QISqrt3(other)
        return QISqrt3(self.re + other.re, self.im + other.im)

    def __sub__(self, other):
        if not isinstance(other, QISqrt3):
            other = QISqrt3(other)
        return QISqrt3(self.re - other.re, self.im - other.im)

    def __neg__(self):
        return QISqrt3(-self.re, -self.im)

    def __mul__(self, other):
        if not isinstance(other, QISqrt3):
            other = QISqrt3(other)
        return QISqrt3(
            self.re * other.re - self.im * other.im,
            self.re * other.im + self.im * other.re,
        )

    def conj(self):
        return QISqrt3(self.re, -self.im)

    def __eq__(self, other):
        if not isinstance(other, QISqrt3):
            other = QISqrt3(other)
        return self.re == other.re and self.im == other.im


# ---------------------------------------------------------------------------
# Exact matrix helpers
# ---------------------------------------------------------------------------

def mat_zero(n, cls=QI):
    z = cls(0)
    return [[z for _ in range(n)] for _ in range(n)]

def mat_eye(n, cls=QI):
    z, o = cls(0), cls(1)
    return [[o if i == j else z for j in range(n)] for i in range(n)]

def mat_add(A, B):
    n = len(A)
    return [[A[i][j] + B[i][j] for j in range(n)] for i in range(n)]

def mat_sub(A, B):
    n = len(A)
    return [[A[i][j] - B[i][j] for j in range(n)] for i in range(n)]

def mat_scale(c, A):
    n = len(A)
    return [[c * A[i][j] for j in range(n)] for i in range(n)]

def mat_mul(A, B):
    n = len(A)
    z = type(A[0][0])(0)
    C = [[z for _ in range(n)] for _ in range(n)]
    for i in range(n):
        for j in range(n):
            s = z
            for k in range(n):
                s = s + A[i][k] * B[k][j]
            C[i][j] = s
    return C

def mat_dag(A):
    n = len(A)
    return [[A[j][i].conj() for j in range(n)] for i in range(n)]

def mat_eq(A, B):
    n = len(A)
    return all(A[i][j] == B[i][j] for i in range(n) for j in range(n))

def mat_trace(A):
    s = type(A[0][0])(0)
    for i in range(len(A)):
        s = s + A[i][i]
    return s

def mat_inv_qi(A):
    """Exact Gauss-Jordan matrix inverse over Q(i)."""
    n = len(A)
    M = [row[:] + eye_row[:] for row, eye_row in zip(A, mat_eye(n, QI))]
    for col in range(n):
        piv = next((r for r in range(col, n) if not (M[r][col].re == 0 and M[r][col].im == 0)), None)
        if piv is None:
            raise ValueError("Singular matrix")
        if piv != col:
            M[col], M[piv] = M[piv], M[col]
        pv = M[col][col]
        M[col] = [x / pv for x in M[col]]
        for r in range(n):
            if r != col and not (M[r][col].re == 0 and M[r][col].im == 0):
                fac = M[r][col]
                M[r] = [M[r][j] - fac * M[col][j] for j in range(2 * n)]
    return [row[n:] for row in M]

def cayley_unitary(K_num, denom):
    """Build exact U = (I - K)(I + K)^(-1) in Q(i)^{4x4} for skew-Hermitian K = K_num/denom."""
    n = len(K_num)
    K = [[QI(Fraction(re, denom), Fraction(im, denom)) for (re, im) in row] for row in K_num]
    assert mat_eq(mat_dag(K), mat_scale(QI(-1), K)), "K is not skew-Hermitian!"
    I4 = mat_eye(n, QI)
    U = mat_mul(mat_sub(I4, K), mat_inv_qi(mat_add(I4, K)))
    assert mat_eq(mat_mul(mat_dag(U), U), I4), "U^dag U != I4"
    assert mat_eq(mat_mul(U, mat_dag(U)), I4), "U U^dag != I4"
    return U

def outer_proj_qi(col_vec):
    n = len(col_vec)
    return [[col_vec[i] * col_vec[j].conj() for j in range(n)] for i in range(n)]

def lift_qi_to_qisqrt3(M):
    return [[x.to_qisqrt3() for x in row] for row in M]


# ---------------------------------------------------------------------------
# Model: E = SIC_2 (+) SIC_2 and its full 576-element symmetry group G
# ---------------------------------------------------------------------------

def build_tetrahedral_projectors_2x2():
    inv_sqrt3 = QSqrt3(0, Fraction(1, 3))
    dirs = [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]
    half = QISqrt3(Fraction(1, 2), 0)
    projs = []
    for nx, ny, nz in dirs:
        P = [
            [
                half * QISqrt3(QSqrt3(1) + nz * inv_sqrt3, 0),
                half * QISqrt3(nx * inv_sqrt3, (-ny) * inv_sqrt3),
            ],
            [
                half * QISqrt3(nx * inv_sqrt3, ny * inv_sqrt3),
                half * QISqrt3(QSqrt3(1) - nz * inv_sqrt3, 0),
            ],
        ]
        assert mat_eq(mat_dag(P), P)
        assert mat_eq(mat_mul(P, P), P)
        assert mat_trace(P) == QISqrt3(1)
        projs.append(P)
    S2 = mat_zero(2, QISqrt3)
    for P in projs:
        S2 = mat_add(S2, mat_scale(half, P))
    assert mat_eq(S2, mat_eye(2, QISqrt3))
    return projs

def embed_block(M2, block_idx, cls=QISqrt3):
    M4 = mat_zero(4, cls)
    off = 0 if block_idx == 0 else 2
    for i in range(2):
        for j in range(2):
            M4[off + i][off + j] = M2[i][j]
    return M4

def build_target_povm(v0):
    P2 = build_tetrahedral_projectors_2x2()
    P4 = [embed_block(P2[a], 0) for a in range(4)] + [embed_block(P2[a], 1) for a in range(4)]
    I4 = mat_eye(4, QISqrt3)
    c_sig = QISqrt3(v0 * Fraction(1, 2))
    c_noise = QISqrt3((1 - v0) * Fraction(1, 8))
    E = [mat_add(mat_scale(c_sig, P4[a]), mat_scale(c_noise, I4)) for a in range(8)]
    tot = mat_zero(4, QISqrt3)
    for Ea in E:
        tot = mat_add(tot, Ea)
    assert mat_eq(tot, I4)
    return P2, P4, E

def build_full_symmetry_group_576(P2):
    """Build all 576 unitary elements (g, perm) of G = (A_4 x A_4 x Z_2^sign) rtimes Z_2^swap."""
    I2 = mat_eye(2, QI)
    sx = [[QI(0), QI(1)], [QI(1), QI(0)]]
    sy = [[QI(0), QI(0, -1)], [QI(0, 1), QI(0)]]
    sz = [[QI(1), QI(0)], [QI(0), QI(-1)]]
    h = Fraction(1, 2)
    R3 = [[QI(h, -h), QI(-h, -h)], [QI(h, -h), QI(h, h)]]
    R3_2 = mat_mul(R3, R3)

    A4 = []
    seen_perms = set()
    for p in (I2, sx, sy, sz):
        for r in (I2, R3, R3_2):
            g = mat_mul(p, r)
            assert mat_eq(mat_mul(mat_dag(g), g), I2)
            g_lift = lift_qi_to_qisqrt3(g)
            gdag_lift = mat_dag(g_lift)
            perm = []
            for a in range(4):
                conj = mat_mul(mat_mul(g_lift, P2[a]), gdag_lift)
                matches = [b for b in range(4) if mat_eq(conj, P2[b])]
                assert len(matches) == 1
                perm.append(matches[0])
            perm_t = tuple(perm)
            assert perm_t not in seen_perms
            seen_perms.add(perm_t)
            A4.append((g, perm_t))
    assert len(A4) == 12

    I4 = mat_eye(4, QI)
    S_flip = [[QI(1 if i == j and i < 2 else (-1 if i == j else 0)) for j in range(4)] for i in range(4)]
    W_swap = [[QI(1 if (i < 2 and j == i + 2) or (i >= 2 and j == i - 2) else 0) for j in range(4)] for i in range(4)]

    G = []
    for f in (0, 1):
        Sf = I4 if f == 0 else S_flip
        for gA, pA in A4:
            for gB, pB in A4:
                gAB = mat_zero(4, QI)
                for i in range(2):
                    for j in range(2):
                        gAB[i][j] = gA[i][j]
                        gAB[i + 2][j + 2] = gB[i][j]
                gBase = mat_mul(gAB, Sf)
                permBase = list(pA) + [4 + x for x in pB]
                for s in (0, 1):
                    g = gBase if s == 0 else mat_mul(W_swap, gBase)
                    perm = tuple(permBase if s == 0 else [(x + 4) % 8 for x in permBase])
                    assert mat_eq(mat_mul(mat_dag(g), g), I4)
                    G.append((g, perm))
    assert len(G) == 576
    return G

def twirl_seed_literal_576(U_qi, labels, G):
    """Literally average the labeled projective measurement (U_qi, labels) over all 576 elements of G."""
    assert len(labels) == 4 and all(0 <= l < 8 for l in labels)
    F_raw = [mat_zero(4, QI) for _ in range(8)]
    for col_idx in range(4):
        vec = [U_qi[r][col_idx] for r in range(4)]
        F_raw[labels[col_idx]] = mat_add(F_raw[labels[col_idx]], outer_proj_qi(vec))
    tot = mat_zero(4, QI)
    for b in range(8):
        tot = mat_add(tot, F_raw[b])
    assert mat_eq(tot, mat_eye(4, QI))

    nonzero_labels = sorted(set(labels))
    Fbar = [mat_zero(4, QI) for _ in range(8)]
    for g, perm in G:
        gdag = mat_dag(g)
        for b in nonzero_labels:
            a = perm[b]
            Fbar[a] = mat_add(Fbar[a], mat_mul(mat_mul(g, F_raw[b]), gdag))
    inv576 = QI(Fraction(1, 576))
    Fbar = [mat_scale(inv576, M) for M in Fbar]

    tot2 = mat_zero(4, QI)
    for M in Fbar:
        tot2 = mat_add(tot2, M)
    assert mat_eq(tot2, mat_eye(4, QI))
    return Fbar

def extract_ST_and_verify_canonical_form(Fbar_qi, P4):
    Fbar = [lift_qi_to_qisqrt3(M) for M in Fbar_qi]
    P_A = embed_block(mat_eye(2, QISqrt3), 0)
    P_B = embed_block(mat_eye(2, QISqrt3), 1)
    S, T = QSqrt3(0), QSqrt3(0)
    for a in range(8):
        P_blk = P_A if a < 4 else P_B
        tr_blk = mat_trace(mat_mul(P_blk, Fbar[a]))
        tr_pa = mat_trace(mat_mul(P4[a], Fbar[a]))
        assert tr_blk.im.is_zero() and tr_pa.im.is_zero()
        S = S + tr_blk.re
        T = T + tr_pa.re

    alpha = T / 8
    beta = (S - T) / 8
    gamma = (QSqrt3(4) - S) / 16
    assert alpha + beta + QSqrt3(2) * gamma == QSqrt3(Fraction(1, 2))

    c_alpha, c_beta, c_gamma = QISqrt3(alpha), QISqrt3(beta), QISqrt3(gamma)
    for a in range(8):
        P_blk = P_A if a < 4 else P_B
        P_oth = P_B if a < 4 else P_A
        expected = mat_add(
            mat_add(mat_scale(c_alpha, P4[a]), mat_scale(c_beta, mat_sub(P_blk, P4[a]))),
            mat_scale(c_gamma, P_oth),
        )
        assert mat_eq(Fbar[a], expected), f"Canonical form mismatch at outcome a={a}!"
    return Fbar, S, T, alpha, beta, gamma


# ---------------------------------------------------------------------------
# Compact Exact Rational Cayley Generators (denom = 100) for Seeds 1, 2, 3
# ---------------------------------------------------------------------------

DENOM = 100

SEED1_LABELS = [1, 2, 7, 6]
SEED1_K_NUM = [
    [(0, 399), (664, -722), (-92, 6), (-57, 36)],
    [(-664, -722), (0, 2356), (187, -118), (78, -141)],
    [(92, 6), (-187, -118), (0, -49), (19, 34)],
    [(57, 36), (-78, -141), (-19, 34), (0, -2)],
]

SEED2_LABELS = [2, 6, 7, 1]
SEED2_K_NUM = [
    [(0, 155), (37, -94), (33, 2), (-44, -4)],
    [(-37, -94), (0, 33), (-32, -6), (23, 82)],
    [(-33, 2), (32, -6), (0, -23), (-4, 15)],
    [(44, -4), (-23, 82), (4, 15), (0, -3)],
]

SEED3_LABELS = [0, 0, 0, 0]


def solve_barycentric_weights(S1, T1, S2, T2, S3, T3, S0, T0):
    det = (S1 - S3) * (T2 - T3) - (S2 - S3) * (T1 - T3)
    assert not det.is_zero()
    w1 = ((S0 - S3) * (T2 - T3) - (S2 - S3) * (T0 - T3)) / det
    w2 = ((S1 - S3) * (T0 - T3) - (S0 - S3) * (T1 - T3)) / det
    w3 = QSqrt3(1) - w1 - w2
    assert w1 + w2 + w3 == QSqrt3(1)
    assert w1 * S1 + w2 * S2 + w3 * S3 == S0
    assert w1 * T1 + w2 * T2 + w3 * T3 == T0
    return w1, w2, w3


def main():
    t0 = time.time()
    v0 = Fraction(3911649, 5000000)
    S0, T0 = QSqrt3(2 + 2 * v0), QSqrt3(1 + 3 * v0)

    print("=== Exact Certificate A Verifier for E = SIC_2 (+) SIC_2 ===")
    print(f"Target visibility v0 = {v0} = {float(v0):.10f}")
    print(f"Target (S0, T0)      = ({S0.a}, {T0.a}) = ({S0.to_float():.10f}, {T0.to_float():.10f})")

    P2, P4, E_target = build_target_povm(v0)
    G = build_full_symmetry_group_576(P2)
    print(f"[OK] Built target POVM (8 effects, sum = I_4) and verified all {len(G)} unitary elements of G.")

    U1 = cayley_unitary(SEED1_K_NUM, DENOM)
    U2 = cayley_unitary(SEED2_K_NUM, DENOM)
    U3 = mat_eye(4, QI)
    print("[OK] Reconstructed exact unitary seeds U_1, U_2, U_3 in Q(i)^{4x4} and verified U^dag U = U U^dag = I_4.")

    twirled = []
    for name, U, lbls in [("Seed 1", U1, SEED1_LABELS), ("Seed 2", U2, SEED2_LABELS), ("Seed 3", U3, SEED3_LABELS)]:
        Fbar_qi = twirl_seed_literal_576(U, lbls, G)
        Fbar, S, T, alpha, beta, gamma = extract_ST_and_verify_canonical_form(Fbar_qi, P4)
        twirled.append((name, Fbar, S, T, alpha, beta, gamma))
        print(
            f"[OK] {name} (labels={lbls}): "
            f"S = {S.to_float():.10f}, T = {T.to_float():.10f} | "
            f"(alpha, beta, gamma) = ({alpha.to_float():.10f}, {beta.to_float():.10f}, {gamma.to_float():.10f})"
        )

    _, F1, S1, T1, _, _, _ = twirled[0]
    _, F2, S2, T2, _, _, _ = twirled[1]
    _, F3, S3, T3, _, _, _ = twirled[2]

    L1 = QSqrt3(2) * T1 - QSqrt3(3) * S1 + QSqrt3(4)
    L2 = QSqrt3(2) * T2 - QSqrt3(3) * S2 + QSqrt3(4)
    assert L1.is_strictly_positive() and (-L2).is_strictly_positive()
    lam = L1 / (L1 - L2)
    S_cross = (QSqrt3(1) - lam) * S1 + lam * S2
    v_cross = (S_cross - QSqrt3(2)) / 2
    margin = v_cross - QSqrt3(v0)
    assert margin.is_strictly_positive()
    print(f"[OK] Segment Seed 1 -- Seed 2 crosses target line at v_cross = {v_cross.to_float():.10f}")
    print(f"     Exact margin v_cross - v0 = +{margin.to_float():.10f} > 0 (certified in Q(sqrt(3))).")

    w1, w2, w3 = solve_barycentric_weights(S1, T1, S2, T2, S3, T3, S0, T0)
    assert w1.is_strictly_positive() and w2.is_strictly_positive() and w3.is_strictly_positive()
    assert w1 + w2 + w3 == QSqrt3(1)
    print("[OK] Exact strictly positive barycentric weights in Q(sqrt(3)):")
    print(f"     w1 = {w1.to_float():.12f} > 0")
    print(f"     w2 = {w2.to_float():.12f} > 0")
    print(f"     w3 = {w3.to_float():.12f} > 0")
    print("     w1 + w2 + w3 == 1 (exact)")

    cw1, cw2, cw3 = QISqrt3(w1), QISqrt3(w2), QISqrt3(w3)
    for a in range(8):
        lhs = mat_add(mat_add(mat_scale(cw1, F1[a]), mat_scale(cw2, F2[a])), mat_scale(cw3, F3[a]))
        assert mat_eq(lhs, E_target[a]), f"EXACT OPERATOR MISMATCH at outcome a={a}!"
    print("[OK] Verified EXACT operator equality sum_{k=1}^3 w_k * Fbar^(k)_a == E_a(v0) for ALL a = 0..7 in Q(i, sqrt(3))^{4x4}!")

    print(f"\nALL EXACT ASSERTIONS PASSED in {time.time() - t0:.2f}s.")
    print("CONCLUSION: Certificate A CERTIFIED — E = SIC_2 (+) SIC_2 IS projectively simulable at v0 = 3911649/5000000.")


if __name__ == "__main__":
    main()

