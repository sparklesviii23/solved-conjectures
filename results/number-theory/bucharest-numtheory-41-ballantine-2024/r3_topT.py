# r3_topT.py -- Theorem T certificate: Conjecture 5(ii) for n >= 5000 and 301 <= d = n-j <= (n-1)/2.
# Not peer reviewed.  See proof_r3.md, Section 3, for the derivation of every quantity below.
#
# For delta = d/n in an interval [da, db] we bound (all n >= 5000, d >= 301, d <= (n-1)/2):
#   A1 = 4 (1-delta)^2 E[s^2; s <= d/2] / delta
#   A2 = n (d+1) E[s^2; s > d/2]
#   A3 = n (d+1) nu,          nu = sum_i e_ip(d+1) / C(n,d)
#   A4 = n (d+1) rho_n        rho_n = 1/n^2 + C(1+1e-33)/(4 lambda_{n-1}^3) + 4 eta(n-1)
#   A5 = E[i]
# and check A1+A2+A3+A4+A5 <= j = n(1-delta).
# Boltzmann sums Sum_{s,i} phi(s,i) e_ip(s) q^s y^i are evaluated through
#   F(q,y) = prod_k 1/(1-(1+ky)q^k) and the k-sums for its logarithmic derivatives.
# Replay: python -I r3_topT.py
from mpmath import mp, mpf, log, exp, sqrt, pi, ceil
mp.dps = 40

def boltz(q, y):
    """Return F, E s, E s^2, E i, E i^2, E s(s-1), E i(i-1) for the law  e_ip(s) q^s y^i / F."""
    q = mpf(q); y = mpf(y)
    lF = mpf(0); Es = mpf(0); Vs = mpf(0); Ei = mpf(0); Vi = mpf(0)
    k = 0
    while True:
        k += 1
        qk = q**k; r = (1 + k*y)*qk
        if k > 5 and k**3*r < mpf(10)**-60:
            break
        a = 1/(1 - r)
        lF += -log(1 - r)
        Es += k*r*a; Vs += k*k*r*a*a
        t = k*y*qk
        Ei += t*a; Vi += t*a + t*t*a*a
    # tail of k-sums beyond the stop is < 1e-55 in every quantity (r < 1/2 there, geometric decay); add it
    tail = mpf(10)**-55
    F = exp(lF + tail)
    Es += tail; Vs += tail; Ei += tail; Vi += tail
    Es2 = Vs + Es**2; Ei2 = Vi + Ei**2
    return dict(F=F, Es=Es, Es2=Es2, Ei=Ei, Ei2=Ei2, ms=Es2 - Es + tail, mi=Ei2 - Ei + tail)

def Fval(q, y):
    return boltz(q, y)['F']

C = pi*sqrt(mpf(2)/3)

def eta_of(k):
    """eta(k) = -log(1 - 1.0209 cosh(C lam_k/2)/M(k))  (proof.md, Section 4)."""
    k = mpf(k); lam = sqrt(k - mpf(1)/24); yy = C*lam
    Mk = (yy*mp.cosh(yy) - mp.sinh(yy))/(2*sqrt(2)*pi*lam**3)
    return -log(1 - mpf('1.0209')*mp.cosh(yy/2)/Mk)
THETA = mpf(3)/100          # bulk: s <= THETA n
NMIN = 5000
F47 = Fval(mpf('0.47'), 1)  # tail Chernoff point
F45 = Fval(mpf('0.45'), 1)  # nu Chernoff point

def geom_s2_tail(r, S):
    """sum_{s >= S} s^2 r^s  (exact closed form, S >= 0)."""
    r = mpf(r); S = mpf(S)
    return r**S*(S*S/(1-r) + 2*S*r/(1-r)**2 + r*(1+r)/(1-r)**3)

def H(x):
    return -x*log(x) - (1-x)*log(1-x)

def check(da, db, verbose=False):
    da = mpf(da); db = mpf(db)
    dmin = max(mpf(301), ceil(NMIN*da))
    nmin = max(mpf(NMIN), ceil(dmin/db), 2*dmin + 1)
    jmin = mpf(2500)
    # ---- lower bound on Z = f(n)/C(n,d)
    if da == 0:
        Zlow = mpf(1)
    else:
        b = boltz(da, 1 - db)
        Zlow = b['F']*(1 - b['ms']/(2*dmin) - b['mi']/(2*jmin))
        Zlow = max(Zlow, mpf(1))          # Z >= 1 always (s = 0 term)
    # ---- bulk numerators at (db, y+)
    yplus = (1 - da)/(1 - THETA)
    bb = boltz(db, yplus)
    N2bulk_over_delta = bb['F']*bb['Es2']/db      # sum s^2 e_ip(s) delta^(s-1) y^i <= this
    I1bulk = bb['F']*bb['Ei']
    # ---- mid range THETA n < s <= d/2 (only if db/2 > THETA)
    N2mid_over_delta = mpf(0); N2mid = mpf(0)
    if db/2 > THETA:
        ym = (1 - da)/(1 - db/2)
        assert db*(1 + ym) < 1
        x = (db + 1/(1 + ym))/2
        Fm = Fval(x, ym)
        S0 = ceil(THETA*NMIN)
        N2mid = Fm*geom_s2_tail(db/x, S0)
        N2mid_over_delta = N2mid/db
    # ---- tail s > d/2:  R <= delta^s e^{-(1-delta)(s-1)/4},  sum_i e_ip(s) <= F(.47,1) .47^-s
    r = db*exp(-(1 - db)/4)/mpf('0.47')
    assert r < 1
    # M(d) majorant of d(d+1) sum_{s>=(d+1)/2} s^2 r^s, decreasing in d >= dmin (checked below)
    def M(d):
        return d*(d+1)*r**((d+1)/2)*((d+2)**2/(4*(1-r)) + (d+2)*r/(1-r)**2 + r*(1+r)/(1-r)**3)
    assert sqrt(r)*(1 + 2/dmin)*(1 + 1/dmin)**2 < 1     # M(d+1) <= M(d) for d >= dmin
    pref = exp((1 - da)/4)*F47
    # n(d+1) <= (d/delta)(d+1); for da = 0 use n(d+1) s-sum with n <= ... (n unbounded): handle via delta<=db,
    # tail weight carries delta^s, s >= d/2 >= 150: n(d+1) delta^s <= (d+1) d delta^(s-1) <= d(d+1) db^(s-1).
    # n(d+1) delta^s = d(d+1) delta^(s-1) <= d(d+1) db^(s-1)   (n = d/delta)
    A2 = pref*M(dmin)/db/Zlow
    N2tail = pref*geom_s2_tail(r, (dmin+1)/2)
    A1 = 4*(1 - da)**2*(N2bulk_over_delta + N2mid_over_delta)/Zlow
    # ---- nu:  New = sum_i e_ip(d+1) <= F(.45,1) .45^-(d+1);  C(n,d) >= max((n/d)^d, e^{nH(delta)}/(n+1))
    x2 = mpf('0.45')
    cand = []
    if db < x2:
        # n(d+1) nu <= (d+1) F45/x2 * n (d/n)^d / x2^d, decreasing in n; n >= d/db
        def a3(d):
            return (d+1)*F45/x2*(d/db)*(db/x2)**d
        assert (db/x2) * (1 + 1/dmin)**2 < 1
        cand.append(a3(dmin))
    if da > 0:
        hb = H(db)/db if db < 1 else mpf(0)
        expo = hb + log(x2)          # C(n,d) >= exp(d H(delta)/delta)/(n+1), H(delta)/delta >= H(db)/db
        if expo > 0:
            def a3e(d):
                n = d/da
                return n*(d+1)*(n+1)*F45/x2*exp(-d*expo)
            assert exp(-expo)*(1 + 3/dmin)**3 < 1
            cand.append(a3e(dmin))
    assert cand, (da, db)
    A3 = min(cand)
    # ---- rho_n part (at n = nmin; the RHS minus this part increases with n)
    A4 = 1 + db + mpf(1)/NMIN   # the leading 1 is spare
    A4 = A4 + C/4*(1 + mpf(10)**-33)*mpf('1.0004')*(db*sqrt(nmin) + 1/sqrt(nmin)) + mpf(10)**-20
    A5 = (I1bulk + N2mid + N2tail)/Zlow
    rhs = nmin*(1 - db)
    lhs = A1 + A2 + A3 + A4 + A5
    ok = lhs <= rhs*(1 - mpf(10)**-6)
    if verbose or not ok:
        print("  [%.4f,%.4f] dmin=%d nmin=%d Zlow=%.4g A1=%.4g A2=%.3g A3=%.3g A4=%.4g A5=%.4g lhs=%.5g rhs=%.5g %s"
              % (da, db, dmin, nmin, Zlow, A1, A2, A3, A4, A5, lhs, rhs, "OK" if ok else "FAIL"))
    return ok, lhs/rhs

if __name__ == "__main__":
    e4999 = eta_of(4999)
    print("eta(4999) = %s ; 4 n^2 eta(n-1) at n=5000: %s (<= 1e-20 used; n^2 eta(n-1) decreases for n >= 5000)"
          % (mp.nstr(e4999, 5), mp.nstr(4*mpf(5000)**2*e4999, 5)))
    assert 4*mpf(5000)**2*e4999 < mpf(10)**-20
    # intervals covering (0, 1/2]
    pts = [mpf(0), mpf('0.005'), mpf('0.01')] + [mpf(k)/400 for k in range(5, 201)]
    worst = 0; allok = True
    for a, b in zip(pts[:-1], pts[1:]):
        ok, rat = check(a, b, verbose=(b in (mpf('0.01'), mpf('0.1'), mpf('0.25'), mpf('0.4'), mpf('0.5'))))
        allok &= ok; worst = max(worst, rat)
    print("intervals:", len(pts)-1, "all OK:", allok, "max lhs/rhs = %.4f" % worst)
