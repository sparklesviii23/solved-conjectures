"""Independent re-check of the flagged-Hesse threshold certificate.

Standard library only.  Usage:
    python3 -ISB independent_check_flagged.py <path to try/verify_threshold.py> [--mutate]

The script reads the dual matrices (DATA) from the archived verifier by
parsing its source text; it does not import or execute that file.

Exact parts (Fractions, exact arithmetic in Q(sqrt3)[i]):
  E1  Gram data of the rays h0,h1,h3 (det 3/8, characteristic polynomial).
  E2  The 216 affine label maps are realized by unitaries; stabilizer facts.
  E3  The 715 four-column label multisets form 15 classes with the
      certificate keys; orbit sizes.
  E4  The 14 non-active dual certificates hold exactly (no rounding
      allowance): Y_Q + (t - b) I - P_i > 0 by exact leading minors in
      Q(sqrt3), flag inequality against a rational upper bound for d.
  E5  Rational enclosures of d < m < h, u, t_4 and of the active score.
  E6  Resultant of g(x) = 8x^6-24x^4+18x^2-3 and q(x,v) computed as a
      polynomial in v and compared coefficientwise with 3^11*poly*other.
  E7  poly irreducible over F_7 (Ben-Or test) and primitive; hence
      irreducible over Q.  Sturm count of real roots of poly.
  E8  Isolating interval and digits of t_4.
Floating-point sanity checks (labelled FLOAT):
  F1  |R_ij|^2 = 1/3, seed basis unitary, moments, Clifford-and-sign twirl
      reproduces D_{t4}(E); active-class majorant inequality.
"""
import ast
import sys
import cmath
import math
from fractions import Fraction as Q
from itertools import product, permutations, combinations_with_replacement
from collections import Counter

PATH = sys.argv[1]
MUTATE = '--mutate' in sys.argv

src = open(PATH).read()
line = next(l for l in src.splitlines() if l.startswith('DATA='))
DATA = ast.literal_eval(line[len('DATA='):])
POLY = [1326634929, -1571541750, 13239855, 342101772, -456705, -14959926, -384191]
OTHER = [5459403, 2542734, -1416555, -1243068, -324795, -35634, -1349]

# ---------------------------------------------------------------- Q(sqrt3)
# r = (p, q) means p + q*sqrt3 with p, q rational.
def radd(a, b): return (a[0] + b[0], a[1] + b[1])
def rsub(a, b): return (a[0] - b[0], a[1] - b[1])
def rmul(a, b): return (a[0] * b[0] + 3 * a[1] * b[1], a[0] * b[1] + a[1] * b[0])
def rsign(a):
    p, q = a
    if p >= 0 and q >= 0: return (p > 0 or q > 0) and 1 or 0
    if p <= 0 and q <= 0: return -1
    # opposite signs: compare p^2 with 3 q^2
    if p > 0: return 1 if p * p > 3 * q * q else (-1 if p * p < 3 * q * q else 0)
    return 1 if 3 * q * q > p * p else (-1 if 3 * q * q < p * p else 0)
R0, R1 = (Q(0), Q(0)), (Q(1), Q(0))
# complex numbers over Q(sqrt3): c = (re, im), re and im in Q(sqrt3)
def cadd(a, b): return (radd(a[0], b[0]), radd(a[1], b[1]))
def csub(a, b): return (rsub(a[0], b[0]), rsub(a[1], b[1]))
def cmul(a, b): return (rsub(rmul(a[0], b[0]), rmul(a[1], b[1])), radd(rmul(a[0], b[1]), rmul(a[1], b[0])))
def cconj(a): return (a[0], (-a[1][0], -a[1][1]))
def cnorm2(a): return radd(rmul(a[0], a[0]), rmul(a[1], a[1]))
C0, C1 = (R0, R0), (R1, R0)
def creal(x): return ((Q(x), Q(0)), R0)
OMEGA = ((Q(-1, 2), Q(0)), (Q(0), Q(1, 2)))   # -1/2 + i sqrt3/2
OM = [C1, OMEGA, cmul(OMEGA, OMEGA)]
assert cmul(OM[2], OMEGA) == C1

def matmul(A, B):
    return [[sum_c(cmul(A[i][k], B[k][j]) for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]
def sum_c(it):
    s = C0
    for x in it: s = cadd(s, x)
    return s
def matvec(A, v): return [sum_c(cmul(A[i][k], v[k]) for k in range(len(v))) for i in range(len(A))]
def ip(u, w): return sum_c(cmul(cconj(a), b) for a, b in zip(u, w))
def det3(M):
    a = cmul(M[0][0], csub(cmul(M[1][1], M[2][2]), cmul(M[1][2], M[2][1])))
    b = cmul(M[0][1], csub(cmul(M[1][0], M[2][2]), cmul(M[1][2], M[2][0])))
    c = cmul(M[0][2], csub(cmul(M[1][0], M[2][1]), cmul(M[1][1], M[2][0])))
    return cadd(csub(a, b), c)
def det2(M): return csub(cmul(M[0][0], M[1][1]), cmul(M[0][1], M[1][0]))
def isreal(c): return c[1] == R0

# ------------------------------------------------------------ Hesse rays
BASE = [0, 1, -1]
def kvec(i):
    x, z = i % 3, i // 3
    return [cmul(creal(BASE[(c - x) % 3]), OM[(z * (c - x)) % 3]) for c in range(3)]
K = [kvec(i) for i in range(9)]           # h_i = K[i]/sqrt2, ||K[i]||^2 = 2
def proj(i):                              # P_i = K K^*/2
    return [[cmul(cmul(K[i][r], cconj(K[i][s])), creal(Q(1, 2))) for s in range(3)] for r in range(3)]
P = [proj(i) for i in range(9)]
for i in range(9):
    assert ip(K[i], K[i]) == creal(2)
# Hilbert-Schmidt Gram (3I+J)/4: |<h_i,h_j>|^2 = 1/4 for i != j
for i in range(9):
    for j in range(9):
        if i != j: assert cnorm2(ip(K[i], K[j])) == (Q(1), Q(0))   # |<k,k>|^2 = 4*(1/4)
print('E1a nine Hesse rays: unit norm, pairwise squared overlaps 1/4 [exact]')

# E1: Gram of h0,h1,h3
T3 = [0, 1, 3]
G = [[cmul(ip(K[a], K[b]), creal(Q(1, 2))) for b in T3] for a in T3]
for a in range(3):
    assert G[a][a] == C1
    for b in range(3):
        if a != b: assert cnorm2(G[a][b]) == (Q(1, 4), Q(0))
dG = det3(G); assert dG == creal(Q(3, 8))
G2 = matmul(G, G)
assert all(G2[a][a] == creal(Q(3, 2)) for a in range(3))
# char poly y^3 - 3y^2 + c1 y - det; c1 = sum of 2x2 principal minors
c1 = sum_c(det2([[G[a][a], G[a][b]], [G[b][a], G[b][b]]]) for a, b in [(0, 1), (0, 2), (1, 2)])
assert c1 == creal(Q(9, 4))
print('E1b Gram(h0,h1,h3): unit diagonal, |offdiag|=1/2, det 3/8, diag(G^2)=3/2, charpoly 8y^3-24y^2+18y-3 [exact]')
# the 12 dependent and 72 independent triples
dep = 0
for tri in __import__('itertools').combinations(range(9), 3):
    Mt = [[K[tri[c]][r] for c in range(3)] for r in range(3)]
    if det3(Mt) == C0: dep += 1
assert dep == 12
print('E1c triples: 12 linearly dependent (affine lines of the label plane), 72 independent [exact]')

# ------------------------------------------------------------ E2 symmetry
def perm_of(U):
    """label permutation realized by U (up to scale), or None"""
    out = []
    for i in range(9):
        w = matvec(U, K[i])
        ww = ip(w, w)
        hit = [j for j in range(9) if cnorm2(ip(K[j], w)) == rmul(ww[0], (Q(2), Q(0)))]
        if len(hit) != 1: return None
        out.append(hit[0])
    return tuple(out) + (9,)
def cm(rows): return [[creal(x) if not isinstance(x, tuple) else x for x in r] for r in rows]
Xs = cm([[0, 0, 1], [1, 0, 0], [0, 1, 0]])            # e_c -> e_{c+1}
Zs = [[OM[0], C0, C0], [C0, OM[1], C0], [C0, C0, OM[2]]]
Fs = [[OM[(j * k) % 3] for k in range(3)] for j in range(3)]  # sqrt3 * Fourier
Ss = [[C1, C0, C0], [C0, C1, C0], [C0, C0, OMEGA]]   # diag(1,1,omega)
gens = {n: perm_of(U) for n, U in [('X', Xs), ('Z', Zs), ('F', Fs), ('S', Ss)]}
assert all(g is not None for g in gens.values())
def compose(a, b): return tuple(a[b[i]] for i in range(10))
group = {tuple(range(10))}
frontier = list(group)
while frontier:
    new = []
    for g in frontier:
        for s in gens.values():
            h = compose(s, g)
            if h not in group:
                group.add(h); new.append(h)
    frontier = new
maps = set()
for a, c, e, f in product(range(3), repeat=4):
    if (a * f - c * e) % 3 != 1: continue
    for j, k in product(range(3), repeat=2):
        maps.add(tuple([((a * x + c * z + j) % 3) + 3 * ((e * x + f * z + k) % 3)
                        for z, x in product(range(3), repeat=2)] + [9]))
assert len(maps) == 216 and group == maps
stab0 = [perm_of(U) for U in ([[OMEGA, C0, C0], [C0, C1, C0], [C0, C0, C1]],
                                cm([[1, 0, 0], [0, 0, 1], [0, 1, 0]]), Fs)]
assert all(p is not None and p[0] == 0 for p in stab0)
print('E2 unitary group <X,Z,F,diag(1,1,w)> acts on labels as the 216 affine maps of the verifier; '
      'diag(w,1,1), swap(1,2), Fourier fix label 0 [exact]')

# ------------------------------------------------------------ E3 classes
multisets = list(combinations_with_replacement(range(10), 4))
assert len(multisets) == 715
orbit_of = {}
for ms in multisets:
    orbit_of[ms] = min(tuple(sorted(g[j] for j in ms)) for g in group)
classes = Counter(orbit_of.values())
keys = {tuple(r[0]) for r in DATA}
assert set(classes) == keys and len(keys) == 15 and sum(classes.values()) == 715
print('E3 715 multisets -> 15 classes, keys equal certificate keys [exact]; orbit sizes:')
for k in sorted(classes): print('    ', list(k), classes[k])

# ------------------------------------------------------------ E5 enclosures
def horner(cf, x):
    v = 0
    for a in cf: v = v * x + a
    return v
def bisect(cf, lo, hi, n):
    lo, hi = Q(lo), Q(hi)
    assert horner(cf, lo) * horner(cf, hi) < 0
    for _ in range(n):
        mid = (lo + hi) / 2
        if horner(cf, mid) * horner(cf, lo) > 0: lo = mid
        else: hi = mid
    return lo, hi
CUB = [8, -24, 18, -3]          # in y = s^2
yd = bisect(CUB, '0.2', '0.3', 120)
ym = bisect(CUB, '0.8', '0.9', 120)
yh = bisect(CUB, '1.9', '2.0', 120)
def sqrt_enc(y):  # rational enclosure of sqrt on [y0,y1]
    lo = bisect([1, 0, -y[0]], 0, 2, 120)[0]
    hi = bisect([1, 0, -y[1]], 0, 2, 120)[1]
    return lo, hi
d, m, h = sqrt_enc(yd), sqrt_enc(ym), sqrt_enc(yh)
assert d[1] < m[0] and m[1] < h[0]
u = ((h[0] + m[0]) / (3 - d[0]), (h[1] + m[1]) / (3 - d[1]))
t4 = ((4 * u[0] ** 2 - 1) / 3, (4 * u[1] ** 2 - 1) / 3)
assert u[1] < 1 and m[0] * u[0] > d[1]
b = Q(-17, 25)
active = (3 * u[0] ** 2 + 3 * b + d[0] * (1 - u[1] ** 2), 3 * u[1] ** 2 + 3 * b + d[1] * (1 - u[0] ** 2))
print('E5 enclosures [exact rationals]: d in (%.15f,%.15f), u in (%.15f, %.15f)' % (d[0], d[1], u[0], u[1]))
print('    t4 width %.1e, active score A=3b+d+(3-d)u^2 in (%.15f, %.15f)' % (t4[1] - t4[0], active[0], active[1]))
assert Q('0.48368') < d[0] and d[1] < Q('0.48370')

# ------------------------------------------------------------ E4 duals
D = 10 ** 7
DHI = d[1]
worst = None
for pattern, _, nums in DATA:
    if pattern == [0, 1, 3, 9]: continue
    nums = list(nums)
    if MUTATE and pattern == [0, 1, 2, 3]:
        nums[0] -= 3000000           # weaken one diagonal entry of Y
    a, c, e, x, y, z, w, j, k, f, *ts = nums
    def cq(re, im=0): return ((Q(re, D), Q(0)), (Q(im, D), Q(0)))
    Y = [[cq(a), cq(x, y), cq(z, w)], [cq(x, -y), cq(c), cq(j, k)], [cq(z, -w), cq(j, -k), cq(e)]]
    cnt = Counter(pattern)
    total = Q(a + c + e + f, D)
    for (label, r), t in zip(cnt.items(), ts + [0]):
        t = Q(t, D)
        total += r * t
        sic = label != 9
        # flag block: Y_F + t >= b + d for SIC labels (use d < DHI), Y_F + t >= 0 for flag
        assert Q(f, D) + t >= ((b + DHI) if sic else 0), (pattern, label)
        shift = t - b if sic else t
        M = [[cadd(Y[r_][s_], creal(shift) if r_ == s_ else C0) for s_ in range(3)] for r_ in range(3)]
        if sic:
            M = [[csub(M[r_][s_], P[label][r_][s_]) for s_ in range(3)] for r_ in range(3)]
        m1, m2, m3 = M[0][0], det2([row[:2] for row in M[:2]]), det3(M)
        assert isreal(m1) and isreal(m2) and isreal(m3)
        assert rsign(m1[0]) > 0 and rsign(m2[0]) > 0 and rsign(m3[0]) > 0, (pattern, label)
    assert total < active[0], pattern
    gap = active[0] - total
    print('E4 class %-14s ceiling tr Y + sum r t = %s = %.10f ; gap to active score > %.6f [exact]'
          % (pattern, total, float(total), float(gap)))
    if worst is None or gap < worst[0]: worst = (gap, pattern)
print('E4 all 14 dual certificates exact (no rounding allowance); smallest gap %.6f at class %s' % (float(worst[0]), worst[1]))

# ------------------------------------------------------------ E6 resultant
def polymul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y_ in enumerate(b): r[i + j] += x * y_
    return r
def det_int(Mx):
    M = [row[:] for row in Mx]; n = len(M); sign = 1; prev = 1
    for kk in range(n - 1):
        if M[kk][kk] == 0:
            sw = next((r for r in range(kk + 1, n) if M[r][kk] != 0), None)
            if sw is None: return 0
            M[kk], M[sw] = M[sw], M[kk]; sign = -sign
        for i in range(kk + 1, n):
            for jj in range(kk + 1, n):
                M[i][jj] = (M[i][jj] * M[kk][kk] - M[i][kk] * M[kk][jj]) // prev
        prev = M[kk][kk]
    return sign * M[n - 1][n - 1]
gx = [8, 0, -24, 0, 18, 0, -3]   # descending
def qx(v):
    f3 = [5 + 3 * v, -(6 + 18 * v), 27 * v - 3, 0]  # descending cubic
    q = polymul(f3, f3); q[-1] -= 24
    return q
def sylvester(p1, p2):
    m_, n_ = len(p1) - 1, len(p2) - 1
    N = m_ + n_
    rows = []
    for i in range(n_): rows.append([0] * i + p1 + [0] * (N - m_ - 1 - i))
    for i in range(m_): rows.append([0] * i + p2 + [0] * (N - n_ - 1 - i))
    return rows
pts = list(range(-10, 11))
vals = [det_int(sylvester(gx, qx(v))) for v in pts]
# Lagrange interpolation on first 13 points, then check all 21
def interp(xs, ys):
    n = len(xs); coeffs = [Q(0)] * n
    for i in range(n):
        basis = [Q(1)]; den = Q(1)
        for jj in range(n):
            if jj == i: continue
            basis = polymul(basis, [Q(1), Q(-xs[jj])]); den *= xs[i] - xs[jj]
        for kk in range(n): coeffs[kk] += ys[i] * basis[kk] / den
    return coeffs   # descending
RES = interp(pts[:13], vals[:13])
assert all(horner(RES, v) == val for v, val in zip(pts, vals))
target = [3 ** 11 * c for c in polymul(POLY, OTHER)]
assert [Q(c) for c in target] == RES
print('E6 Res_x(g,q) = 3^11 * poly(v) * other(v) as polynomials (degree 12, checked at 21 points) [exact]')

# ------------------------------------------------------------ E7 irreducibility
from math import gcd
cont = 0
for c in POLY: cont = gcd(cont, c)
assert cont == 1
pmod = 7
def ptrim(a):
    while len(a) > 1 and a[0] % pmod == 0: a = a[1:]
    return [x % pmod for x in a]
def pmulmod(a, b, mod):
    return pdivmod(polymul(a, b), mod)[1]
def pdivmod(a, b):
    a = ptrim(list(a)); b = ptrim(list(b))
    inv = pow(b[0], pmod - 2, pmod)
    qt = []
    while len(a) >= len(b) and any(a):
        coef = a[0] * inv % pmod
        qt.append(coef)
        for i in range(len(b)): a[i] = (a[i] - coef * b[i]) % pmod
        a = a[1:]
        if not a: a = [0]
    return qt, ptrim(a) if a else [0]
def pgcd(a, b):
    a, b = ptrim(a), ptrim(b)
    while any(b):
        a, b = b, pdivmod(a, b)[1]
    return a
def ppow_x(e, mod):  # x^e mod (mod)
    result = [1]; base = [1, 0]
    while e:
        if e & 1: result = pmulmod(result, base, mod)
        base = pmulmod(base, base, mod); e >>= 1
    return result
fm = ptrim(POLY); assert len(fm) == 7 and fm[0] != 0
for kdeg in (1, 2, 3):
    xp = ppow_x(pmod ** kdeg, fm)
    diff = [0] * max(len(xp), 2)
    xp = [0] * (len(diff) - len(xp)) + xp
    diff = [(xp[i] - (1 if i == len(xp) - 2 else 0)) % pmod for i in range(len(xp))]
    g_ = pgcd(fm, diff)
    assert len(g_) == 1 and g_[0] != 0, kdeg
print('E7 poly primitive, leading coefficient %d mod 7, gcd(poly, x^(7^k)-x)=1 for k=1,2,3: irreducible over F_7, hence over Q [exact]' % fm[0])
# Sturm sequence: number of real roots
def pderiv(a): n = len(a) - 1; return [a[i] * (n - i) for i in range(n)]
def prem(a, b):
    a = [Q(x) for x in a]; b = [Q(x) for x in b]
    while len(a) >= len(b):
        coef = a[0] / b[0]
        for i in range(len(b)): a[i] -= coef * b[i]
        a = a[1:]
        while a and a[0] == 0: a = a[1:]
        if not a: return [Q(0)]
    return a
seq = [[Q(c) for c in POLY], [Q(c) for c in pderiv(POLY)]]
while True:
    r = prem(seq[-2], seq[-1])
    if r == [Q(0)] or not any(r): break
    seq.append([-x for x in r])
def sgnchanges(x):
    s = [horner(p, x) for p in seq]; s = [v for v in s if v != 0]
    return sum(1 for i in range(len(s) - 1) if (s[i] > 0) != (s[i + 1] > 0))
def sgn_inf(p, pos):
    lead = p[0]; deg = len(p) - 1
    return (1 if lead > 0 else -1) * (1 if pos or deg % 2 == 0 else -1)
def changes_inf(pos):
    s = [sgn_inf(p, pos) for p in seq]
    return sum(1 for i in range(len(s) - 1) if s[i] != s[i + 1])
nreal = changes_inf(False) - changes_inf(True)
npos = sgnchanges(Q(0)) - changes_inf(True)
nint = sgnchanges(Q('0.78233002283305')) - sgnchanges(Q('0.78233002283306'))
assert nint == 1
nabove = sgnchanges(Q('0.78233002283306')) - changes_inf(True)
assert nabove == 0
print('E7 Sturm: poly has %d real roots, %d of them positive; exactly 1 root in (0.78233002283305, 0.78233002283306) and none above it, so t4 is the largest real root [exact]' % (nreal, npos))

# ------------------------------------------------------------ E8 isolating interval
lo, hi = Q('0.78233002283305'), Q('0.78233002283306')
assert horner(POLY, lo) < 0 < horner(POLY, hi)
assert lo < t4[0] and t4[1] < hi
oth_lo = sum(c * (t4[0] if c >= 0 else t4[1]) ** (6 - i) for i, c in enumerate(OTHER))
assert oth_lo > 0
r_lo, r_hi = bisect(POLY, lo, hi, 90)
assert t4[0] < r_hi and r_lo < t4[1]
dig = str(r_lo.numerator * 10 ** 25 // r_lo.denominator)
print('E8 t4 = (4u^2-1)/3 lies in (0.78233002283305, 0.78233002283306); other(t4) > 0; '
      'root of poly there = 0.%s... (25 digits, truncated) [exact bisection]' % dig.zfill(25))

# ------------------------------------------------------------ F1 float checks
def flt(c): return complex(float(c[0][0]) + float(c[0][1]) * math.sqrt(3), float(c[1][0]) + float(c[1][1]) * math.sqrt(3))
Hk = [[flt(K[i][r]) / math.sqrt(2) for r in range(3)] for i in range(9)]
s_vals = [math.sqrt(float((y[0] + y[1]) / 2)) for y in (yh, ym, yd)]   # h, m, d
hf, mf, df = s_vals
uf = (hf + mf) / (3 - df); vf = (4 * uf * uf - 1) / 3
Gf = [[sum(Hk[a][r].conjugate() * Hk[bb][r] for r in range(3)) for bb in T3] for a in T3]
def cross(a_, b_): return [a_[1] * b_[2] - a_[2] * b_[1], a_[2] * b_[0] - a_[0] * b_[2], a_[0] * b_[1] - a_[1] * b_[0]]
Rcols = []
for s in s_vals:
    A = [[Gf[r][c] - (s * s if r == c else 0) for c in range(3)] for r in range(3)]
    vv = cross(A[0], A[1]); nrm = math.sqrt(sum(abs(t) ** 2 for t in vv)); vv = [t / nrm for t in vv]
    Rcols.append(vv)
Rm = [[Rcols[c][r] for c in range(3)] for r in range(3)]       # R[i][k]
err_R = max(abs(abs(Rm[i][k]) ** 2 - 1 / 3) for i in range(3) for k in range(3))
Hm = [[Hk[T3[c]][r] for c in range(3)] for r in range(3)]      # columns h0,h1,h3
Lm = [[sum(Hm[r][c] * Rm[c][k] for c in range(3)) / s_vals[k] for k in range(3)] for r in range(3)]
err_L = max(abs(sum(Lm[r][a].conjugate() * Lm[r][bb] for r in range(3)) - (1 if a == bb else 0)) for a in range(3) for bb in range(3))
# seed unitary (4x4): qutrit block L diag(1,1,u) R^*, flag row sqrt(1-u^2) e3^* R^*, last column
sq = math.sqrt(1 - uf * uf)
Mid = [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, uf, -sq], [0, 0, sq, uf]]
Lb = [[Lm[r][c] if r < 3 and c < 3 else (1 if r == c == 3 else 0) for c in range(4)] for r in range(4)]
Rb = [[Rm[c][r].conjugate() if r < 3 and c < 3 else (1 if r == c == 3 else 0) for c in range(4)] for r in range(4)]  # R^* (+) 1
def mm(A, B): return [[sum(A[i][k_] * B[k_][j_] for k_ in range(len(B))) for j_ in range(len(B[0]))] for i in range(len(A))]
Useed = mm(mm(Lb, Mid), Rb)
err_U = max(abs(sum(Useed[r][a].conjugate() * Useed[r][bb] for r in range(4)) - (1 if a == bb else 0)) for a in range(4) for bb in range(4))
cols = [[Useed[r][c] for r in range(4)] for c in range(4)]
labels = [0, 1, 3, 9]
ovl = [abs(sum(Hk[labels[c]][r].conjugate() * cols[c][r] for r in range(3))) for c in range(3)]
flagw = sum(abs(cols[c][3]) ** 2 for c in range(3))
# twirl: unitaries for the 216 label maps (float), both flag signs
def tofl(U): return [[flt(x) for x in row] for row in U]
gensf = {'X': tofl(Xs), 'Z': tofl(Zs), 'F': [[x / math.sqrt(3) for x in row] for row in tofl(Fs)], 'S': tofl(Ss)}
def perm_f(U):
    out = []
    for i in range(9):
        w = [sum(U[r][c] * Hk[i][c] for c in range(3)) for r in range(3)]
        out.append(max(range(9), key=lambda j: abs(sum(Hk[j][r].conjugate() * w[r] for r in range(3)))))
    return tuple(out) + (9,)
I3 = [[1 if r == c else 0 for c in range(3)] for r in range(3)]
elems = {perm_f(I3): I3}
front = [I3]
while front:
    nxt = []
    for Um in front:
        for Gm in gensf.values():
            Vm = mm(Gm, Um); key = perm_f(Vm)
            if key not in elems: elems[key] = Vm; nxt.append(Vm)
    front = nxt
assert len(elems) == 216 and set(elems) == group
Nacc = [[[0j] * 4 for _ in range(4)] for _ in range(10)]
for key, Um in elems.items():
    for sgn in (1, -1):
        V4 = [[Um[r][c] if r < 3 and c < 3 else (sgn if r == c == 3 else 0) for c in range(4)] for r in range(4)]
        for c in range(4):
            xv = [sum(V4[r][k_] * cols[c][k_] for k_ in range(4)) for r in range(4)]
            lab = key[labels[c]]
            for r in range(4):
                for s_ in range(4): Nacc[lab][r][s_] += xv[r] * xv[s_].conjugate() / 432
err_tw = 0.0
for a in range(10):
    for r in range(4):
        for s_ in range(4):
            if a < 9:
                Ea = (Hk[a][r] * Hk[a][s_].conjugate() / 3) if (r < 3 and s_ < 3) else 0
                tre = 1 / 3
            else:
                Ea = 1 if r == s_ == 3 else 0
                tre = 1
            tgt = vf * Ea + (1 - vf) * tre * (1 if r == s_ else 0) / 4
            err_tw = max(err_tw, abs(Nacc[a][r][s_] - tgt))
# active majorant: diag(hu,mu,d) - L^* P_i L >= 0 for i in {0,1,3}
mineig = []
for i in T3:
    Lh = [sum(Lm[r][k_].conjugate() * Hk[i][r] for r in range(3)) for k_ in range(3)]
    Dg = [hf * uf, mf * uf, df]
    quad = sum(abs(Lh[k_]) ** 2 / Dg[k_] for k_ in range(3))
    mineig.append(quad)
print('F1 [FLOAT] max||R_ij|^2-1/3|=%.1e, L unitary err %.1e, seed unitary err %.1e' % (err_R, err_L, err_U))
print('F1 [FLOAT] overlaps %s (u=%.15f), SIC flag weight %.15f (1-u^2=%.15f)' % (['%.15f' % o for o in ovl], uf, flagw, 1 - uf * uf))
print('F1 [FLOAT] twirl over 216 x 2 symmetries reproduces D_t4(E): max entry error %.1e; t4=%.15f' % (err_tw, vf))
print('F1 [FLOAT] rank-one test x^*Diag^{-1}x for i=0,1,3: %s (equality 1 expected)' % ['%.15f' % q_ for q_ in mineig])
assert err_R < 1e-12 and err_L < 1e-12 and err_U < 1e-12 and err_tw < 1e-12
assert all(abs(o - uf) < 1e-12 for o in ovl) and abs(flagw - (1 - uf * uf)) < 1e-12
assert all(abs(q_ - 1) < 1e-12 for q_ in mineig)
print('ALL CHECKS PASSED')
