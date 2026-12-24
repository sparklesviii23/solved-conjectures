# B-BC-4: rigorous interval-arithmetic part of the proof of Conjecture 3.4 (see proof.md, Sections 3-5).
# (1) encloses alpha, y*, kappa, E0, c;  (2) finds N0 such that (F) and (I) hold for every n >= N0;
# (3) finds N0' such that the window |q*(n) - alpha n - c| < 0.2 holds for every n >= N0'.
# All inequalities are decided with mpmath.iv (outward-rounded interval arithmetic).
# Replay: python3 rigorous.py      (needs mpmath)
import sys
import mpmath as mp
from mpmath import iv
mp.mp.dps = 70; iv.dps = 70

def ystar(al, M=mp):
    b = 5 - 2*al
    return (-b + M.sqrt(b*b + 8*(al-1)))/4
def xlogx(z, M): return z*M.log(z)
def Fal(al, M=mp):
    # F(alpha) = max_y phi(y; alpha) = phi(y*(alpha); alpha)
    y = ystar(al, M); m = al-1; a = 2-al
    return (xlogx(m,M) - xlogx(y,M) - xlogx(m-y,M)) - (xlogx(a+1+y,M) - xlogx(a,M) - xlogx(1+y,M))

# ---- (1) enclosure of alpha: F is increasing (dF/dalpha = kappa > 0), so a sign change brackets the unique root
a0 = mp.findroot(lambda z: Fal(z), mp.mpf('1.817'))
a0 = mp.re(a0)
eps = mp.mpf(10)**-55
lo, hi = iv.mpf(a0-eps), iv.mpf(a0+eps)
assert Fal(lo, iv).b < 0 and Fal(hi, iv).a > 0, 'alpha bracket failed'
AL = iv.mpf([lo.a, hi.b])
Y = ystar(AL, iv)
Mm, Aa = AL-1, 2-AL
# y* is the interior maximiser: 0 < y* < alpha-1 and phi strictly concave (proof.md Lemma 3.1)
assert Y.a > 0 and (Mm - Y).a > 0
# saddle identity check (exact in theory): (al-1-y)(1+y) = y(3-al+y)
KAPPA = iv.log(Mm*(3-AL+Y)/((Mm-Y)*Aa))
E0 = iv.log(Mm*(3-AL+Y)**3/((Mm-Y)*(1+Y)*Aa**2)) + iv.log(Mm*(1+Y)*Aa/(Y*(Mm-Y)*(3-AL+Y)))/2
CC = -E0/KAPPA
def lo_(X): return mp.mpf(X._mpi_[0])
def hi_(X): return mp.mpf(X._mpi_[1])
def show(name, X): print('%-6s in [%s, %s]' % (name, mp.nstr(lo_(X), 40), mp.nstr(hi_(X), 40)))
show('alpha', AL); show('y*', Y); show('kappa', KAPPA); show('E0', E0); show('c', CC)
assert KAPPA.a > 0

def hull1(e):
    # enclosure of log(1+e)/e for e in interval e (e > -1): lies between 1 and 1/(1+e)
    assert (1+e).a > 0
    r = 1/(1+e)
    return iv.mpf([min(mp.mpf(1), r.a), max(mp.mpf(1), r.b)])

def bounds(T, x):
    """T: interval of t = 1/n; x: shift, q = alpha n + x.  Returns (Gup, Glo) intervals with
       max_{0<=j<=m} E(n,q,j) <= Gup.b    and   E(n,q,j_odd) >= Glo.a  for an odd j with |j - y* n| <= 1."""
    x = iv.mpf(x)
    terms = [(+1, Mm, x+1), (-1, Y, iv.mpf(0)), (-1, Mm-Y, x+1),
             (-1, 3-AL+Y, -3-x), (+1, 1+Y, iv.mpf(-1)), (+1, Aa, -2-x)]
    tau = iv.mpf(0); mu_up = iv.mpf(0); mu_lo = iv.mpf(0)
    for sg, u, U in terms:
        aU = abs(U)
        den = u - aU*T
        assert den.a > 0, 'tau denominator'
        tau += aU*(aU+1)*T/(2*den)
        z = u + U*T                     # z/n
        assert z.a > 0, 'argument positivity'
        if sg > 0: mu_up += T/(12*z)
        else:      mu_lo += T/(12*z)
    main = x*KAPPA + E0
    # derivative E'(y* n)/t
    a1 = (x+1)/(Mm-Y); a2 = 1/(1+Y); a3 = (3+x)/(3-AL+Y)
    Lam = a1*hull1(a1*T) - a2*hull1(-a2*T) + a3*hull1(-a3*T)
    d1 = (Mm-Y) + (x+1)*T; d3 = (1+Y) - T; d4 = (3-AL+Y) - (3+x)*T
    assert d1.a > 0 and d3.a > 0 and d4.a > 0
    Ep_lo = Lam - 1/(2*Y) - 1/(2*d4)
    Ep_hi = Lam + 1/(2*d1) + 1/(2*d3)
    P = max(abs(Ep_lo.a), abs(Ep_hi.b))
    P = iv.mpf(P)
    W = 1/(Mm + (x+2)*T) + 1/(2-T)
    assert (Mm + (x+2)*T).a > 0 and (2-T).a > 0
    Gup = main + tau + mu_up + T*P**2/(2*W)
    # lower bound at an odd j, |j - y n| <= 1 : need j >= 1, j <= m, and the M bound
    e1 = Y - T; e2 = (Mm-Y) + x*T; e3 = (3-AL+Y) - (4+x)*T
    assert e1.a > 0 and e2.a > 0 and e3.a > 0
    Mb = T/e1 + T/e2 + T/e3
    Glo = main - tau - mu_lo - T*P - Mb/2
    return Gup, Glo

def nconds(n):
    # side conditions used in proof.md for a given n: y*n - 1 >= 1 (j >= 1), y*n + 1 <= (alpha-1)n + x + 1 for x >= -2
    return (Y*n - 1).a >= 1 and ((Mm - Y)*n - 2).a >= 0 and (AL*n).b <= 2*n - 3

def Bterm_int(n):   # integer s >= (2-alpha) n + 1 at q_F: B/A <= 2^{-(s-1)}, log(1-u) >= -2u
    u = iv.mpf(2)**(-(Aa*n))
    assert u.b <= 0.5, 'log(1-u) >= -2u needs u <= 1/2'
    return 2*u
def Bterm_real(n, x):  # real s: B/A <= ((2n-1)/n)^{-(s-1)}, s-1 = (2-alpha)n - 2 - x
    u = (iv.mpf(2*n-1)/n)**(-(Aa*n - 2 - x))
    assert u.b <= 0.5, 'log(1-u) >= -2u needs u <= 1/2'
    return 2*u

N1 = 4000
FIFTH = iv.mpf(1)/5   # interval enclosing 1/5 exactly: the window is certified for every x in it
def check_FI(n):
    T = iv.mpf(1)/n
    gu, _ = bounds(T, -2); _, gl = bounds(T, -1)
    return nconds(n) and (gu + Bterm_int(n)).b < 0 and gl.a > 0
def check_W(n):
    T = iv.mpf(1)/n
    gu, _ = bounds(T, CC - FIFTH); _, gl = bounds(T, CC + FIFTH)
    return nconds(n) and (gu + Bterm_real(n, CC - FIFTH)).b < 0 and gl.a > 0

# tail t in [0, 1/N1]: one interval evaluation each (B-terms decrease in n, bounded by their value at N1)
TT = iv.mpf([0, mp.mpf(1)/N1])
gu, _ = bounds(TT, -2); _, gl = bounds(TT, -1)
tailFI = (gu + Bterm_int(N1)).b < 0 and gl.a > 0
gu2, _ = bounds(TT, CC - FIFTH); _, gl2 = bounds(TT, CC + FIFTH)
tailW = (gu2 + Bterm_real(N1, CC - FIFTH)).b < 0 and gl2.a > 0
print('tail n >= %d: (F),(I) %s ; window %s' % (N1, tailFI, tailW))
print('  sup Gup(x=-2)+B on tail = %s, inf Glo(x=-1) = %s' % (mp.nstr(hi_(gu+Bterm_int(N1)), 8), mp.nstr(lo_(gl), 8)))
assert tailFI and tailW
# point checks n = N1-1 down to the first failure; nconds side conditions are monotone in n
def first_ok(check):
    n = N1 - 1
    while n >= 2:
        try:
            ok = check(n)
        except AssertionError:
            ok = False
        if not ok: return n + 1
        n -= 1
    return 2
N0 = first_ok(check_FI); N0w = first_ok(check_W)
print('N0  (conjecture via (F),(I))      =', N0)
print("N0' (window |q*-alpha n-c| < 0.2) =", N0w)
for n in (N0, N0w):
    T = iv.mpf(1)/n
    gu, _ = bounds(T, -2); _, gl = bounds(T, -1)
    print('  n=%d: Gup(-2)+B <= %s   Glo(-1) >= %s' % (n, mp.nstr(hi_(gu+Bterm_int(n)), 6), mp.nstr(lo_(gl), 6)))
assert lo_(AL) > mp.mpf('1.817007037584595592822279773856016241229733425929620023') and hi_(AL) < mp.mpf('1.817007037584595592822279773856016241229733425929620025')
open('N0.txt', 'w').write('%d %d\n' % (N0, N0w))
print('rigorous.py: OK')
