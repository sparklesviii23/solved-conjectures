"""Exact / outward-rounded checks for the planted-ray + antipodal Bloch bound.
Run:  python3 -IS verify_bloch.py      (standard library only, assertions on)

Part A (exact, field Q(sqrt(-3))):  Hesse SIC with isotropic and covariant anisotropic costs.
Part B (outward-rounded rational intervals): the m = 63/100 tuple of shared_tuple.py.
Part C (exact): the elementary bound v_Bloch >= 1/(1+2m) is checked on the fixtures (the proof is in the note).

For direction u (projector Pu, Pi = I - Pu) and labels (a; j, k) the best antipodal pair has
   cost = tr(Pu A_a) + (tr Pi A_j + tr Pi A_k)/2 - sqrt(D)/2,   D = 2 tr(M^2) - (tr M)^2,  M = Pi (A_j - A_k) Pi,
and the triple passes exactly for v <= 1 - 3 cost/(s_a+s_j+s_k).
"""
from fractions import Fraction as F
from math import isqrt

# ---------------- exact field Q(sqrt(-3)) ----------------
class K:
    __slots__ = ('a', 'b')                       # a + b*sqrt(-3)
    def __init__(s, a=0, b=0): s.a = F(a); s.b = F(b)
    def __add__(s, o): o = K.c(o); return K(s.a + o.a, s.b + o.b)
    __radd__ = __add__
    def __neg__(s): return K(-s.a, -s.b)
    def __sub__(s, o): o = K.c(o); return K(s.a - o.a, s.b - o.b)
    def __rsub__(s, o): return K.c(o) - s
    def __mul__(s, o): o = K.c(o); return K(s.a * o.a - 3 * s.b * o.b, s.a * o.b + s.b * o.a)
    __rmul__ = __mul__
    def conj(s): return K(s.a, -s.b)
    def real(s):
        assert s.b == 0; return s.a
    def divreal(s, r): return K(s.a / r, s.b / r)
    @staticmethod
    def c(o): return o if isinstance(o, K) else K(o)

# ---------------- outward-rounded intervals ----------------
SC = 1 << 150
def dn(x): return F((x * SC).__floor__(), SC)
def up(x): return F((x * SC).__ceil__(), SC)
class R:
    __slots__ = ('lo', 'hi')
    def __init__(s, lo=0, hi=None):
        s.lo = F(lo); s.hi = F(lo if hi is None else hi); assert s.lo <= s.hi
    @staticmethod
    def c(o): return o if isinstance(o, R) else R(o)
    def __add__(s, o): o = R.c(o); return R(dn(s.lo + o.lo), up(s.hi + o.hi))
    __radd__ = __add__
    def __neg__(s): return R(-s.hi, -s.lo)
    def __sub__(s, o): return s + (-R.c(o))
    def __rsub__(s, o): return R.c(o) - s
    def __mul__(s, o):
        o = R.c(o); p = [s.lo * o.lo, s.lo * o.hi, s.hi * o.lo, s.hi * o.hi]
        return R(dn(min(p)), up(max(p)))
    __rmul__ = __mul__
    def inv(s):
        assert s.lo > 0; return R(dn(1 / s.hi), up(1 / s.lo))
    def sqrt(s):
        lo = max(s.lo, F(0)); assert s.hi >= 0
        f = lambda x: F(isqrt((x * SC * SC).__floor__()), SC)
        g = lambda x: F(isqrt((x * SC * SC).__ceil__()) + 1, SC)
        return R(f(lo), g(s.hi))
class C:
    __slots__ = ('re', 'im')
    def __init__(s, re=0, im=0): s.re = R.c(re); s.im = R.c(im)
    @staticmethod
    def c(o): return o if isinstance(o, C) else C(o)
    def __add__(s, o): o = C.c(o); return C(s.re + o.re, s.im + o.im)
    __radd__ = __add__
    def __neg__(s): return C(-s.re, -s.im)
    def __sub__(s, o): o = C.c(o); return C(s.re - o.re, s.im - o.im)
    def __mul__(s, o): o = C.c(o); return C(s.re * o.re - s.im * o.im, s.re * o.im + s.im * o.re)
    __rmul__ = __mul__
    def conj(s): return C(s.re, -s.im)
    def real(s): return s.re
    def divreal(s, r): q = r.inv(); return C(s.re * q, s.im * q)

# ---------------- generic 3x3 linear algebra ----------------
I3 = range(3)
def outer(v): return [[v[i] * v[j].conj() for j in I3] for i in I3]
def mmul(X, Y): return [[sum((X[i][k] * Y[k][j] for k in I3), 0 * X[0][0]) for j in I3] for i in I3]
def madd(X, Y, sy=1): return [[X[i][j] + sy * Y[i][j] for j in I3] for i in I3]
def mscale(X, r): return [[X[i][j] * r for j in I3] for i in I3]
def tr(X): return (X[0][0] + X[1][1] + X[2][2]).real()
def trp(X, Y): return sum((X[i][k] * Y[k][i] for i in I3 for k in I3), 0 * X[0][0]).real()
def nrm2(v): return sum((x * x.conj() for x in v), 0 * v[0]).real()
def unitproj(v): n = nrm2(v); return [[e.divreal(n) for e in row] for row in outer(v)]
def cross_conj(a, b):
    c = [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]
    return [x.conj() for x in c]
def ident(one): z = one * 0; return [[one if i == j else z for j in I3] for i in I3]

def triples(rays, A, s, one, kinds=('ray', 'normal')):
    """yield (tag, (a,j,k), r, D, S):  v(triple) = r + (3/(2S)) sqrt(D)  ... returned as pieces."""
    n = len(rays)
    dirs = []
    if 'ray' in kinds: dirs += [(('ray', i), rays[i]) for i in range(n)]
    if 'normal' in kinds:
        dirs += [(('normal', i, j), cross_conj(rays[i], rays[j])) for i in range(n) for j in range(i + 1, n)]
    Id = ident(one)
    for tag, u in dirs:
        Pu = unitproj(u); Pi = madd(Id, Pu, -1)
        cu = [trp(Pu, a) for a in A]
        PA = [mmul(mmul(Pi, a), Pi) for a in A]
        tb = [tr(x) for x in PA]
        for j in range(n):
            for k in range(j, n):
                M = madd(PA[j], PA[k], -1)
                t = tb[j] - tb[k]
                D = 2 * trp(M, M) - t * t
                for a in range(n):
                    yield tag, (a, j, k), cu[a] + (tb[j] + tb[k]) / 2 if not isinstance(D, R) else cu[a] + (tb[j] + tb[k]) * F(1, 2), D, s[a] + s[j] + s[k]

# exact comparison of p + q*sqrt(D) (q >= 0) numbers
def sgn_rat_plus_sqrt(p, d):                # sign of p + sqrt(d), d >= 0
    if p >= 0: return 1 if (p > 0 or d > 0) else 0
    return (d > p * p) - (d < p * p)
def cmp_surd(x, y):                         # x = (p, d) meaning p + sqrt(d); sign(x - y)
    (p, d), (q, e) = x, y
    c = p - q                               # sign of c + sqrt(d) - sqrt(e)
    if c == 0: return (d > e) - (d < e)
    if c > 0:                               # c + sqrt d >= sqrt e ?  <=> c^2 + d - e + 2c sqrt d ? 0
        return sgn_rat_plus_sqrt((c * c + d - e) / (2 * c), d)
    return -cmp_surd(y, x)

def exact_vbloch(rays, A, s, kinds=('ray', 'normal')):
    best = None
    for tag, lab, r, D, S in triples(rays, A, s, K(1), kinds):
        assert D >= 0 and S > 0
        v = (1 - 3 * r / S, D * F(9, 4) / (S * S))        # v = p + sqrt(d)
        if best is None or cmp_surd(v, best[0]) > 0: best = (v, tag, lab)
    return best

def hesse_rays():
    w = K(F(-1, 2), F(1, 2)); o = K(1); z = K(0)
    base = [[z, o, -o], [z, o, -w], [z, o, -(w * w)]]
    return [[b[(i - k) % 3] for i in I3] for k in I3 for b in base]

def partA():
    rays = hesse_rays(); n = 9
    P = [unitproj(v) for v in rays]; Id = ident(K(1))
    S = P[0]
    for p in P[1:]: S = madd(S, p)
    assert all(S[i][j].a == (3 if i == j else 0) and S[i][j].b == 0 for i in I3 for j in I3)   # sum P/3 = I
    assert all(trp(P[i], P[j]) == F(1, 4) for i in range(n) for j in range(n) if i != j)       # SIC
    iso = [mscale(madd(Id, p, -1), K(F(1, 2))) for p in P]
    s = [F(1)] * n
    v, tag, lab = exact_vbloch(rays, iso, s, ('ray',))
    assert v == (F(3, 8), F(6, 64)), v                       # (3+sqrt6)/8
    print('A1 exact: Hesse isotropic, kernel rays only: max_i v = (3+sqrt 6)/8 ~ 0.681186 at', tag, lab)
    v, tag, lab = exact_vbloch(rays, iso, s, ('normal',))
    assert v == (F(1, 4), F(3, 16)), v                       # (1+sqrt3)/4
    v2, tag2, lab2 = exact_vbloch(rays, iso, s)
    assert v2 == v
    print('A2 exact: Hesse isotropic, rays + pair normals: v_Bloch = (1+sqrt 3)/4 ~ 0.683013 at', tag2, lab2)
    assert cmp_surd(v, (F(3, 4), F(0))) < 0
    print('A3 exact: both are < 3/4.  Claim "max_i Psi(psi_i) reaches exactly 3/4" is FALSE for orthogonal pairs.')
    # the non-orthogonal relaxation: every other ray has squared norm 3/4 in psi_i^perp
    for i in range(n):
        Pi = madd(Id, P[i], -1)
        assert all(trp(Pi, P[j]) == F(3, 4) for j in range(n) if j != i)
    print('A4 exact: tr((I-P_i)P_j) = 3/4; dropping x_perp orthogonality gives 1 - 2*(1/8) = 3/4 (not a valid basis).')
    # covariant anisotropic costs: A_i = s[ e |a_i><a_i| + (1-e) |b_i><b_i| ], a = missing coordinate axis,
    # b = in-plane orthogonal vector.  e = 1/2 is isotropic.
    w = K(F(-1, 2), F(1, 2)); o = K(1); z = K(0)
    bb = [[z, o, o], [z, o, w], [z, o, w * w]]
    brays = [[b[(i - k) % 3] for i in I3] for k in I3 for b in bb]
    axes = [[o if i == k else z for i in I3] for k in I3 for _ in I3]
    out = {}
    for e in (F(0), F(1, 10), F(1, 4), F(2, 5), F(1, 2), F(3, 5), F(3, 4), F(9, 10), F(1)):
        A = [madd(mscale(unitproj(axes[i]), K(e)), mscale(unitproj(brays[i]), K(1 - e))) for i in range(n)]
        for i in range(n):
            X = mmul(A[i], P[i]); assert all(X[r][c].a == 0 and X[r][c].b == 0 for r in I3 for c in I3)
            assert tr(A[i]) == 1
        (p, d), tag, lab = exact_vbloch(rays, A, s)
        (pr, dr), _, _ = exact_vbloch(rays, A, s, ('ray',))
        out[e] = (p, d)
        print('A5 exact: Hesse covariant anisotropic e=%s: v_Bloch = %s + sqrt(%s) ~ %.6f at %s %s ; rays only %s + sqrt(%s) ~ %.6f'
              % (e, p, d, float(p) + float(d) ** .5, tag, lab, pr, dr, float(pr) + float(dr) ** .5))
    # unequal traces on isotropic Hesse (not normalised: v_Bloch is scale invariant)
    s2 = [F(k) for k in (1, 2, 3, 1, 2, 3, 1, 2, 3)]
    A = [mscale(iso[i], K(s2[i])) for i in range(n)]
    (p, d), tag, lab = exact_vbloch(rays, A, s2)
    print('A6 exact: Hesse isotropic, traces (1,2,3)x3: v_Bloch = %s + sqrt(%s) ~ %.6f at %s %s' % (p, d, float(p) + float(d) ** .5, tag, lab))
    return out

def partB():
    flux = [F(k, 100) for k in (48, 35, 63)]; eig = [F(k, 100) for k in (48, 50, 49)]; small = F(63, 100)
    s3 = R(3).sqrt(); wk = [C(1), C(F(-1, 2), s3 * F(1, 2)), C(F(-1, 2), -(s3 * F(1, 2)))]
    rays = []; A = []; c = []
    for g in range(3):
        d = [F(0)] * 3
        d[(g + 1) % 3] = flux[(g + 1) % 3]; d[(g + 2) % 3] = 1 - flux[(g + 2) % 3]
        t = sum(d); a, b = d[(g + 1) % 3] / t, d[(g + 2) % 3] / t
        ra, rb = R(a).sqrt(), R(b).sqrt()
        for k in range(3):
            p = [C(0)] * 3; q = [C(0)] * 3; ax = [C(0)] * 3
            p[(g + 1) % 3] = C(ra); p[(g + 2) % 3] = wk[k] * C(rb)
            q[(g + 1) % 3] = C(rb); q[(g + 2) % 3] = -(wk[k] * C(ra))
            ax[g] = C(1)
            rays.append(p); c.append(t / 3)
            A.append(madd(mscale(outer(ax), C(1 - eig[g])), mscale(outer(q), C(eig[g]))))
    s = [(3 - small * c[0]) / (3 - c[0])] * 9; s[0] = small
    assert sum(ci * si for ci, si in zip(c, s)) == 3
    A = [mscale(A[i], C(s[i])) for i in range(9)]
    # tightness enclosure
    Fm = None
    for ci, p in zip(c, rays):
        X = mscale(outer(p), C(ci)); Fm = X if Fm is None else madd(Fm, X)
    for i in I3:
        for j in I3:
            tgt = 1 if i == j else 0
            assert Fm[i][j].re.lo <= tgt <= Fm[i][j].re.hi and Fm[i][j].im.lo <= 0 <= Fm[i][j].im.hi
            assert Fm[i][j].re.hi - Fm[i][j].re.lo < F(1, 10 ** 30)
    res = {}
    for kinds in (('ray',), ('ray', 'normal')):
        lo = hi = None; arg = None
        for tag, lab, r, D, S in triples(rays, A, s, C(1), kinds):
            v = 1 - (r - D.sqrt() * F(1, 2)) * (3 / S)
            if lo is None or v.lo > lo: lo = v.lo; arg = (tag, lab)
            if hi is None or v.hi > hi: hi = v.hi
        assert hi - lo < F(1, 10 ** 12)
        res[kinds] = (lo, hi)
        print('B  interval: m=63/100 tuple, directions %s: v_Bloch in [%.12f, %.12f] at %s' % ('+'.join(kinds), float(dn(lo)), float(up(hi)), arg))
    lo, hi = res[('ray', 'normal')]
    assert lo > F(799, 1000) and hi < F(4, 5)
    lo, hi = res[('ray',)]
    assert lo > F(761, 1000) and hi < F(762, 1000)
    print('B  interval: so 0.799 < v_Bloch < 0.8 (rays+normals) and 0.761 < v < 0.762 (rays only); passes 3/4 and 143/200.')
    return min(s)

def partC(m):
    # v_Bloch >= 1/(1+2m) with sum c s = 3, m = min trace  (proof in note; here: consistency on fixtures)
    assert cmp_surd((F(1, 4), F(3, 16)), (F(1, 3), F(0))) > 0          # Hesse, m = 1: bound 1/3
    assert F(799, 1000) > 1 / (1 + 2 * m)                             # shared tuple, m = 63/100: bound 50/113
    print('C  exact: elementary bound 1/(1+2m) consistent with fixtures (1/3 at Hesse, 50/113 at m=63/100).')

if __name__ == '__main__':
    partA(); m = partB(); partC(m)
    print('ALL CHECKS PASSED')
