"""EXACT moment-cancellation engine for the i.i.d. three-draw simulator class of ../qutrit-star-d2-band/wstar.py.
Zero dependencies (python3 -IS).  All arithmetic is in Gaussian integers with one rational scale per variable.

Class (degree D):  F(X,Y,Z) = h I + [T(X,Y,Z) - (T(X,Y,Z) + T(Y,Z,X) + T(Z,X,Y))/3]_0,
   T = sum_{monomial m, word W} c_{m,W} m(x_XY, x_XZ, x_YZ, Re t, Im t) W,   h = sum_m c_m (m(X,Y,Z)+m(Y,Z,X)+m(Z,X,Y))/3,
   t = <X,Y><Y,Z><Z,X>,  <a,b> = sum conj(a_i) b_i,  16 Hermitian words (wstar.py order).
Variable order = wstar.py: index mono*16 + word for T, then 16*nm + mono for h, then w (last).

Depolarisation requirement (main.tex Lemma star (ii)): for EVERY isotropic probability measure mu on rays (E P = I/3) and every X
   E_{Y,Z iid mu} F(X,Y,Z) = I/3 + w [P_X]_0.
Reduction used here (all exact):
 (a) F is U(3)-covariant and the requirement is U(3)-covariant, and the set of isotropic measures is U(3)-invariant,
     so it suffices to take X = e_1.
 (b) F(e_1,Y,Z) is a polynomial of degree <= 3 in P_Y and <= 3 in P_Z, hence E_{Y,Z} F = Q(M, M) with M = E[Y^{(x)3} (x) conj] the
     third moment tensor (lower moments are partial traces of M), Q bilinear.
 (c) The affine hull of the third moments of isotropic measures is the affine space A = {M : contraction of M down to degree 1 = I/3}
     (span of P^{(x)3} over rays is all of Herm(Sym^3), and Haar measure is an interior point).  In monomial coordinates
     m_{ab} = E[y^a conj(y)^b], |a| = |b| = 3, A is cut out by 9 linear equations; each has a private pivot coordinate
     (3e_a, e_b + 2e_a), so A = {pivots eliminated, 91 free coordinates u}.  A polynomial identity on the Hermitian real form of A
     is equivalent to the identity in the 91 independent complex coordinates (totally real subspace).
 So the requirement is EXACTLY: the polynomial Q(m(u), m(u)) in 91 complex variables u is identically the constant I/3 + w [E_11]_0.
 The coefficients of every monomial u_f u_g, u_f and 1 are linear in the rule coefficients: these are the rows built below.
 (Sufficiency of X = e_1 for all X, and the measure-mixing argument that the identity for X in the support implies it for all X,
  are spelled out in Result.md.)
"""
from fractions import Fraction as Fr
from itertools import product
import sys

BASE = 16                              # exponent digits: y0 y1 y2 | ybar0..2 | z0..2 | zbar0..2
def var(i): return {BASE**i: (1, 0)}
ONE = {0: (1, 0)}
def digits(k): return [(k // BASE**i) % BASE for i in range(12)]
def ckey(k):
    d = digits(k); d = d[3:6] + d[0:3] + d[9:12] + d[6:9]; return sum(e*BASE**i for i, e in enumerate(d))

def padd(p, q, s=(1, 0)):
    out = dict(p); sr, si = s
    for k, (r, i) in q.items():
        a, b = out.get(k, (0, 0)); a += sr*r - si*i; b += sr*i + si*r
        if a or b: out[k] = (a, b)
        else: out.pop(k, None)
    return out
def pscale(p, s):
    sr, si = s; out = {}
    for k, (r, i) in p.items():
        a, b = sr*r - si*i, sr*i + si*r
        if a or b: out[k] = (a, b)
    return out
def pmul(p, q):
    out = {}
    for ka, (ar, ai) in p.items():
        for kb, (br, bi) in q.items():
            k = ka + kb; a, b = out.get(k, (0, 0)); out[k] = (a + ar*br - ai*bi, b + ar*bi + ai*br)
    return {k: v for k, v in out.items() if v[0] or v[1]}
def pconj(p): return {ckey(k): (r, -i) for k, (r, i) in p.items()}

# matrices: list of 9 polys, row-major
def mzero(): return [{} for _ in range(9)]
def madd(A, B, s=(1, 0)): return [padd(a, b, s) for a, b in zip(A, B)]
def mscale(A, s): return [pscale(a, s) for a in A]
def mmul(A, B): return [padd_many([pmul(A[3*i + k], B[3*k + j]) for k in range(3)]) for i in range(3) for j in range(3)]
def padd_many(ps):
    out = {}
    for p in ps: out = padd(out, p)
    return out
def mdag(A): return [pconj(A[3*j + i]) for i in range(3) for j in range(3)]
def mpoly(A, p): return [pmul(a, p) for a in A]
def mtrace(A): return padd_many([A[0], A[4], A[8]])
IDM = [ONE if i in (0, 4, 8) else {} for i in range(9)]
def mI(p): return [p if i in (0, 4, 8) else {} for i in range(9)]

X, Xb = [ONE, {}, {}], [ONE, {}, {}]
Y, Yb = [var(0), var(1), var(2)], [var(3), var(4), var(5)]
Z, Zb = [var(6), var(7), var(8)], [var(9), var(10), var(11)]
VEC = {'X': (X, Xb), 'Y': (Y, Yb), 'Z': (Z, Zb)}
def proj(n): V, Vb = VEC[n]; return [pmul(V[a], Vb[b]) for a in range(3) for b in range(3)]
def ip(a, b): (_, Ab), (B, _) = VEC[a], VEC[b]; return padd_many([pmul(Ab[i], B[i]) for i in range(3)])

def monos(D, nv=5): return [e for e in product(range(D + 1), repeat=nv) if sum(e) <= D]

def scalars(A, B, C):
    """[x_AB, x_AC, x_BC, 2 Re t, 2 Im t] for the ordered triple (A,B,C), t = <A,B><B,C><C,A>  (wstar.py gens())"""
    gab, gbc, gca = ip(A, B), ip(B, C), ip(C, A)
    t = pmul(pmul(gab, gbc), gca); tb = pconj(t)
    sq = lambda g: pmul(g, pconj(g))
    return [sq(gab), sq(gca), sq(gbc), padd(t, tb), pscale(padd(t, tb, (-1, 0)), (0, -1))]
def words(A, B, C):
    PA, PB, PC = proj(A), proj(B), proj(C)
    H = lambda M: madd(M, mdag(M)); iA = lambda M: mscale(madd(M, mdag(M), (-1, 0)), (0, 1))
    AB, AC, BC = mmul(PA, PB), mmul(PA, PC), mmul(PB, PC)
    ABC, BAC, ACB = mmul(AB, PC), mmul(mmul(PB, PA), PC), mmul(AC, PB)
    return [IDM, PA, PB, PC, H(AB), iA(AB), H(AC), iA(AC), H(BC), iA(BC), H(ABC), iA(ABC), H(BAC), iA(BAC), H(ACB), iA(ACB)]
def monopoly(S, e):
    p = ONE
    for k in range(5):
        for _ in range(e[k]): p = pmul(p, S[k])
    return p

def generators(D):
    """list of (G, scale) with F_k(e1,Y,Z) = scale * G, G a 3x3 matrix of Gaussian-integer polynomials; length K = 17*nm"""
    MON = monos(D); sh = [('X', 'Y', 'Z'), ('Y', 'Z', 'X'), ('Z', 'X', 'Y')]
    S = [scalars(*s) for s in sh]; W = [words(*s) for s in sh]
    M = [[monopoly(S[c], e) for e in MON] for c in range(3)]
    out = []
    for i, e in enumerate(MON):
        sc = Fr(1, 27*2**(e[3] + e[4]))
        for j in range(16):
            a, b, c = (mpoly(W[q][j], M[q][i]) for q in range(3))
            B6 = madd(madd(mscale(a, (6, 0)), b, (-3, 0)), c, (-3, 0))
            G = madd(mscale(B6, (3, 0)), mI(mtrace(B6)), (-1, 0))
            out.append((G, sc))
    for i, e in enumerate(MON):
        out.append((mI(padd_many([M[0][i], M[1][i], M[2][i]])), Fr(1, 3*2**(e[3] + e[4]))))
    return MON, out

# ---- moments: coordinates m_(a,b), |a| = |b| = 3, a, b exponent vectors in N^3
DEG3 = [e for e in product(range(4), repeat=3) if sum(e) == 3]
COORD = [(a, b) for a in DEG3 for b in DEG3]
E = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
def vadd(*vs): return tuple(map(sum, zip(*vs)))
ROW = {}                                     # (a,b) -> {coord: multiplicity} : E[y_a conj(y_b)] = sum mult * m_coord
for a, b in product(range(3), repeat=2):
    r = {}
    for i, j in product(range(3), repeat=2):
        c = (vadd(E[a], E[i], E[j]), vadd(E[b], E[i], E[j])); r[c] = r.get(c, 0) + 1
    ROW[(a, b)] = r
PIVOT = {(vadd(E[a], E[a], E[a]), vadd(E[b], E[a], E[a])): (a, b) for a, b in product(range(3), repeat=2)}
for c, (a, b) in PIVOT.items():
    assert ROW[(a, b)][c] == 1 and all(c not in ROW[ab] for ab in ROW if ab != (a, b))
FREE = [c for c in COORD if c not in PIVOT]; FID = {c: i for i, c in enumerate(FREE)}; NFREE = len(FREE)
assert NFREE == 91
def coord_form(c):
    """3 * m_c as affine form {-1: const, f: coef} on A"""
    if c in FID: return {FID[c]: 3}
    a, b = PIVOT[c]; out = {-1: 1} if a == b else {}
    for c2, mu in ROW[(a, b)].items():
        if c2 != c: out[FID[c2]] = out.get(FID[c2], 0) - 3*mu
    return out
_AFF = {}
def aff(al, be):
    """3 * E[y^al conj(y)^be] as affine form on A (homogenised to degree 3 with (sum |y_i|^2)^(3-k))"""
    key = (al, be)
    if key in _AFF: return _AFF[key]
    k = sum(al); assert sum(be) == k and k <= 3, key
    out = {}
    for ext in product(range(3), repeat=3 - k):
        c = (vadd(al, *[E[i] for i in ext]), vadd(be, *[E[i] for i in ext])) if ext else (al, be)
        for f, v in coord_form(c).items(): out[f] = out.get(f, 0) + v
    out = {f: v for f, v in out.items() if v}; _AFF[key] = out; return out

def expect(G):
    """9 * E_{Y,Z iid} of the matrix polynomial G, as {(qkey, entry): Gaussian int}; qkey = () | (f,) | (f, g) f <= g"""
    out = {}
    for ent, p in enumerate(G):
        for k, (r, i) in p.items():
            d = digits(k); AY, AZ = aff(tuple(d[0:3]), tuple(d[3:6])), aff(tuple(d[6:9]), tuple(d[9:12]))
            for f, u in AY.items():
                for g, v in AZ.items():
                    q = tuple(sorted(x for x in (f, g) if x >= 0)); kk = (q, ent)
                    a, b = out.get(kk, (0, 0)); out[kk] = (a + u*v*r, b + u*v*i)
    return {k: v for k, v in out.items() if v[0] or v[1]}

def build(D, verbose=True):
    """returns MON, list of per-variable condition dicts {(qkey, entry): (Fraction re, Fraction im)} (rule variables then w)"""
    MON, gens = generators(D)
    cols = []
    for n, (G, sc) in enumerate(gens):
        ex = expect(G); s = sc/9
        cols.append({k: (s*r, s*i) for k, (r, i) in ex.items()})
        if verbose and n % 50 == 0: print('  variable %d / %d: %d nonzero condition coefficients' % (n, len(gens), len(ex)), file=sys.stderr, flush=True)
    wcol = {((), e): (Fr(-1) + Fr(1, 3) if e == 0 else Fr(1, 3), Fr(0)) for e in (0, 4, 8)}    # -w [E11]_0
    cols.append(wcol)
    return MON, cols
TARGET = {((), e): (Fr(1, 3), Fr(0)) for e in (0, 4, 8)}

def residual(cols, x):
    """exact: sum_k x_k col_k - TARGET as dict of nonzero (key -> (re, im))"""
    acc = {}
    for xk, col in zip(x, cols):
        if not xk: continue
        for key, (r, i) in col.items():
            a, b = acc.get(key, (0, 0)); acc[key] = (a + xk*r, b + xk*i)
    for key, (r, i) in TARGET.items():
        a, b = acc.get(key, (0, 0)); acc[key] = (a - r, b - i)
    return {k: v for k, v in acc.items() if v[0] or v[1]}
