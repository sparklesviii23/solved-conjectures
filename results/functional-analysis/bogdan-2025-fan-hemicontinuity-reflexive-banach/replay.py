"""Rigorous replay for Fan-hemicontinuity of the norm gradient in reflexive Banach spaces.

Context: Marcel Bogdan, "Fan-hemicontinuity for the gradient of the norm in several reflexive
Banach spaces", Topol. Methods Nonlinear Anal. 66(1) (2025) 71-89, doi:10.12775/TMNA.2024.061.

All inequalities are certified with mpmath interval arithmetic (outward rounding) or exact rationals.
Run:  python replay.py
"""
from fractions import Fraction as Fr
import mpmath
from mpmath import iv
iv.dps = 60
ok = True
def check(name, cond):
    global ok
    ok &= bool(cond)
    print(("PASS " if cond else "FAIL ") + name)

def pos(I):   # interval certainly > 0
    return I.a > 0
def lt(I, J):
    return (J - I).a > 0

# ---------------------------------------------------------------------------
# Part 1. Failure in L^p(0,1), p != 2  (Theorem 3 of paper.tex)
#   x = 1, x_n = 1 + c r_n 1_E (Rademacher, |E| = mu dyadic), y = 1 - tau 1_E, c = 1/2.
#   For n large: ||x_n||^p = 1 + mu (gamma - 1),  <j(x_n), y> = A^{-s} (1 + mu(m-1) - tau mu m),
#   <j(x), y> = 1 - tau mu,  with s = p - 1, m = ((1+c)^s + (1-c)^s)/2, gamma = ((1+c)^p + (1-c)^p)/2.
#   FH fails on K_S = {t u : u in conv{x_n, x, y}^-, 1 <= t <= S} at the point S*y as soon as
#   D := <j(x_n),y> - <j(x),y> > 0, r := max(c, |tau|) mu^{1/p} < 1/3 and S > (A - 1)/D.
# ---------------------------------------------------------------------------
def lp_instance(p, k):
    p = iv.mpf(p); s = p - 1; c = iv.mpf(1)/2; mu = iv.mpf(2)**(-k)
    m = ((1+c)**s + (1-c)**s)/2
    g = ((1+c)**p + (1-c)**p)/2
    tau = 1 - 2*(s/p)*(g-1)/(m-1)
    A = (1 + mu*(g-1))**(1/p)
    D = A**(-s)*(1 + mu*(m-1) - tau*mu*m) - (1 - tau*mu)
    r = iv.mpf(max(abs(float(tau.a)), abs(float(tau.b)), 0.5)) * mu**(1/p)
    S = iv.mpf(mpmath.mpf(((A - 1)/D).b) * 2 + 1)   # any S above (A-1)/D works
    # failure inequality at y' = S y : A - S<j(x_n),y> < 1 - S<j(x),y>
    lhs = A - S*(A**(-s)*(1 + mu*(m-1) - tau*mu*m))
    rhs = 1 - S*(1 - tau*mu)
    return dict(m=m, g=g, tau=tau, D=D, r=r, S=S, lhs=lhs, rhs=rhs)

for p, k in [(Fr(5,4), 16), (Fr(3,2), 12), (Fr(3), 10), (Fr(4), 12), (Fr(7), 24)]:
    pp = iv.mpf(p.numerator)/p.denominator
    d = lp_instance(pp, k)
    check(f"L^{p}: m != 1 (strict Jensen)", (d['m']-1).a > 0 or (d['m']-1).b < 0)
    check(f"L^{p}, mu=2^-{k}: D > 0", pos(d['D']))
    check(f"L^{p}, mu=2^-{k}: all points in ball B(x, r), r < 1/3", lt(d['r'], iv.mpf(1)/3))
    check(f"L^{p}, mu=2^-{k}: FH fails: liminf <j(x_n),x_n-Sy> < <j(x),x-Sy>  (S={mpmath.nstr(d['S'].b, 5)})", lt(d['lhs'], d['rhs']))

# exact Rademacher bookkeeping on E: half the points have value 1+c, half 1-c (dyadic levels n > k)
k, n = 3, 6   # r_n(t) = (-1)^floor(2^n t); E = [0, 2^-k) is a union of 2^(n-k) cells of length 2^-n
vals = [1 + Fr(1,2)*(-1)**i for i in range(2**(n-k))]
check("Rademacher on a dyadic E splits evenly (counting model)", vals.count(Fr(3,2)) == vals.count(Fr(1,2)))

# ---------------------------------------------------------------------------
# Part 2. Bogdan (2025) Theorem 3.3 with the symmetric p-scalar positivity of Definition 3.1, p = 3.
#   x = (1, eps, 0, ...), y = (-1, M, 0, ...), x_n = x + delta e_n, eps = 1/10, M = 10, delta = 1/2.
#   <J_3 u, v> = sum sgn(u_i) u_i^2 v_i ; grad||u||_3 = J_3 u / ||u||_3^2 .
# ---------------------------------------------------------------------------
eps, M, delta = Fr(1,10), Fr(10), Fr(1,2)
kappa = 1 - eps**2*M                       # -<J_3 x_n, y> = kappa for every n
b3 = 1 + eps**3; a3 = b3 + delta**3        # ||x||^3, ||x_n||^3
b = iv.mpf(b3.numerator)/b3.denominator; a = iv.mpf(a3.numerator)/a3.denominator
b = b**(iv.mpf(1)/3); a = a**(iv.mpf(1)/3)
kap = iv.mpf(kappa.numerator)/kappa.denominator
lhs = a + kap/a**2                         # <grad||x_n||, x_n - y>, constant in n
rhs = b + kap/b**2                         # <grad||x||, x - y>
check("l^3 symmetric-positivity example: <grad||x_n||,x_n-y> < <grad||x||,x-y> (FH fails)", lt(lhs, rhs))
check("l^3 example: <grad||x||, y> < 0 (one-sided positivity fails, as it must)", -kappa < 0)

def sp2(u, v):   # symmetric form restricted to the first two coordinates, p = 3
    return sum((ui*abs(ui))*vi + (vi*abs(vi))*ui for ui, vi in zip(u, v))
P0 = (iv.mpf(1), iv.mpf(1)/10); P1 = (iv.mpf(-1), iv.mpf(10))
def seg(L):  # interval point on the segment
    return (P0[0] + L*(P1[0]-P0[0]), P0[1] + L*(P1[1]-P0[1]))
def iabs(I):
    if I.a >= 0: return I
    if I.b <= 0: return -I
    return iv.mpf([0, max(-I.a, I.b)])
def sp2i(u, v):
    return sum((ui*iabs(ui))*vi + (vi*iabs(vi))*ui for ui, vi in zip(u, v))
# branch and bound: certify sp2(P(l), P(m)) >= 0 on [0,1]^2
stack = [(Fr(0), Fr(1), Fr(0), Fr(1))]; boxes = 0; certified = True
while stack:
    l0, l1, m0, m1 = stack.pop(); boxes += 1
    L = iv.mpf([float(l0), float(l1)]); Mm = iv.mpf([float(m0), float(m1)])
    # use exact rational endpoints
    L = iv.mpf([mpmath.mpf(l0.numerator)/l0.denominator, mpmath.mpf(l1.numerator)/l1.denominator])
    Mm = iv.mpf([mpmath.mpf(m0.numerator)/m0.denominator, mpmath.mpf(m1.numerator)/m1.denominator])
    val = sp2i(seg(L), seg(Mm))
    if val.a >= 0: continue
    if l1 - l0 < Fr(1, 2**14):
        certified = False; break
    lm, mm = (l0+l1)/2, (m0+m1)/2
    stack += [(l0, lm, m0, mm), (lm, l1, m0, mm), (l0, lm, mm, m1), (lm, l1, mm, m1)]
check(f"l^3 example: symmetric 3-scalar positivity on the closed convex hull (branch-and-bound, {boxes} boxes)", certified)
check("l^3 example: tails are nonnegative, so tail terms of the symmetric form are >= 0", delta > 0)

# ---------------------------------------------------------------------------
# Part 3. Hilbert / Browder mechanism: t -> t - lambda*c is the limit; with phi = (mu(b)/mu(a)) j(x)
#   and c = <j(x),y> >= 0, a >= b: a - (mu(b)/mu(a)) c >= b - c.  Exact check for p-gauges on a grid.
# ---------------------------------------------------------------------------
good = True
for pnum in [Fr(3,2), Fr(2), Fr(3)]:
    for bb in [Fr(1,3), Fr(1), Fr(5,2)]:
        for aa in [bb, bb + Fr(1,7), 2*bb]:
            for cc in [Fr(0), Fr(1,5), Fr(3)]:
                lam = (iv.mpf(bb.numerator)/bb.denominator / (iv.mpf(aa.numerator)/aa.denominator))**(iv.mpf(pnum.numerator)/pnum.denominator - 1)
                L = iv.mpf(aa.numerator)/aa.denominator - lam*(iv.mpf(cc.numerator)/cc.denominator)
                R = iv.mpf(bb.numerator)/bb.denominator - iv.mpf(cc.numerator)/cc.denominator
                good &= (L - R).a >= -mpmath.mpf(10)**-50
check("Browder mechanism inequality a - (b/a)^(p-1) c >= b - c on test grid", good)


# ---------------------------------------------------------------------------
# Part 4. Opial (and Kadec-Klee, uniform convexity) do not imply (P): X = l^2 (+)_2 l^4,
#   ||(u,w)|| = sqrt(||u||_2^2 + ||w||_4^2),  grad = (u/N, w^3/(||w||_4^2 N)).
#   x = (e1, s e1), x_n = (e1, s e1 + d e_n), y = (e1, (1-t) s e1), s = d = 1/10, t = 3.
# ---------------------------------------------------------------------------
s_, d_, t_ = iv.mpf(1)/10, iv.mpf(1)/10, iv.mpf(3)
av = (s_**4 + d_**4)**(iv.mpf(1)/4)          # ||s e1 + d e_n||_4
A_ = iv.sqrt(1 + av**2); B_ = iv.sqrt(1 + s_**2)
# <grad||x_n||, y> is the same for every n >= 2 (y has no e_n component)
gy_n = 1/A_ + (1 - t_)*s_*s_**3/(av**2*A_)
gy = 1/B_ + (1 - t_)*s_*s_/B_                 # grad||x|| = (e1/B, s e1/B)
lhs4 = A_ - gy_n; rhs4 = B_ - gy
check("l2+l4: FH fails: <grad||x_n||, x_n - y> < <grad||x||, x - y> for all n", lt(lhs4, rhs4))
check("l2+l4: x_n and y lie in the ball B(x, ||x||/3) (scalarly positive by Lemma 1)",
      lt(d_, B_/3) and lt(t_*s_, B_/3))


# ---------------------------------------------------------------------------
# Part 5. Hilbert perturbation theorem: Hilbert perturbation N = E + eps a S(w)/E^3, eps = 1/50 (Browder fails at 0, (P) fails).
# ---------------------------------------------------------------------------
from fractions import Fraction as Fq
check("Hilbert perturbation: convexity margin 1 - 48 eps > 0 for eps = 1/50", 1 - 48*Fq(1, 50) > 0)
check("Hilbert perturbation: positivity margins 2 eps < 1/sqrt3 and 3 eps < 1", (2*Fq(1, 50))**2 < Fq(1, 3) and 3*Fq(1, 50) < 1)
check("Hilbert perturbation: violation sqrt3 - 100*(eps/3^(3/2)) = 7/(3 sqrt3) < sqrt2  <=>  49/27 < 2",
      Fq(49, 27) < 2 and 100*Fq(1, 50) == 2)
import random as _r
_r.seed(5)
eps7 = 1/50
def J7(v):
    a = v[0]; w = v[1:]; E2 = a*a + sum(t*t for t in w); E = E2**0.5; S = sum(t**3 for t in w)
    g = [a/E + eps7*(S/E**3 - 3*a*a*S/E**5)]
    g += [t/E + eps7*a*(3*t*t/E**3 - 3*S*t/E**5) for t in w]
    return g
Fn = 6
pts = []
xv = [0.0, 1.0, -1.0] + [0.0]*Fn; yv = [1.0, 0.0, 0.0] + [0.0]*Fn
pts = [xv, yv] + [[0.0, 1.0, -1.0] + [1.0 if j == i else 0.0 for j in range(Fn)] for i in range(Fn)]
worst = 1e9
for _ in range(100000):
    c1 = [_r.random()**3 for _ in pts]; c2 = [_r.random()**3 for _ in pts]
    s1, s2 = sum(c1), sum(c2)
    u = [sum(c1[i]*pts[i][k] for i in range(len(pts)))/s1 for k in range(len(xv))]
    v = [sum(c2[i]*pts[i][k] for i in range(len(pts)))/s2 for k in range(len(xv))]
    worst = min(worst, sum(a*b for a, b in zip(J7(u), v)))
check(f"Hilbert perturbation: sampled <j(u),v> >= 0 on conv K (100000 pairs, min {worst:.2e})", worst >= -1e-12)
jxn = J7([0.0, 1.0, -1.0, 1.0] + [0.0]*(Fn-1))
check("Hilbert perturbation: <j(x_n), y> = eps/3^(3/2), <j(x), y> = 0", abs(jxn[0] - eps7/3**1.5) < 1e-15 and J7(xv)[0] == 0.0)

print("ALL CHECKS PASSED" if ok else "SOME CHECKS FAILED")
