# Exact verification of the K^2 lemma for Merca's Conjecture 1 (arXiv:2609.33770).
#
# Lemma. For every k >= 2, K2(k) := P * sum_{i>=0} (-1)^i T_{i+1} q^{(k+i)(2k+2i+1)} (1 - q^{2k+2i+1}) has nonnegative
# coefficients, where P = (-q;q^2)_inf/(q^2;q^2)_inf.
#
# Proof structure (all steps below are exact rational computations):
#  (0) K2(k) = P1 * C_k, P1 = (1-q)P = (-q^3;q^2)_inf/(q^4;q^2)_inf, C_k = sum_i (-1)^i T_{i+1} q^{T_{2l}} [2l+1]_q (l = k+i).
#      P1 = Fbar * Rest with Fbar = (1+q^3)(1+q^5)/prod_{j=2}^{7}(1-q^{2j}) and Rest >= 0, so it suffices that X_k = C_k*Fbar >= 0.
#  (1) [q^t] X_k = sum_{s: T_s <= t} c_s rho(t - T_s), rho = coefficients of Fbar/(1-q), c_{2l} = (-1)^{l-k} T_{l-k+1} = -c_{2l+1}.
#      rho(m) = p(m) + e(m) for m >= 0, p the degree-6 polynomial part, |e(m)| <= ebar(m) (cubic, explicit).
#  (2) Write t = T_{2L} + v, lam = L - k, 0 <= v <= 4L+2. lam = 0: x = rho(v) - [v >= 2k+1] rho(v-2k-1) >= 0 (rho nondecreasing).
#  (3) lam >= 1: Main = sum c_s p(t - T_s) = Qhat(k) + (-1)^lam Qhat(L+1) [+ partial-window term], where Qhat(l)+Qhat(l+1) = Q(l),
#      Q(l) = T_{l-k+1} (p(t-T_{2l}) - p(t-T_{2l+1})); |Err| <= ErrB = 2 sum_{l=k}^{L} T_{l-k+1} ebar(t - T_{2l}).
#      F = Main - ErrB is a polynomial in (k, lam, v) in four cases (parity of lam; v <= 2L or v >= 2L+1).
#      After v = 2L s/(1+s) (resp. (2L+1)(1 + s/(1+s))), k = k0 + a, lam = lam0 + b, the numerator has only nonnegative
#      coefficients on the regions listed below, so F >= 0 there, hence x_k(t) >= F >= 0.
#  (4) The uncovered cases (k = 2, lam in {1, 2}) have t < T_10 = 55 and are checked directly, together with a direct
#      check of X_k >= 0 for 2 <= k <= 12, t <= 6000.
# Replay: python3 -I k2_proof.py   (needs sympy)
import sympy as sp
from fractions import Fraction as Fr

T = lambda r: r*(r+1)//2
# ---------- (1) rho, p, ebar ----------
PER = 840
MX = PER*9
rho = [0]*(MX+1); rho[0] = 1
def onep(s, e):
    r = s[:]
    for n in range(len(s)-1, e-1, -1): r[n] += s[n-e]
    return r
def inv(s, e):
    s = s[:]
    for n in range(e, len(s)): s[n] += s[n-e]
    return s
rho = onep(onep(rho, 3), 5)
for e in [1]+[2*j for j in range(2, 8)]: rho = inv(rho, e)
assert all(rho[i] <= rho[i+1] for i in range(MX)) and rho[0] == 1
def lagrange(xs, ys):
    n = len(xs); coef = [Fr(0)]*n
    for i in range(n):
        num = [Fr(1)]; den = Fr(1)
        for j in range(n):
            if j == i: continue
            num = [Fr(0)]+num
            for a in range(len(num)-1): num[a] -= xs[j]*num[a+1]
            den *= (xs[i]-xs[j])
        for a in range(n): coef[a] += ys[i]*num[a]/den
    return coef
Pr = []
for r in range(PER):
    xs = [r+PER*i for i in range(7)]
    c = lagrange(xs, [rho[x] for x in xs])
    assert all(rho[r+PER*i] == sum(c[a]*(r+PER*i)**a for a in range(7)) for i in range(9))
    Pr.append(c)
# rho is a quasi-polynomial of period 840 for all m >= 0 (proper rational function; poles at roots of unity of order <= 840):
# the 9-point agreement per residue class (degree <= 6) confirms the residue polynomials.
pcoef = [sum(Pr[r][a] for r in range(PER))/PER for a in range(7)]
Ecoef = [[Pr[r][a]-pcoef[a] for a in range(7)] for r in range(PER)]
assert all(Ecoef[r][a] == 0 for r in range(PER) for a in range(4, 7)), 'e must have degree <= 3'
ebcoef = [max(abs(Ecoef[r][a]) for r in range(PER)) for a in range(4)]
print('p(m) =', ' + '.join('%s m^%d' % (c, a) for a, c in enumerate(pcoef)))
print('ebar(m) =', ' + '.join('%s m^%d' % (c, a) for a, c in enumerate(ebcoef)))

# ---------- (3) symbolic main term and certificates ----------
l, k, t, lam, v, j, a, b, s = sp.symbols('l k t lam v j a b s')
pc = [sp.Rational(c.numerator, c.denominator) for c in pcoef]
ec = [sp.Rational(c.numerator, c.denominator) for c in ebcoef]
p = lambda m: sum(c*m**i for i, c in enumerate(pc))
ebar = lambda m: sum(c*m**i for i, c in enumerate(ec))
Tf = lambda r: r*(r+1)/2
Q = sp.expand(Tf(l-k+1)*(p(t-Tf(2*l)) - p(t-Tf(2*l+1))))
deg = sp.Poly(Q, l).degree()
D = [Q]
for m in range(deg+1): D.append(sp.expand(D[-1].subs(l, l+1) - D[-1]))
Qh = sp.expand(sum((-1)**m*D[m]/2**(m+1) for m in range(deg+1)))
assert sp.expand(Qh + Qh.subs(l, l+1) - Q) == 0
L = k+lam; tt = Tf(2*L)+v
ErrB = sp.expand(sp.summation(sp.expand(2*Tf(j+1)*ebar(tt - Tf(2*(k+j)))), (j, 0, lam)))
F = {}
for par in (0, 1):
    sg = 1 if par == 0 else -1
    base = sp.expand(Qh.subs(l, k).subs(t, tt) + sg*Qh.subs(l, L+1).subs(t, tt))
    F[(par, 'b')] = sp.expand(base - ErrB)
    F[(par, 'a')] = sp.expand(base + sg*Tf(lam+1)*p(tt - Tf(2*L+1)) - ErrB)
# cross-check F against direct sums at random points
import random
random.seed(7)
pf = lambda m: sum(c*m**i for i, c in enumerate(pcoef)); ef = lambda m: sum(c*m**i for i, c in enumerate(ebcoef))
for _ in range(200):
    K = random.randint(2, 30); la = random.randint(1, 30); Lr = K+la; vv = random.randint(0, 4*Lr+2); t0 = T(2*Lr)+vv
    main = Fr(0)
    for l_ in range(K, Lr+1):
        w = (-1)**(l_-K)*T(l_-K+1); main += w*pf(t0-T(2*l_))
        if T(2*l_+1) <= t0: main -= w*pf(t0-T(2*l_+1))
    eb = sum(2*T(l_-K+1)*ef(t0-T(2*l_)) for l_ in range(K, Lr+1))
    val = F[(la % 2, 'a' if vv <= 2*Lr else 'b')].subs({k: K, lam: la, v: vv})
    assert val == sp.Rational((main-eb).numerator, (main-eb).denominator)
    # and |Err| <= ErrB for the true rho
    err = sum((-1)**(l_-K)*T(l_-K+1)*((rho[t0-T(2*l_)]-pf(t0-T(2*l_))) - ((rho[t0-T(2*l_+1)]-pf(t0-T(2*l_+1))) if T(2*l_+1) <= t0 else 0)) for l_ in range(K, Lr+1))
    assert abs(err) <= eb
print('F cross-checked against direct sums at 200 random points')
def certificate(par, win, k0, lam0, step):
    Lx = k+lam
    V = 2*Lx*s/(1+s) if win == 'a' else (2*Lx+1) + (2*Lx+1)*s/(1+s)
    num, den = sp.fraction(sp.together(F[(par, win)].subs(v, V)))
    assert sp.Poly(den, s).LC() > 0 and all(c >= 0 for c in sp.Poly(sp.expand(den), s).coeffs())
    sub = {lam: lam0+step*b} if k0 == 'k=2' else {k: k0+a, lam: lam0+step*b}
    if k0 == 'k=2': num = num.subs(k, 2)
    Pn = sp.Poly(sp.expand(num.subs(sub)), a, b, s)
    ok = all(c >= 0 for c in Pn.coeffs())
    print('case parity=%d window=%s region %s, lam >= %d: %d coefficients, all >= 0: %s' % (par, win, 'k >= %s' % k0 if k0 != 'k=2' else 'k = 2', lam0, len(Pn.coeffs()), ok))
    return ok
ok = True
for par, lam0 in ((0, 2), (1, 1)):
    for win in ('a', 'b'):
        ok &= certificate(par, win, 3, lam0, 1)
ok &= certificate(0, 'a', 'k=2', 4, 2); ok &= certificate(0, 'b', 'k=2', 4, 2)
ok &= certificate(1, 'a', 'k=2', 3, 2); ok &= certificate(1, 'b', 'k=2', 1, 2)
assert ok

# ---------- (4) finite checks ----------
NM = 6000
def Xk(K):
    x = [0]*(NM+1); i = 0
    while T(2*(K+i)) <= NM:
        for tt_ in range(T(2*(K+i)), min(NM, T(2*(K+i)+1)-1)+1): x[tt_] += (-1)**i*T(i+1)
        i += 1
    x = onep(onep(x, 3), 5)
    for e in [2*j_ for j_ in range(2, 8)]: x = inv(x, e)
    return x
for K in range(2, 13):
    assert min(Xk(K)) >= 0, K
print('direct check: X_k >= 0 for 2 <= k <= 12 up to q^%d (covers the uncovered cases k = 2, t < 55)' % NM)
print('LEMMA VERIFIED: K2(k) >= 0 for all k >= 2')
