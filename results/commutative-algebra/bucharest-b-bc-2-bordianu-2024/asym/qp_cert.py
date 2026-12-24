# (QP) of proof_part1_all_n.md, explicit for every n >= N0 = 10^5:
#   with q = a(n) := floor(c0 n + c1^{S/I} - ETA), ETA = 0.3, every beta^q_k(S/I_n) >= 0 for 0.02 n <= k <= q.
# (k <= 0.02 n is qr2x_cert.py.)  Here x := q - c0 n lies in (c1 - 1 - ETA, c1 - ETA], so x < 0 and c = q/n < c0.
#
# Contour: the circle |t| = r, r = t_r(c, kappa) the real saddle (F(r) = 0).  We parametrise by r instead of kappa:
# kappa(r, c) = T0(r) + (1-c) T1(r) is increasing in r (a_r = r F'(r) > 0 is certified on every box), so boxes in r
# covering [R_LO, R_HI] cover every kappa in [0.02, c] (checked at the two ends).
#   2 pi gamma_k = int_{-pi}^{pi} g,  g(theta) = V(r e^{i theta}) (r e^{i theta})^{-k},  |g| <= e^{n phi(r)} e^{n D} W,
#   D(r, theta; c) = log M(re^{i theta}) - log Lam(r) - (1-c)(log|1-t| - log(1-r))   (kappa cancels on |t| = r).
# Since d_c D = log|1-t| - log(1-r) >= 0 and c < c0, D(.; c) <= D(.; c0): the rest of the contour is bounded with c0.
# (1) Main arc |theta| <= th0 (explicit Laplace; M3 = max|t(F'+tF'')|, M1 = max|t B'|,
#   alpha = min(a_r, max(min Re(tF'), a_r - M3 th0/3)), so that Re(psi - psi(0)) <= -alpha theta^2/2):
#   Re int_main g >= e^{n phi(r)} B(r) sqrt(2 pi/(n a_r)) (1 - eps_M),
#   eps_M = sqrt(a/(2 pi n)) (2 M3/(3 alpha^2) + 2 M1/(alpha B)) + sqrt(n a/(2 pi)) 2 e^{-n a th0^2/2}/(n a th0).
# (2) Rest pieces theta in [th0, pi] (and the mirror image): int_piece |g| <= len W e^{n sup D}; relative to the main
#   term: len W e^{n sup D} sqrt(n a/(2 pi))/B, decreasing in n because sup D < -1/(2 N0) is asserted.
#   Near theta = pi and r ~ 1/3 (|1+3t| ~ 0) the factor (n+2) M/|1-t| is used instead (sup D < -3/(2 N0) asserted).
# (3) Pair arc, for r in [RU1, RU2] (near the tangency): theta in I = [TU1, TU2].  On U = log[RU1,RU2] x I the
#   function D(.; c0) is concave (Hessian certified negative definite) and vanishes with its gradient at the tangency
#   point p* in U, hence D(.; c0) <= 0 on U.  So n D(.; c) <= N0 D(.; c0) + x E on U (E = d_c D >= 0, x <= X_HI).
#   r is split into pieces of width 1e-4; on each, [th_a, th_b] brackets the maximiser theta* (Im F < 0 at th_a,
#   > 0 at th_b).  With beta0 = min Re a on the bracket, gamma >= |t a'(t)| on J = [th_a - tau, th_b + tau]:
#   D(theta* + h) <= D* - beta0 h^2/2 + gamma |h|^3/6 on |h| <= tau, and with W <= (A_B + A1 |h|)(1 + 0.9^N)
#   int_I W e^{nD} <= e^{Delta*} (1+0.9^N) [A_B (sqrt(2pi/(n beta0)) + 2 gamma/(3 n beta'^2)) + 2 A1/(n beta')]
#                     + e^{Delta*} W_I 2 e^{-n beta' tau^2/2}/(n s1),   beta' = beta0 - gamma tau/3,
#   s1 = beta0 tau - gamma tau^2/2 (concavity on I outside |h| <= tau).  Delta* <= f* := max over R x [th_a, th_b] of
#   N0 D(.;c0) + X_HI E, bounded through the strong concavity of f (modulus mu >= N0 lam_U - |X_HI| |H_E|).
# Positivity: 1 - eps_M - 2 (sum of rest pieces + pair terms) > 0 on every box, at n = N0, all terms nonincreasing in n.
#   The M1 term N |rho|^{N-1} (N = n+2) is nonincreasing in N for N >= 1/(-log|rho|); |rho| < RHO_MAX = 0.91 is
#   asserted on every main arc used, so this holds for N >= 11.
# Rounding: every final combination (eps_M, alpha, rest pieces, lambda_U, pair core/side/f*/mu, B0, totals) is evaluated
#   in iv from the enclosure endpoints and read off outward (hi for upper bounds, lo for lower bounds); see qxlib.I.
# Replay: python qp_cert.py  [writes qp_cert.log]
import sys, time
import mpmath as mp
from mpmath import iv
from qxlib import *
from qconst import tangency
mp.mp.dps = 20; iv.dps = 20
TG = tangency()
N0 = 10**5; ETA = mp.mpf('0.3')
C0 = TG['c0']; C1 = TG['c1I']
ETA_I = iv.mpf('0.3')                            # eta = 3/10 exactly (ETA = mp.mpf('0.3') is only its nearest float)
X_LO = lo(C1 - 1 - ETA_I); X_HI = hi(C1 - ETA_I)
assert X_HI < 0
CI = iv.mpf([lo(I(lo(C0)) + I(X_LO)/N0), hi(C0)])          # all c = q/n, n >= N0
C0i = C0
R_LO = mp.mpf('0.0355'); R_HI = mp.mpf('0.9425')
RU1, RU2 = mp.mpf('0.826'), mp.mpf('0.876'); TU1, TU2 = mp.mpf('0.63'), mp.mpf('0.83')
TAU = mp.mpf('0.05'); LAM_T = mp.mpf('0.006'); RHO_MAX = mp.mpf('0.91')
TH0S = [mp.mpf(v) for v in ('1.2', '0.9', '0.7', '0.5', '0.4', '0.3', '0.25', '0.2', '0.16', '0.13', '0.1', '0.08', '0.06', '0.045', '0.035', '0.025', '0.018', '0.013')]
LOG = []
def P_(*a):
    s = ' '.join(str(x) for x in a); print(s, flush=True); LOG.append(s)

# ---------------- coverage of kappa in [0.02, c] ----------------
k_lo = Fk0_real(iv.mpf(R_LO), iv.mpf(CI.a))          # kappa(r, c) decreases in c: worst c is the smallest
k_hi = Fk0_real(iv.mpf(R_HI), iv.mpf(CI.b))
assert hi(k_lo) < mp.mpf('0.02'), k_lo
assert lo(k_hi) > hi(CI), k_hi
P_('coverage: kappa(R_LO, c) <= %s < 0.02,  kappa(R_HI, c) >= %s > c' % (mp.nstr(hi(k_lo), 8), mp.nstr(lo(k_hi), 8)))

def main_arc(R, th0, a_lo, a_hi, B0, NA=16):
    # constants of the main arc |theta| <= th0 on |t| = r, r in R (sigma-coordinates)
    al_dir = mp.inf; M3 = mp.mpf(0); M1 = mp.mpf(0); rh = mp.mpf(0)
    Ni = iv.mpf(N0+2)
    for j in range(NA):
        S = iv.mpf([th0*j/NA, th0*(j+1)/NA])
        T = polar(R, S)
        try: Sg = sig_box(T)
        except ValueError: return None
        if not Sg.real.a > 0: return None
        rr = hi(abs(rho_s(Sg)))
        if rr >= 1: return None
        al_dir = min(al_dir, lo(a_s(Sg, CI).real))
        M3 = max(M3, hi(abs(da_s(Sg, CI))))
        rN = iv.exp((N0+1)*iv.log(I(rr))); rri = I(rr)
        M1 = max(M1, hi(abs(m_s(Sg))*(abs(dA_s(Sg))*(1 + rN*rri) + abs(A_s(Sg))*Ni*rN*abs(drho_s(Sg)))))
        rh = max(rh, rr)
    if not rh < RHO_MAX: return None          # B1: max |rho| on the arc < 0.91, so N |rho|^{N-1} decreases for N >= 11
    alpha = min(a_lo, max(al_dir, lo(I(a_lo) - I(M3)*th0/3)))
    if alpha <= 0: return None
    n = I(N0); aH, aL, al, t0 = I(a_hi), I(a_lo), I(alpha), I(th0)
    eps = hi(iv.sqrt(aH/(2*iv.pi*n))*(2*I(M3)/(3*al**2) + 2*I(M1)/(al*I(B0))) \
             + iv.sqrt(n*aH/(2*iv.pi))*2*iv.exp(-n*aL*t0**2/2)/(n*aL*t0))
    return eps, alpha, M3, M1, rh

def rest(R, ta, tb, a_hi, B0, budget, stat, depth_max=14):
    # sum over theta-pieces in [ta, tb] of len W e^{N0 sup D} sqrt(N0 a/(2 pi))/B   (one half of the circle)
    rm = iv.mpf((lo(R)+hi(R))/2)
    total = mp.mpf(0); worstD = -mp.inf
    g8 = grid(ta, tb, 8); stack = [(g8[j], g8[j+1], 0) for j in range(8)]
    fac = iv.sqrt(N0*I(a_hi)/(2*iv.pi))/I(B0)
    lim1 = lo(I(-1)/(2*N0)); lim3 = lo(I(-3)/(2*N0))     # <= -1/(2 N0), <= -3/(2 N0)
    while stack:
        a, b, d = stack.pop()
        TH = iv.mpf([a, b]); thm = iv.mpf((a+b)/2)
        Dh = D_upper_s(R, TH, C0i, rm, thm)
        C = iv.cos(TH)
        W = W_path(R, C, N0 + 2)
        if W is not None:
            lim = lim1
            contrib = hi((I(b)-I(a))*I(W)*iv.exp(N0*I(Dh))*fac) if Dh < 0 else mp.inf
        else:
            lim = lim3
            contrib = hi((I(b)-I(a))*(N0+2)*I(W_path_n2(R, C))*iv.exp(N0*I(Dh))*fac) if Dh < 0 else mp.inf
        stat['pieces'] += 1
        if (contrib > budget*(b-a) or Dh >= lim) and d < depth_max:
            m = (a+b)/2; stack.append((a, m, d+1)); stack.append((m, b, d+1)); continue
        if Dh >= lim: return None, Dh
        total = hi(I(total) + I(contrib)); worstD = max(worstD, Dh)
    return total, worstD

# ---------------- U: concavity of D(.; c0) near the tangency ----------------
def cert_U(nr=12, nt=16):
    lamU = mp.inf; nbox = 0
    us = grid(lo(iv.log(I(RU1))), hi(iv.log(I(RU2))), nr)       # [us_0, us_nr] contains [log RU1, log RU2]
    ts = grid(TU1, TU2, nt)
    stack = [(us[i], us[i+1], ts[j], ts[j+1]) for i in range(nr) for j in range(nt)]
    while stack:
        u1, u2, t1, t2 = stack.pop(); nbox += 1
        R = iv.exp(iv.mpf([u1, u2])); TH = iv.mpf([t1, t2])
        ar = a_s(sig_real(R), C0i)
        T = polar(R, TH); Sg = sig_box(T); assert Sg.real.a > mp.mpf('0.105')   # principal branch, D smooth on U
        assert hi(abs(rho_s(Sg))) < mp.mpf('0.9')
        a = a_s(Sg, C0i)
        h11 = a.real - ar; h22 = -a.real; h12 = -a.imag
        ok = hi(h11) < 0 and hi(h22) < 0 and lo(h11*h22) > hi(h12*h12)
        if ok:
            p, s, m = -hi(h11), -hi(h22), absmax(h12)
            lam = lo((I(p)+I(s))/2 - iv.sqrt(((I(p)-I(s))/2)**2 + I(m)**2))
        if not ok or lam < LAM_T:
            assert u2 - u1 > mp.mpf('1e-6'), (u1, u2, t1, t2)
            um, tm = (u1+u2)/2, (t1+t2)/2
            stack += [(u1, um, t1, tm), (um, u2, t1, tm), (u1, um, tm, t2), (um, u2, tm, t2)]; continue
        lamU = min(lamU, lam)
    P_('  U: %d boxes' % nbox)
    # the tangency point p* = (log t_r, arg t_c) lies in U
    th_c = iv.atan2(TG['y'], TG['x'])
    assert RU1 < lo(TG['tr']) and hi(TG['tr']) < RU2 and TU1 < lo(th_c) and hi(th_c) < TU2
    return lamU

def DE_point(r, th):
    # D(.; c0), E and their (u, theta)-gradients at a point (thin intervals); principal branch
    t = polar(r, th)
    G, rho = Fk0(t, C0i); Gr = Fk0_real(r, C0i)
    s = csq((1-t)*(1+3*t)); L = ((1-t)+s)/2
    sr = iv.sqrt((1-r)*(1+3*r)); Lr = ((1-r)+sr)/2
    E = iv.log(abs(1-t)) - iv.log(1-r)
    D = iv.log(abs(L)) - iv.log(Lr) - (1-C0i)*E
    T1 = t/(1-t); T1r = r/(1-r)
    return D, (G.real - Gr, -G.imag), E, (-T1.real + T1r, T1.imag)

def pair(R, a_hi, B0, lamU, stat, wR=mp.mpf('1e-4')):
    # pair-arc relative contribution (one half of the circle).  R is split into pieces Ri; on each piece the maximiser
    # theta*(r) of D(r, .; c) on I is bracketed by [tha_i, thb_i] (Im F < 0 at tha_i, > 0 at thb_i, all r in Ri, c in CI).
    c0m = lo(C0)
    f = lambda r, th: mp.log(abs(((1-r*mp.expj(th)) + mp.sqrt((1-r*mp.expj(th))*(1+3*r*mp.expj(th))))/2)) \
                   - (1-c0m)*mp.log(abs(1-r*mp.expj(th)))
    nR = max(1, int(mp.ceil((hi(R)-lo(R))/wR)))
    gR = grid(lo(R), hi(R), nR); Rs = [iv.mpf([gR[i], gR[i+1]]) for i in range(nR)]
    def scan(Ri, t1, t2, nb):
        bmin = mp.inf; gmax = mp.mpf(0); Amax = mp.mpf(0); A1 = mp.mpf(0); Wmax = mp.mpf(0)
        gt = grid(t1, t2, nb)
        for j in range(nb):
            TH = iv.mpf([gt[j], gt[j+1]])
            aa, Sg = a_mv(Ri, TH, CI); assert Sg.real.a > 0
            bmin = min(bmin, lo(aa.real)); gmax = max(gmax, hi(abs(da_s(Sg, CI))))
            Amax = max(Amax, hi(abs(A_s(Sg)))); A1 = max(A1, hi(abs(m_s(Sg)*dA_s(Sg))))
            Wmax = max(Wmax, W_path(Ri, iv.cos(TH), N0+2))
        return bmin, gmax, Amax, A1, Wmax
    b0 = mp.inf; gam = mp.mpf(0); AB = mp.mpf(0); A1 = mp.mpf(0); WI = mp.mpf(0); bI = mp.inf
    tha_all, thb_all = mp.inf, -mp.inf
    guess = mp.mpf('0.72')
    for Ri in Rs:
        rm = (lo(Ri)+hi(Ri))/2
        thm = mp.findroot(lambda th: mp.diff(lambda x: f(rm, x), th), guess); guess = thm
        for dl in (mp.mpf('0.0005'), mp.mpf('0.001'), mp.mpf('0.002'), mp.mpf('0.004'), mp.mpf('0.008')):
            tha, thb = thm - dl, thm + dl
            if hi(G_s(sig_box(polar(Ri, iv.mpf(tha))), CI).imag) < 0 and lo(G_s(sig_box(polar(Ri, iv.mpf(thb))), CI).imag) > 0: break
        else:
            return None
        Ja, Jb = lo(I(tha) - TAU), hi(I(thb) + TAU)     # J = [Ja, Jb] contains [tha - tau, thb + tau]
        assert TU1 < Ja and Jb < TU2
        tha_all = min(tha_all, tha); thb_all = max(thb_all, thb)
        x0, _, x2, _, _ = scan(Ri, tha, thb, 4); b0 = min(b0, x0); AB = max(AB, x2)
        _, x1, _, x3, x4 = scan(Ri, Ja, Jb, 20); gam = max(gam, x1); A1 = max(A1, x3); WI = max(WI, x4)
        y0, _, _, _, y4 = scan(Ri, TU1, Ja, 6); z0, _, _, _, z4 = scan(Ri, Jb, TU2, 6)
        bI = min(bI, y0, z0); WI = max(WI, y4, z4)
    tha, thb = tha_all, thb_all
    b0i, gi_, ti = I(b0), I(gam), I(TAU)
    bJ = lo(b0i - gi_*ti/3); s1 = lo(b0i*ti - gi_*ti**2/2)
    bI = min(bI, lo(b0i - gi_*(ti + iv.mpf('0.016'))))
    assert bI > 0 and bJ > 0 and s1 > 0
    rN = iv.exp((N0+1)*iv.log(iv.mpf('0.9')))   # |rho| < 0.9 on U (checked in cert_U)
    # f* via strong concavity on the box log R x [tha, thb], expanded at the point p0 = (log r0, thc)
    um = (mp.log(lo(R)) + mp.log(hi(R)))/2; r0 = mp.exp(um); thc = (tha+thb)/2
    L0 = iv.log(I(r0))
    du = max(hi(L0 - iv.log(I(lo(R)))), hi(iv.log(I(hi(R))) - L0))     # |log r - log r0| <= du on R
    dt = max(hi(I(thc) - I(tha)), hi(I(thb) - I(thc)))                  # |theta - thc| <= dt on [tha, thb]
    T = polar(R, iv.mpf([TU1, TU2]))
    HE = hi(I(hi(abs(T/(1-T)**2))) + I(hi(R/(1-R)**2)))
    mu = lo(N0*I(lamU) - abs(I(X_HI))*I(HE))
    assert mu > 0
    D, gD, E, gE = DE_point(I(r0), I(thc))
    XH = I(X_HI); mui = I(mu)
    fst = N0*D + XH*E
    for gi, de in ((N0*gD[0] + XH*gE[0], du), (N0*gD[1] + XH*gE[1], dt)):
        gg = I(absmax(gi)); dei = I(de)
        # max over |h| <= de of gg h - mu h^2/2: gg^2/(2 mu) always; gg de - mu de^2/2 once gg/mu > de is certain
        fst = fst + (gg**2/(2*mui) if not lo(gg/mui) > de else gg*dei - mui*dei**2/2)
    fstar = hi(fst)
    n = I(N0); aH, B0i, bJi, s1i, ef = I(a_hi), I(B0), I(bJ), I(s1), iv.exp(I(fstar))
    core = hi((1+rN)/B0i*(I(AB)*(iv.sqrt(aH/b0i) + 2*gi_/(3*bJi**2)*iv.sqrt(aH/(2*iv.pi*n))) + I(A1)*2/bJi*iv.sqrt(aH/(2*iv.pi*n)))*ef)
    side = hi(I(WI)/B0i*iv.sqrt(n*aH/(2*iv.pi))*2*iv.exp(-n*bJi*ti**2/2)/(n*s1i)*ef)
    stat['fstar'] = max(stat.get('fstar', -mp.inf), fstar)
    return hi(I(core) + I(side)), core, side, fstar, b0, tha, thb

def real_line(R, w=mp.mpf('2e-4')):
    # a_r = r F'(r) over R (hull over sub-intervals of width <= w), and a lower bound of B(r) = A_I(r)(1 - rho^N)
    nb = max(1, int(mp.ceil((hi(R)-lo(R))/w))); a_lo = mp.inf; a_hi = -mp.inf
    gR = grid(lo(R), hi(R), nb)
    for i in range(nb):
        Ri = iv.mpf([gR[i], gR[i+1]])
        a = a_s(sig_real(Ri), CI); a_lo = min(a_lo, lo(a)); a_hi = max(a_hi, hi(a))
    assert a_lo > 0
    S = sig_real(R)
    rr = hi((S-1)/(S+1)); assert rr < 1                       # |rho| = (sigma-1)/(sigma+1) on the real axis
    B0 = lo(I(lo(A_s(iv.mpf(lo(S)))))*(1 - iv.exp((N0+2)*iv.log(I(rr)))))   # A_I increasing in sigma > 1
    return a_lo, a_hi, B0

def cert_box(R, lamU, stat):
    a_lo, a_hi, B0 = real_line(R)
    paired = RU1 <= lo(R) and hi(R) <= RU2
    best = None
    if paired:
        pr = pair(R, a_hi, B0, lamU, stat)
        if pr is None: return None
        r2, w2 = rest(R, TU2, PI_HI, a_hi, B0, mp.mpf('0.01'), stat)
        if r2 is None: return None
    for th0 in TH0S:
        if paired and th0 > TU1 - mp.mpf('0.05'): continue
        m = main_arc(R, th0, a_lo, a_hi, B0)
        if m is None: continue
        eps = m[0]
        if eps > mp.mpf('0.6') or (best is not None and eps > best['tot']): continue
        if paired:
            r1, w1 = rest(R, th0, TU1, a_hi, B0, mp.mpf('0.01'), stat)
            if r1 is None: continue
            tot = hi(I(eps) + 2*(I(r1) + I(r2) + I(pr[0]))); wD = max(w1, w2)
            det = 'eps_M=%s pair=%s (core %s, f*=%s, beta_0=%s) rest=%s' % (mp.nstr(eps, 4), mp.nstr(2*pr[0], 5), mp.nstr(2*pr[1], 5), mp.nstr(pr[3], 5), mp.nstr(pr[4], 4), mp.nstr(2*(r1+r2), 3))
        else:
            r1, w1 = rest(R, th0, PI_HI, a_hi, B0, mp.mpf('0.02'), stat)
            if r1 is None: continue
            tot = hi(I(eps) + 2*I(r1)); wD = w1
            det = 'eps_M=%s rest=%s' % (mp.nstr(eps, 4), mp.nstr(2*r1, 3))
        if tot < 1 and (best is None or tot < best['tot']):
            best = dict(th0=th0, tot=tot, det=det, wD=wD, a=(a_lo, a_hi), rh=m[4])
            if not paired and tot < mp.mpf('0.7'): break
    return best

if __name__ == '__main__':
    t0 = time.time()
    lo_r = mp.mpf(sys.argv[1]) if len(sys.argv) > 1 else R_LO
    hi_r = mp.mpf(sys.argv[2]) if len(sys.argv) > 2 else R_HI
    lamU = cert_U() if (lo_r < RU2 and hi_r > RU1) else None
    if lamU is not None: P_('U = [%s, %s] x [%s, %s]: D(.; c0) concave, lambda_min(-Hess) >= %s; tangency point inside' % (RU1, RU2, TU1, TU2, mp.nstr(lamU, 5)))
    stat = {'pieces': 0, 'boxes': 0}
    breaks = sorted(set([lo_r, hi_r] + [b for b in (RU1, RU2) if lo_r < b < hi_r]))
    worst = mp.mpf(0); rhmax = mp.mpf(0); wmax = mp.mpf(0); wmin = mp.inf
    for s1, s2 in zip(breaks, breaks[1:]):
        w0 = mp.mpf('0.001') if RU1 <= s1 < RU2 else mp.mpf('0.01')
        nb = int(mp.ceil((s2 - s1)/w0)); gs = grid(s1, s2, nb); stack = [(gs[i], gs[i+1]) for i in range(nb)][::-1]
        while stack:
            a, b = stack.pop()
            R = iv.mpf([a, b]); stat['boxes'] += 1
            res = cert_box(R, lamU, stat)
            if res is None:
                assert b - a > mp.mpf('1e-5'), 'box [%s, %s] fails' % (a, b)
                m = (a+b)/2; stack.append((m, b)); stack.append((a, m)); continue
            worst = max(worst, res['tot']); rhmax = max(rhmax, res['rh']); wmax = max(wmax, b - a); wmin = min(wmin, b - a)
            P_('r in [%s, %s]: th0=%s total=%s  %s  sup D(rest)=%s' % (mp.nstr(a, 7), mp.nstr(b, 7), res['th0'], mp.nstr(res['tot'], 5), res['det'], mp.nstr(res['wD'], 4)))
    P_('main arcs: max |rho| <= %s < %s (so N |rho|^{N-1} is nonincreasing for N >= 11);  r-box widths in [%s, %s]' % (mp.nstr(rhmax, 6), RHO_MAX, mp.nstr(wmin, 4), mp.nstr(wmax, 4)))
    P_('QP: r in [%s, %s] certified, %d boxes, %d pieces, worst total %s < 1, %.0f s' % (lo_r, hi_r, stat['boxes'], stat['pieces'], mp.nstr(worst, 6), time.time()-t0))
    if lo_r == R_LO and hi_r == R_HI:
        open('qp_cert.log', 'w').write('\n'.join(LOG) + '\n')
