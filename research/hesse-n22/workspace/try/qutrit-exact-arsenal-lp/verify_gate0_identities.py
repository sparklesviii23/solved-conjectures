"""Gate 0 for try/qutrit-exact-arsenal-lp.  Standard library only.

Run from an empty directory:
    cd /tmp && python3 -IS "/abs/path/verify_gate0_identities.py"

Everything asserted here is EXACT (fractions.Fraction over Q(i)).

Part A  audit of the archived dual witnesses of try/qutrit-conditional-parseval-lp:
        every stored binary64 number is read as the exact rational it denotes; a row is
        certified to sit on a tuple violating Equation (P) when an explicit Gaussian-
        rational vector q gives Delta^P_{uv} <= s_u + q*(Y_v-Y_u)q/q*q - (2 s_u+s_v)/12 <= 0.
Part B  rational Parseval frames n = 4, 5, 7, 9 (Cayley transforms, skewed weights) with
        rational anisotropic kernel costs: the zero-mean / conditional identities used by
        the arsenal masters, the B2 normal-average and closed-form pair optimum, the
        fixed-axis J_Y reweighting, and the pair-merged grouping identity.
Part C  the barycenter / upper-trace constants and their averaging identities.
Part D  injected mutations; each must be rejected.
"""
import ast, json, struct, sys, zipfile, itertools, math, cmath
from fractions import Fraction as F
from pathlib import Path

HERE = Path(__file__).resolve().parent
OLD = HERE.parent / 'qutrit-conditional-parseval-lp'

# ---------------------------------------------------------------- constants (S = sum c_u s_u = 1)
MCUT_S3 = F(1953, 10000)            # certified min-trace tail of verify_qutrit_075.pyz (S = 3)
PINCH_S3 = F(43253, 1586506)        # pinching_threshold(3) of verify_075_direct.pyz (S = 3)
CMAX = F(992831, 10**6)             # large_contact_gate of verify_075_direct.pyz
ANISO = F(77, 2423)                 # anisotropy_cap of verify_075_direct.pyz
MCUT = MCUT_S3 / 3
COST = PINCH_S3 / 3
BARY = COST / 3
UT = F(10, 3) - 12 * BARY


# ---------------------------------------------------------------- Gaussian rationals
class G:
    __slots__ = ('r', 'i')

    def __init__(self, r, i=0):
        self.r = F(r); self.i = F(i)

    def __add__(a, b):
        b = b if isinstance(b, G) else G(b); return G(a.r + b.r, a.i + b.i)
    __radd__ = __add__

    def __sub__(a, b):
        b = b if isinstance(b, G) else G(b); return G(a.r - b.r, a.i - b.i)

    def __rsub__(a, b): return G(b) - a

    def __neg__(a): return G(-a.r, -a.i)

    def __mul__(a, b):
        if not isinstance(b, G): return G(a.r * b, a.i * b)
        return G(a.r * b.r - a.i * b.i, a.r * b.i + a.i * b.r)
    __rmul__ = __mul__

    def __truediv__(a, b):
        if not isinstance(b, G): return G(a.r / b, a.i / b)
        d = b.r * b.r + b.i * b.i
        return G((a.r * b.r + a.i * b.i) / d, (a.i * b.r - a.r * b.i) / d)

    def conj(a): return G(a.r, -a.i)

    def abs2(a): return a.r * a.r + a.i * a.i

    def __eq__(a, b):
        b = b if isinstance(b, G) else G(b); return a.r == b.r and a.i == b.i

    def __hash__(a): return hash((a.r, a.i))


Z0 = G(0)


def mat(n, m, f): return [[f(a, b) for b in range(m)] for a in range(n)]
def eye(n): return mat(n, n, lambda a, b: G(1) if a == b else G(0))
def mmul(A, B): return [[sum((A[a][k] * B[k][b] for k in range(len(B))), Z0) for b in range(len(B[0]))] for a in range(len(A))]
def madd(A, B): return [[x + y for x, y in zip(r, s)] for r, s in zip(A, B)]
def msub(A, B): return [[x - y for x, y in zip(r, s)] for r, s in zip(A, B)]
def mscale(t, A): return [[x * t for x in r] for r in A]
def adj(A): return [[A[b][a].conj() for b in range(len(A))] for a in range(len(A[0]))]
def tr(A): return sum((A[a][a] for a in range(len(A))), Z0)
def rtr(A):
    t = tr(A); assert t.i == 0; return t.r
def outer(v): return [[v[a] * v[b].conj() for b in range(len(v))] for a in range(len(v))]
def inner(u, v): return sum((x.conj() * y for x, y in zip(u, v)), Z0)    # <u|v>
def apply(A, v): return [sum((A[a][b] * v[b] for b in range(len(v))), Z0) for a in range(len(A))]
def quad(A, v):
    t = inner(v, apply(A, v)); assert t.i == 0; return t.r
def is_zero(A): return all(x == 0 for r in A for x in r)
def meq(A, B): return is_zero(msub(A, B))


def inverse(A):
    n = len(A)
    M = [list(r) + [G(1) if a == b else G(0) for b in range(n)] for a, r in enumerate(A)]
    for j in range(n):
        k = next(k for k in range(j, n) if not M[k][j] == 0)
        M[j], M[k] = M[k], M[j]
        p = M[j][j]
        M[j] = [x / p for x in M[j]]
        for k in range(n):
            if k != j and not M[k][j] == 0:
                f = M[k][j]
                M[k] = [x - f * y for x, y in zip(M[k], M[j])]
    return [r[n:] for r in M]


def det3(M):
    return (M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1])
            - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
            + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0]))


def psd_minors(M):
    """Exact PSD test of a Hermitian matrix: every principal minor is >= 0."""
    n = len(M)
    for size in range(1, n + 1):
        for S in itertools.combinations(range(n), size):
            sub = [[M[a][b] for b in S] for a in S]
            if size == 1: d = sub[0][0]
            elif size == 2: d = sub[0][0] * sub[1][1] - sub[0][1] * sub[1][0]
            else: d = det3(sub)
            assert d.i == 0
            if d.r < 0: return False
    return True


# ---------------------------------------------------------------- rational Parseval frames
def frame(n, seed, skew):
    """First three rows of the Cayley transform of an anti-Hermitian Gaussian-integer matrix."""
    state = [seed * 7919 + 17]

    def rnd(lo, hi):
        state[0] = (1103515245 * state[0] + 12345) % (2**31)
        return lo + state[0] % (hi - lo + 1)
    K = mat(n, n, lambda a, b: G(rnd(-3, 3) * (skew if a == 0 or b == 0 else 1), rnd(-3, 3)))
    A = msub(K, adj(K))
    U = mmul(msub(eye(n), A), inverse(madd(eye(n), A)))
    assert meq(mmul(U, adj(U)), eye(n))
    V = U[:3]
    f = [[V[a][l] for a in range(3)] for l in range(n)]
    c = [sum((x.abs2() for x in v), F(0)) for v in f]
    assert all(x > 0 for x in c) and sum(c) == 3
    return c, f


def costs(c, f, seed):
    state = [seed * 104729 + 3]

    def rnd(lo, hi):
        state[0] = (1103515245 * state[0] + 12345) % (2**31)
        return lo + state[0] % (hi - lo + 1)
    Y = []
    for l, v in enumerate(f):
        Q = msub(eye(3), mscale(1 / c[l], outer(v)))
        g1 = [G(rnd(-4, 4), rnd(-4, 4)) for _ in range(3)]
        g2 = [G(rnd(-1, 1), rnd(-1, 1)) for _ in range(3)]
        W = madd(outer(g1), mscale(F(1, 7 + l), outer(g2)))            # anisotropic, full rank on Q_l
        Y.append(mmul(mmul(Q, W), Q))
    S = sum(c[l] * rtr(Y[l]) for l in range(len(c)))
    return [mscale(1 / S, y) for y in Y]


class Tuple:
    def __init__(self, c, f, Y):
        self.n = n = len(c); self.c = c; self.f = f; self.Y = Y
        self.P = [mscale(1 / c[l], outer(f[l])) for l in range(n)]
        self.Q = [msub(eye(3), p) for p in self.P]
        self.s = [rtr(y) for y in Y]
        self.S = sum(c[l] * self.s[l] for l in range(n))
        # x[k][j] = |<r_k|r_j>|^2 ; a[i][j] = <r_j|Y_i|r_j> ; q[k][i] = a[i][k]
        self.x = [[rtr(mmul(self.P[k], self.P[j])) for j in range(n)] for k in range(n)]
        self.a = [[rtr(mmul(Y[i], self.P[j])) for j in range(n)] for i in range(n)]
        self.D = [[mmul(mmul(self.Q[k], self.P[j]), self.Q[k]) for j in range(n)] for k in range(n)]
        self.B = [[mmul(mmul(self.Q[k], Y[i]), self.Q[k]) for i in range(n)] for k in range(n)]
        self.Ybar = mscale(F(1, 3), [[sum((c[l] * Y[l][a][b] for l in range(n)), Z0) for b in range(3)] for a in range(3)])

    def t(self, k, j): return 1 - self.x[k][j]
    def q(self, k, i): return self.a[i][k]
    def p(self, k, i): return self.s[i] - self.a[i][k]

    def vol(self, k, i, j):
        if len({k, i, j}) < 3: return F(0)
        Gm = [[inner(self.f[a], self.f[b]) for b in (k, i, j)] for a in (k, i, j)]
        d = det3(Gm); assert d.i == 0
        return d.r / (self.c[k] * self.c[i] * self.c[j])

    def rows(self):
        n = self.n
        return [(k, i, j) for k in range(n) for i in range(n) for j in range(n) if i != k and j != k]

    def prob(self, k, i, j):
        m = 3 - self.c[k]
        return self.c[k] * self.c[i] * self.c[j] / (3 * m * m)


def check_tuple(tp, mut=''):
    n, c, s, S = tp.n, tp.c, tp.s, tp.S
    assert S == 1
    I3 = eye(3)
    assert meq(sum_mats([mscale(c[l], tp.P[l]) for l in range(n)]), I3), 'Parseval'
    for l in range(n):
        assert is_zero([[x] for x in apply(tp.Y[l], tp.f[l])]), 'kernel'
        assert psd_minors(tp.Y[l]), 'Y psd'
    rows = tp.rows()
    prob = {r: tp.prob(*r) for r in rows}
    assert sum(prob.values()) == 1
    checks = 0
    for k in range(n):
        m = 3 - c[k]
        others = [j for j in range(n) if j != k]
        w = {j: c[j] / m for j in others}                      # conditional law of j given k
        assert sum(w.values()) == 1
        cond = {j: m * s[j] + c[k] * s[k] for j in others}
        # (b) conditional S-identity: E_j[(3-c_k)s_j + c_k s_k] = S  for every (k, i)
        mm = 3 if mut == 'S-identity' else m
        assert sum(w[j] * (mm * s[j] + c[k] * s[k]) for j in others) == S, 'S-identity'
        # plane Parseval: sum_j c_j Q_k P_j Q_k = Q_k ; off-diagonal: sum_j c_j Q_k P_j P_k = 0
        assert meq(sum_mats([mscale(c[j], tp.D[k][j]) for j in others]), tp.Q[k]), 'plane Parseval'
        assert is_zero(sum_mats([mscale(c[j], mmul(mmul(tp.Q[k], tp.P[j]), tp.P[k])) for j in others])), 'offdiag'
        # radial: E_j[t_kj] = 2/m ; the B2 plane weights c_j t_kj / 2 form a probability law
        assert sum(w[j] * tp.t(k, j) for j in others) == F(2) / m, 'radial'
        assert sum(c[j] * tp.t(k, j) for j in others) == 2
        # B2 normal average: sum_j c_j t_kj N_kj = Q_k with N_kj = Q_k - D_kj / t_kj
        Nsum = [[Z0] * 3 for _ in range(3)]
        for j in others:
            tj = tp.t(k, j)
            if tj == 0: continue
            N = msub(tp.Q[k], mscale(1 / tj, tp.D[k][j]))
            assert meq(mmul(N, N), N) and rtr(N) == 1
            Nsum = madd(Nsum, mscale(c[j] * tj, N))
        target = tp.Q[k] if mut != 'B2-normal' else mscale(F(1, 2), tp.Q[k])
        assert meq(Nsum, target), 'B2 normal mean'
        # barycenter coupling identities
        assert sum(c[i] * tp.q(k, i) for i in others) == 3 * quad(tp.Ybar, tp.f[k]) / c[k], 'bary q'
        assert meq(sum_mats([mscale(c[i], tp.B[k][i]) for i in others]),
                   mmul(mmul(tp.Q[k], msub(mscale(3, tp.Ybar), mscale(c[k], tp.Y[k]))), tp.Q[k])), 'bary B'
        for j in range(n):
            assert sum(c[i] * tp.a[i][j] for i in others) + c[k] * tp.a[k][j] == 3 * quad(tp.Ybar, tp.f[j]) / c[j], 'bary a'
        # Gurvits / inclusion: sum_{i<j} c_i c_j D_kij = 1, sum_j c_j D_kij = t_ki
        assert sum(c[i] * c[j] * tp.vol(k, i, j) for i, j in itertools.combinations(others, 2)) == 1, 'Gurvits pivot'
        for i in others:
            assert sum(c[j] * tp.vol(k, i, j) for j in others) == tp.t(k, i), 'pair volume'
            # conditional (k,i) zero means over j
            Hs = {'B': tp.B[k][i], 't B': mscale(tp.t(k, i), tp.B[k][i]),
                  'p D': mscale(tp.p(k, i), tp.D[k][i]), 'q D': mscale(tp.q(k, i), tp.D[k][i]),
                  's D': mscale(s[i], tp.D[k][i]), 'a_ki D': mscale(tp.a[k][i], tp.D[k][i]),
                  'Jordan B D': mscale(F(1, 2), madd(mmul(tp.B[k][i], tp.D[k][i]), mmul(tp.D[k][i], tp.B[k][i]))),
                  'Yk': tp.Y[k], 't Yk': mscale(tp.t(k, i), tp.Y[k]),
                  'Jordan Yk D': mscale(F(1, 2), madd(mmul(tp.Y[k], tp.D[k][i]), mmul(tp.D[k][i], tp.Y[k])))}
            for name, H in Hs.items():
                assert meq(mmul(mmul(tp.Q[k], H), tp.Q[k]), H)
                # phi_j* H phi_j = tr(H D_kj) (phase independent)
                val = sum(w[j] * (m * rtr(mmul(H, tp.D[k][j])) - rtr(H)) for j in others)
                assert val == 0, 'plane ' + name
                checks += 1
            rp = sum(w[j] * (m * m * tp.a[i][j] + m * c[k] * tp.q(k, i) - m * s[i]) for j in others)
            assert rp == 0, 'row Parseval'
            # nonnegative-column reweighting: each column's conditional mean equals its gate slack
            assert sum(w[j] * (s[i] - MCUT * cond[j]) for j in others) == s[i] - MCUT * S
            assert sum(w[j] * (UT * cond[j] - s[i]) for j in others) == UT * S - s[i]
            # fixed-axis J_Y with unnormalised rational axes (degree-4 homogeneous identity)
            for u in (tp.f[k], tp.f[i], apply(tp.Q[k], tp.f[i])):
                nu = inner(u, u).r
                J = sum(c[l] * quad(tp.P[l], u) * quad(tp.Y[l], u) for l in range(n))
                term = sum(w[j] * (m * quad(tp.P[j], u) * quad(tp.Y[j], u)
                                   + c[k] * quad(tp.P[k], u) * quad(tp.Y[k], u) - COST * nu * nu * cond[j]) for j in others)
                assert term == J - COST * nu * nu * S, 'J_Y fixed axis'
                # J_Y(u) <= <u|3 Ybar|u> |u|^2  (gives Ybar >= COST/3 I)
                assert J <= 3 * quad(tp.Ybar, u) * nu
            checks += 4
        for j in others:
            # closed-form pair optimum used by B2: C_opt = tr(Pi Y_j) + lambda_min(Pi (Y_k - Y_j) Pi)
            xk, tj = tp.x[k][j], tp.t(k, j)
            if xk == 0 or tj == 0: continue
            a1, b1 = tp.a[k][j], tp.a[j][k]
            Pi = madd(tp.P[k], mscale(1 / tj, tp.D[k][j]))
            assert meq(mmul(Pi, Pi), Pi) and rtr(Pi) == 2
            assert rtr(mmul(Pi, tp.Y[k])) == a1 / tj and rtr(mmul(Pi, tp.Y[j])) == b1 / tj
            M = mmul(mmul(Pi, msub(tp.Y[k], tp.Y[j])), Pi)
            T1, T2 = rtr(M), rtr(mmul(M, M))
            disc = 2 * T2 - T1 * T1                          # (mu1 - mu2)^2 on the plane
            E = tj * (a1 + b1) ** 2 + xk * (a1 - b1) ** 2
            sign = -1 if mut == 'Copt' else 1
            assert 2 * tj * rtr(mmul(Pi, tp.Y[j])) + tj * T1 == sign * (a1 + b1), 'C_opt rational part'
            assert tj * tj * disc == E, 'C_opt radical'
            checks += 1
    # unconditional zero-mean columns and the pair-merged grouping
    cols = {}
    for (k, i, j) in rows:
        m = 3 - c[k]; cj = m * s[j] + c[k] * s[k]
        cols[(k, i, j)] = [3 * s[k] - cj,
                          m * m / 2 * tp.vol(k, i, j) * (s[i] + s[j] + s[k]) - cj,
                          3 * m * tp.q(k, i) - cj,
                          S - cj]
    for col in range(4):
        tot = sum(prob[r] * cols[r][col] for r in rows)
        assert tot == 0, ('unconditional', col)
    # Gurvits: sum_T c c c D_T = 1 (Cauchy-Binet)
    assert sum(c[a] * c[b] * c[d] * tp.vol(a, b, d) for a, b, d in itertools.combinations(range(n), 3)) == 1
    # (a) grouping identity with keys tuple(sorted(set(t)))
    keyf = (lambda t: tuple(sorted(t))) if mut == 'grouping' else (lambda t: tuple(sorted(set(t))))
    mass, acc = {}, {}
    for r in rows:
        key = keyf(r)
        mass[key] = mass.get(key, 0) + prob[r]
        acc[key] = [u + prob[r] * v for u, v in zip(acc.get(key, [F(0)] * 5), cols[r] + [tp.a[r[1]][r[2]]])]
    for col in range(5):
        lhs = sum(mass[key] * (acc[key][col] / mass[key]) for key in mass)
        rhs = sum(prob[r] * (cols[r] + [tp.a[r[1]][r[2]]])[col] for r in rows)
        assert lhs == rhs
    for a, b in itertools.permutations(range(n), 2):
        assert keyf((a, b, b)) == keyf((b, a, a)), 'pair merge'
    pair_keys = [key for key in mass if len(key) == 2]
    assert len(pair_keys) == n * (n - 1) // 2 and len(mass) == len(pair_keys) + math.comb(n, 3)
    return checks


def sum_mats(Ms):
    out = [[Z0] * 3 for _ in range(3)]
    for M in Ms: out = madd(out, M)
    return out


def barycenter(tp, mut=''):
    """Averaging identities behind Y_bar >= BARY I, eq.(P)-bar and the upper trace cut."""
    n, c, s, S = tp.n, tp.c, tp.s, tp.S
    w = [c[v] / 3 for v in range(n)]
    assert sum(w) == 1
    k56 = F(4, 5) if mut == 'baa-coefficient' else F(5, 6)
    for u in range(n):
        # Delta^baa_{vu} = 5/6 s_v - <r_u|Y_v|r_u> - s_u/12, with Delta^baa_{uu} = 3/4 s_u
        avg = sum(w[v] * (k56 * s[v] - tp.a[v][u] - s[u] / 12) for v in range(n))
        assert avg == F(5, 18) * S - quad(tp.Ybar, tp.f[u]) / c[u] - s[u] / 12, 'baa average'
        assert k56 * s[u] - tp.a[u][u] - s[u] / 12 == F(3, 4) * s[u]
        # linear part of eq.(P) averaged over v ~ c_v/3
        lin = sum(w[v] * (s[u] - (2 * s[u] + s[v]) / 12) for v in range(n))
        assert lin == s[u] - (2 * s[u] + S / 3) / 12
        assert meq(sum_mats([mscale(w[v], msub(tp.Y[v], tp.Y[u])) for v in range(n)]), msub(tp.Ybar, tp.Y[u]))
        # isotropic costs Q/6 satisfy Delta^P >= 1/12: (I + P_u - P_v)/6 >= 0
        for v in range(n):
            if v != u:
                assert psd_minors(mscale(F(1, 6), msub(madd(eye(3), tp.P[u]), tp.P[v])))
    assert rtr(tp.Ybar) == S / 3


def constants(mut=''):
    ut = UT if mut != 'UT' else F(7846023, 2379759)
    assert MCUT == F(651, 10000)
    assert COST == F(43253, 4759518) and BARY == F(43253, 14278554)
    assert ut == F(7846024, 2379759), 'upper trace constant'
    assert F(10, 3) - 12 * F(43253, 14278554) == F(7846024, 2379759)
    # the pasted 19539/300000 exceeds the certified tail 1953/30000 and is NOT used
    assert F(19539, 300000) > MCUT


# ---------------------------------------------------------------- Part A: audit of archived duals
def npy(blob):
    assert blob[:6] == b'\x93NUMPY'
    major = blob[6]
    if major == 1: hl = struct.unpack('<H', blob[8:10])[0]; off = 10
    else: hl = struct.unpack('<I', blob[8:12])[0]; off = 12
    head = ast.literal_eval(blob[off:off + hl].decode('latin1'))
    data = blob[off + hl:]
    shape = head['shape']; descr = head['descr']
    assert not head['fortran_order']
    count = 1
    for d in shape: count *= d
    if descr == '<f8':
        vals = list(struct.unpack('<%dd' % count, data[:8 * count]))
    elif descr.startswith('<U'):
        w = int(descr[2:])
        vals = [data[4 * w * a:4 * w * (a + 1)].decode('utf-32-le').rstrip('\x00') for a in range(count)]
    else:
        raise ValueError(descr)
    return shape, vals


def min_eigvec(M):
    """Float lowest eigenvector of a 3x3 Hermitian matrix (trigonometric eigenvalue, cross product)."""
    A = [[complex(float(x.r), float(x.i)) for x in r] for r in M]
    q = (A[0][0] + A[1][1] + A[2][2]).real / 3
    Bm = [[A[a][b] - (q if a == b else 0) for b in range(3)] for a in range(3)]
    p2 = sum(abs(x) ** 2 for r in Bm for x in r) / 6
    p = p2 ** .5
    if p < 1e-300:
        return [1 + 0j, 0j, 0j]
    C = [[x / p for x in r] for r in Bm]
    detC = (C[0][0] * (C[1][1] * C[2][2] - C[1][2] * C[2][1]) - C[0][1] * (C[1][0] * C[2][2] - C[1][2] * C[2][0])
            + C[0][2] * (C[1][0] * C[2][1] - C[1][1] * C[2][0])).real / 2
    phi = math.acos(max(-1.0, min(1.0, detC))) / 3
    lam = q + 2 * p * math.cos(phi + 2 * math.pi / 3)
    rows = [[A[a][b] - (lam if a == b else 0) for b in range(3)] for a in range(3)]
    best = None
    for a, b in ((0, 1), (0, 2), (1, 2)):
        r0, r1 = rows[a], rows[b]
        v = [r0[1] * r1[2] - r0[2] * r1[1], r0[2] * r1[0] - r0[0] * r1[2], r0[0] * r1[1] - r0[1] * r1[0]]
        nv = sum(abs(x) ** 2 for x in v)
        if best is None or nv > best[0]: best = (nv, v)
    nv, v = best
    if nv < 1e-300: return [1 + 0j, 0j, 0j]
    return [x / nv ** .5 for x in v]


def exact_vec(v):
    return [G(F(x.real).limit_denominator(10**12), F(x.imag).limit_denominator(10**12)) for x in v]


def audit():
    report = {}
    for run in ('cpu-check', 'rtx25'):
        for name in ('G1-summed', 'Core-4-summed', 'G1-ordered', 'Core-4-ordered'):
            base = OLD / run / name
            with zipfile.ZipFile(base.with_suffix('.npz')) as z:
                _, weights = npy(z.read('weights.npy'))
                _, labels = npy(z.read('labels.npy'))
            book = json.loads(base.with_suffix('.json').read_text())
            cache = {}
            tot = F(0); bad_tuple = F(0); bad_local = F(0); nt = nl = 0; undetermined = 0
            for wt, lab in zip(weights, labels):
                wt = F(wt); tot += wt
                case, *idx = json.loads(lab)
                if case not in cache:
                    it = book[case]
                    Yr, Yi = it['Y']
                    Ys = []
                    for l in range(len(it['c'])):
                        Y = [[G(F(Yr[l][a][b]), F(Yi[l][a][b])) for b in range(3)] for a in range(3)]
                        Ys.append(mscale(F(1, 2), madd(Y, adj(Y))))           # exact Hermitian part
                    s = [rtr(Y) for Y in Ys]
                    viol = {}
                    for u, v in itertools.permutations(range(len(Ys)), 2):
                        M = msub(Ys[v], Ys[u])
                        lin = s[u] - (2 * s[u] + s[v]) / 12
                        # cheap exact screen with the linear specialisation q = r_v is unavailable
                        # exactly (r_v irrational); use a float eigenvector, rationalised.
                        q = exact_vec(min_eigvec(M))
                        nq = inner(q, q).r
                        if nq == 0: continue
                        upper = lin + quad(M, q) / nq                   # >= Delta^P_{uv}
                        if upper <= 0: viol[(u, v)] = upper
                    cache[case] = viol
                viol = cache[case]
                if viol:
                    bad_tuple += wt; nt += 1
                loc = set(idx)
                if any(u in loc and v in loc for u, v in viol):
                    bad_local += wt; nl += 1
            report[run + '/' + name] = dict(rows=len(weights), tuple_rows=nt, tuple_weight=bad_tuple / tot,
                                            local_rows=nl, local_weight=bad_local / tot)
    return report


# ---------------------------------------------------------------- main
def build_tuples():
    out = []
    for n, seed, skew in ((4, 1, 1), (5, 2, 3), (7, 3, 1), (9, 4, 2)):
        c, f = frame(n, seed, skew)
        Y = costs(c, f, seed)
        out.append(Tuple(c, f, Y))
    return out


def run_all(tuples, mut=''):
    constants(mut)
    total = 0
    for tp in tuples:
        total += check_tuple(tp, mut)
        barycenter(tp, mut)
    return total


def main():
    if not __debug__: raise RuntimeError('assertions required')
    tuples = build_tuples()
    for tp in tuples:
        print('exact frame n=%d weights=%s' % (tp.n, [str(x) for x in tp.c]), flush=True)
    total = run_all(tuples)
    print('exact Part B/C: %d conditional checks on %d rational frames passed; S = 1 on each' % (total, len(tuples)), flush=True)
    rejected = 0
    for mut in ('S-identity', 'B2-normal', 'Copt', 'grouping', 'baa-coefficient', 'UT'):
        try:
            run_all(tuples[:2], mut)
        except AssertionError:
            rejected += 1
            print('exact mutation rejected:', mut, flush=True)
        else:
            raise SystemExit('mutation accepted: ' + mut)
    print('exact Part D: %d/6 mutations rejected' % rejected, flush=True)
    if '--skip-audit' not in sys.argv:
        rep = audit()
        for key, r in rep.items():
            tw, lw = r['tuple_weight'], r['local_weight']
            print('exact audit %s: %d active rows; certified eq.(P) violation on the tuple: %d rows, dual-weight '
                  'share in [%s, %s]; inside the row labels: %d rows, share in [%s, %s]' % (
                      key, r['rows'], r['tuple_rows'], F(math.floor(tw * 10**6), 10**6), F(math.ceil(tw * 10**6), 10**6),
                      r['local_rows'], F(math.floor(lw * 10**6), 10**6), F(math.ceil(lw * 10**6), 10**6)), flush=True)
        g = rep['cpu-check/G1-summed']
        assert g['tuple_rows'] >= 30 and g['tuple_weight'] > F(99, 100)
    print('exact Gate 0 complete', flush=True)


if __name__ == '__main__':
    main()
