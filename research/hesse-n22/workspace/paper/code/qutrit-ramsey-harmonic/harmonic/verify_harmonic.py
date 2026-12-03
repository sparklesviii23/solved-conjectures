"""Exact checks for Harmonic-orthogonality.md. Standard library only: python3 -IS verify_harmonic.py"""
from fractions import Fraction as F
from math import comb, factorial
from itertools import product

# ---------- polynomials in one variable x (lists of Fractions, low degree first) ----------
def padd(p, q):
    n = max(len(p), len(q)); return [(p[i] if i < len(p) else 0)+(q[i] if i < len(q) else 0) for i in range(n)]
def pmul(p, q):
    r = [F(0)]*(len(p)+len(q)-1)
    for i, a in enumerate(p):
        for j, b in enumerate(q): r[i+j] += a*b
    return r
def ppow(p, n):
    r = [F(1)]
    for _ in range(n): r = pmul(r, p)
    return r
def pscale(p, c): return [c*a for a in p]
def peval(p, x): return sum(a*x**i for i, a in enumerate(p))
def trim(p):
    p = list(p)
    while len(p) > 1 and p[-1] == 0: p.pop()
    return p

def jacobi10(k):
    """p_k(x) = P_k^{(1,0)}(2x-1) = sum_s C(k+1,k-s) C(k,s) (x-1)^s x^(k-s)."""
    r = [F(0)]
    for s in range(k+1):
        r = padd(r, pscale(pmul(ppow([F(-1), F(1)], s), ppow([F(0), F(1)], k-s)), comb(k+1, k-s)*comb(k, s)))
    return trim(r)

KMAX = 12
P = [jacobi10(k) for k in range(KMAX+1)]
lam = [F((-1)**k, k+1) for k in range(KMAX+1)]

# 1. end values, orthogonality for the CP^2 overlap law x ~ density 2(1-x) on [0,1], norms 1/(k+1)
def integ_w(p):   # int_0^1 p(x) 2(1-x) dx
    return sum(a*(F(2, i+1)-F(2, i+2)) for i, a in enumerate(p))
for k in range(KMAX+1):
    assert peval(P[k], F(1)) == k+1 and peval(P[k], F(0)) == (-1)**k
    assert lam[k] == peval(P[k], F(0))/peval(P[k], F(1))
    for j in range(KMAX+1):
        assert integ_w(pmul(P[j], P[k])) == (F(1, k+1) if j == k else 0)
# dimension of H_k on CP^2 is (k+1)^3; normalised zonal Z_k = p_k/(k+1) has int Z_k^2 = 1/(k+1)^3 (reproducing property)
for k in range(KMAX+1):
    assert integ_w(pmul(P[k], P[k]))/(k+1)**2 == F(1, (k+1)**3)

# 2. Funk identity: for w uniformly distributed on the CP^1 orthogonal to u, |<w,e>|^2 = (1-x) y with y uniform on [0,1],
#    x=|<u,e>|^2.  Check int_0^1 p_k((1-x) y) dy = lambda_k p_k(x) as polynomials in x.
for k in range(KMAX+1):
    lhs = [F(0)]
    for i, a in enumerate(P[k]):          # int_0^1 ((1-x)y)^i dy = (1-x)^i/(i+1)
        lhs = padd(lhs, pscale(ppow([F(1), F(-1)], i), a/(i+1)))
    assert trim(lhs) == trim(pscale(P[k], lam[k])), k
print('lambda_k (k=0..%d):' % KMAX, ' '.join(str(x) for x in lam))
# spectrum bounds valid for all k: |lambda_k| = 1/(k+1); minimum -1/2 at k=1; max over k>=1 is 1/3 at k=2
assert min(lam[1:]) == F(-1, 2) and max(lam[1:]) == F(1, 3)
# basis-sum operator S = I + 2T: eigenvalue 1+2 lambda_k, zero exactly on H_1
bs = [1+2*l for l in lam]
assert bs[0] == 3 and bs[1] == 0 and all(b > 0 for b in bs[2:])
print('1+2 lambda_k:', ' '.join(str(x) for x in bs[:8]))

# 3. zonal two- and three-point averages over orthonormal bases: (|<u_1,e>|^2,|<u_2,e>|^2,|<u_3,e>|^2) is uniform
#    on the simplex, E x1^a x2^b x3^c = 2 a! b! c!/(a+b+c+2)!
def dirichlet(a, b, c): return F(2*factorial(a)*factorial(b)*factorial(c), factorial(a+b+c+2))
def tri(pj, pk, pl):
    return sum(x*y*z*dirichlet(a, b, c) for a, x in enumerate(pj) for b, y in enumerate(pk) for c, z in enumerate(pl) if x and y and z)
for j in range(7):
    for k in range(7):
        assert tri(P[j], P[k], [F(1)]) == (lam[k]*F(1, k+1) if j == k else 0)   # pair formula on zonals
print('zonal triple coefficients E[p_j(x1) p_k(x2) p_l(x3)], j<=k<=l<=3:')
for j in range(4):
    for k in range(j, 4):
        for l in range(k, 4):
            v = tri(P[j], P[k], P[l])
            if v: print('  (%d,%d,%d): %s' % (j, k, l, v))
# degree-1 relation behind lambda_1=-1/2: p_1(x1)+p_1(x2)+p_1(x3) = 0 identically (p_1 = 3x-1)
assert P[1] == [F(-1), F(3)]

# 4. set constants
# independent sets of the orthogonality graph: Hoffman ratio bound -lmin/(1-lmin); open cap {x>1/2} of measure 1/4
hoff = -min(lam[1:])/(1-min(lam[1:])); assert hoff == F(1, 3)
cap = lambda r: (1-r)**2          # measure of {x >= r}
assert cap(F(1, 2)) == F(1, 4)
assert 1-cap(F(1, 3)) == F(5, 9)   # {x<1/3} contains no orthonormal basis
# bathtub: int over top cap of measure mu of x = mu - (2/3) mu^(3/2); with mu=1/n^2... check n=9 (mu=1/9, r=2/3)
r = F(2, 3); assert cap(r) == F(1, 9)
top = F(1)-r**2-F(2, 3)*(1-r**3)        # int_r^1 x 2(1-x) dx = (1-r^2) - (2/3)(1-r^3)
assert 9*top == F(7, 9) and (3*F(7, 9)-1)/2 == F(2, 3)
# Hesse isotropic at v=3/4: {phi>=0} = nine caps x_a >= 5/6, disjoint, total measure 1/4 < 5/9
assert 9*cap(F(5, 6)) == F(1, 4)
# disjointness: two rays with squared overlap 1/4; a unit vector cannot have squared overlap >= 5/6 with both:
# max over u of min(x_a,x_b) is (1+1/2)/2 = 3/4 < 5/6  (largest eigenvalue of P_a+P_b is 1+sqrt(1/4))
assert F(3, 4) < F(5, 6)
# set-measure route on Hesse: 4(1-v)^2 > 5/9 forces v < 1 - sqrt(5)/6 < 0.6274
assert 4*(1-F(6274, 10000))**2 < F(5, 9)

# 4b. basis frame (three labels) with isotropic costs: Haar hard-max threshold is exactly 5/12.
#     overlaps (r1,r2,r3) uniform on the simplex; P(max<=m) = (3m-1)^2 on [1/3,1/2], 1-3(1-m)^2 on [1/2,1].
#     E max = 1/3 + int_{1/3}^{1/2} (1-(3m-1)^2) dm + int_{1/2}^1 3(1-m)^2 dm
assert (3*F(1, 2)-1)**2 == 1-3*(1-F(1, 2))**2      # the two branches agree at m=1/2
Emax = F(1, 3)+(F(1, 2)-F(1, 3)-F(1, 9)*F(1, 2)**3)+F(1, 2)**3
assert Emax == F(11, 18) == (1+F(1, 2)+F(1, 3))/3
assert 1-F(3, 2)*(1-Emax) == F(5, 12) and F(3, 10) < F(5, 12) < F(3, 4)

# ---------- exact Haar integration of polynomials on the unit sphere of C^3 ----------
class G:      # Gaussian rationals
    __slots__ = ('a', 'b')
    def __init__(s, a, b=0): s.a = F(a); s.b = F(b)
    def __add__(s, o): return G(s.a+o.a, s.b+o.b)
    def __sub__(s, o): return G(s.a-o.a, s.b-o.b)
    def __mul__(s, o): return G(s.a*o.a-s.b*o.b, s.a*o.b+s.b*o.a)
    def conj(s): return G(s.a, -s.b)
    def iszero(s): return s.a == 0 and s.b == 0

def mat(rows): return [[x if isinstance(x, G) else G(x) for x in r] for r in rows]
def mmul(X, Y): return [[sum((X[i][k]*Y[k][j] for k in range(3)), G(0)) for j in range(3)] for i in range(3)]
def madd(X, Y, c=1): return [[X[i][j]+Y[i][j]*G(c) for j in range(3)] for i in range(3)]
def mscale(X, c): return [[X[i][j]*G(c) for j in range(3)] for i in range(3)]
def trace(X): return X[0][0]+X[1][1]+X[2][2]
def real(z):
    assert z.b == 0; return z.a
ID = mat([[1, 0, 0], [0, 1, 0], [0, 0, 1]])
def proj(v):
    n = sum((x*x.conj() for x in v), G(0)).a
    return [[v[i]*v[j].conj()*G(F(1)/n) for j in range(3)] for i in range(3)]

def haar(forms):
    """E prod_m <u,X_m u> over Haar unit u in C^3, exactly: sum over index choices; int u^alpha conj(u)^beta =
    delta 2 alpha!/(|alpha|+2)!."""
    n = len(forms); tot = G(0)
    def rec(m, coef, al, be):
        nonlocal tot
        if m == n:
            if al == be: tot = tot+coef*G(F(2*factorial(al[0])*factorial(al[1])*factorial(al[2]), factorial(n+2)))
            return
        for i in range(3):
            for j in range(3):
                z = forms[m][i][j]
                if z.iszero(): continue
                b2 = list(be); b2[i] += 1; a2 = list(al); a2[j] += 1
                if max(x-y for x, y in zip(b2, a2)) > n-m-1 or max(y-x for x, y in zip(b2, a2)) > n-m-1: continue
                rec(m+1, coef*z, tuple(a2), tuple(b2))
    rec(0, G(1), (0, 0, 0), (0, 0, 0))
    return real(tot)

# A rational contact tuple: two orthonormal bases with weights 1/2 (tight), generic rational complementary costs.
i_ = G(0, 1); ph = G(F(3, 5), F(4, 5)); ph2 = G(F(5, 13), F(12, 13))
B1 = [[G(1), G(0), G(0)], [G(0), G(1), G(0)], [G(0), G(0), G(1)]]
B2 = [[G(1), G(2)*ph, G(2)*ph2], [G(2), G(1)*ph, G(-2)*ph2], [G(2), G(-2)*ph, G(1)*ph2]]   # columns orthogonal, norm^2 9
rays = [[B1[r][c] for r in range(3)] for c in range(3)]+[[B2[r][c] for r in range(3)] for c in range(3)]
cw = [F(1, 2)]*6
Ps = [proj(v) for v in rays]
S = mat([[0]*3]*3)
for c, Pm in zip(cw, Ps): S = madd(S, Pm, c)
assert all((S[i][j]-ID[i][j]).iszero() for i in range(3) for j in range(3))
seedmats = [mat([[2, G(1, 1), 0], [G(1, -1), 3, G(0, 1)], [0, G(0, -1), 1]]),
            mat([[1, 0, G(1, 2)], [0, 2, 1], [G(1, -2), 1, 7]]),
            mat([[5, G(0, 2), 1], [G(0, -2), 1, 0], [1, 0, 1]]),
            mat([[1, 1, 1], [1, 1, 1], [1, 1, 1]]),
            mat([[3, G(1, -1), 0], [G(1, 1), 1, 0], [0, 0, 0]]),
            mat([[2, 0, 0], [0, 1, G(0, 1)], [0, G(0, -1), 1]])]
As = []
for Pm, X, sc in zip(Ps, seedmats, [1, F(1, 7), 3, F(2, 5), 1, 4]):
    Pi = madd(ID, Pm, -1)
    Y = mmul(X, X)                                   # X Hermitian, so X^2 is PSD
    As.append(mscale(mmul(mmul(Pi, Y), Pi), sc))     # PSD, kills the ray
for Pm, Am in zip(Ps, As):
    assert all(z.iszero() for row in mmul(Am, Pm) for z in row)
s = [real(trace(A)) for A in As]
x = [[real(trace(mmul(Ps[a], Ps[b]))) for b in range(6)] for a in range(6)]
p = [[real(trace(mmul(Ps[b], As[a]))) for b in range(6)] for a in range(6)]       # p[a][b] = <psi_b, A_a psi_b>
assert all(sv > 0 for sv in s) and all(0 <= p[a][b] <= s[a]*(1-x[a][b]) for a in range(6) for b in range(6))

# 5. moment identities used in the 3/10 theorem
for a in range(6):
    assert haar([Ps[a]]) == F(1, 3) and haar([Ps[a], Ps[a]]) == F(1, 6)
    assert haar([Ps[a], As[a]]) == s[a]/12 and haar([Ps[a], Ps[a], As[a]]) == s[a]/30
    for b in range(6):
        assert haar([Ps[a], Ps[b], Ps[b]]) == (2+4*x[a][b])/60
        assert haar([Ps[a], Ps[b], Ps[b], As[a]]) == (2*s[a]+4*x[a][b]*s[a]+4*p[a][b]+4*x[a][b]*p[a][b])/360
    assert sum(cw[b]*x[a][b] for b in range(6)) == 1 and sum(cw[b]*p[a][b] for b in range(6)) == s[a]

# 6. the degree-2 Haar relabelling: q_a(u) = c_a x_a(u) (1 + x_a(u) - h(u)), h = sum_b c_b x_b^2.
#    Exact Haar integral of sum_a q_a(u) (t s_a - <u,A_a u>) and its closed form.
def tilt_integral(t):
    tot = F(0)
    for a in range(6):
        e1 = t*s[a]*haar([Ps[a]])-haar([Ps[a], As[a]])
        e2 = t*s[a]*haar([Ps[a], Ps[a]])-haar([Ps[a], Ps[a], As[a]])
        e3 = sum(cw[b]*(t*s[a]*haar([Ps[a], Ps[b], Ps[b]])-haar([Ps[a], Ps[b], Ps[b], As[a]])) for b in range(6))
        tot += cw[a]*(e1+e2-e3)
    return tot
def closed(t):
    return sum(cw[a]*(s[a]*(t/3-F(1, 12)+F(1, 180))+F(1, 90)*sum(cw[b]*x[a][b]*p[a][b] for b in range(6))) for a in range(6))
for t in (F(7, 30), F(1, 12), F(1, 4)):
    assert tilt_integral(t) == closed(t)
assert F(7, 30)/3-F(1, 12)+F(1, 180) == 0 and 1-3*F(7, 30) == F(3, 10)
assert tilt_integral(F(7, 30)) >= 0
print('degree-2 tilt: exact Haar integral equals closed form; coefficient vanishes at t=7/30, i.e. v=3/10')
# general power k: gain 2(k-1)/((k+1)(k+2)(k+3)(k+4)) is maximal at k=2 (=1/180)
gain = lambda k: F(2*(k-1), (k+1)*(k+2)*(k+3)*(k+4))
assert gain(2) == F(1, 180) and all(gain(k) < gain(2) for k in range(3, 200)) and gain(1) == 0
# square law (k=1): threshold t=1/4, v=1/4
assert 1-3*F(1, 4) == F(1, 4)

# 7. Berezin eigenvalues used by the float truncation code (consistency of the formula with a direct exact moment):
#    b_{D,1}: lower symbol of the Toeplitz operator of a degree-1 harmonic shrinks by D/(D+3)
for D in range(1, 8):
    assert F(factorial(D)*factorial(D+2), factorial(D-1)*factorial(D+3)) == F(D, D+3)
print('all exact checks passed')
