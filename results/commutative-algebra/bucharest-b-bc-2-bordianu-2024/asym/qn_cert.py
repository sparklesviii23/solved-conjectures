# (QN1), (QN2) of proof_part1_all_n.md, explicit for every n >= N0 = 10^5: one negative coefficient.
#   (QN1) X = S/I, q = a(n-3) + 3;  (QN2) X = S/J, q = a(n-4) + 3;   a(m) = floor(c0 m + c1^{S/I} - ETA), ETA = 0.3.
#   Then x = q - c0 n lies in (x_lo, x_hi] (computed below), and some k = floor(kappa* n) + j, 0 <= j < LPH, has
#   beta^q_k(X_n) < 0.
#
# Contour: the circle |t| = R := |t_c(c, kappa)| (c = q/n, kappa = k/n), which passes through the complex saddle t_c.
#   Parameter box: c in c0 + [min(x_lo,0), max(x_hi,0)]/N0,  kappa in [kappa* - 1/N0, kappa* + (LPH-1)/N0].
#   sigma_c is enclosed by a parametric Krawczyk test in sigma = sqrt((1+3t)/(1-t)) (F is rational in sigma).
# (a) pair arcs |theta -+ theta_c| <= TAU: explicit complex Laplace (as r4x_ideal.py Lemma 5x):
#     int_{pair+} g = Z'(1 + e),  Z' = e^{n psi(theta_c)} B_c sqrt(2 pi/(n a_c)),  |e| <= eps_Z.
# (b) main arc |theta| <= th0, modulus bound: Re psi(theta) - psi(0) <= -alpha_m theta^2/2, so
#     |int_main g| <= e^{n phi(R)} W_m sqrt(2 pi/(n alpha_m)).
# (c) rest: |g| <= e^{n phi(R)} e^{n D(R, theta; c)} W  (D as in qp_cert.py, kappa-free on |t| = R).
# With D_c* := Re phi(t_c) - phi(R) = G - (phi(R) - phi(t_r)):  n D_c* >= F_c x - Q/n (Taylor at the tangency point,
#   G = G_kappa = 0, G_c = F_c there; Hessian bounds on the box; phi(R) - phi(t_r) <= a_max G_kappa^2/2).
# gamma_k < 0 as soon as  eps_Z + [main + rest]/(2|Z'|) < -cos(psi_k),  psi_k = arg Z'.
# Phase: psi_{k0+j} - psi_{k0} = -2 pi theta_Q j + drift_j, |drift_j| <= (A_k j(j+1)/2 + j(A_c |x| + D_ph))/n;
#   the LPH points {j theta_Q} leave no gap > g, so some j has cos psi <= -cos(pi g + drift).
# |rho| < RHO_MAX = 0.91 is asserted on the pair arcs, so the M1 terms N |rho|^{N-1} (path, N = n+2) and n |rho|^{n-1}
#   (cycle) are nonincreasing for n >= 11.
# Rounding: the final combinations (x range, parameter box, Q, lE, B_c, eps_Z, main, rest, drift, gap, cos) are evaluated
#   in iv from the enclosure endpoints and read off outward (hi for upper bounds, lo for lower bounds); see qxlib.I.
# Replay: python qn_cert.py   [writes qn_cert.log]
import mpmath as mp
from mpmath import iv
from qxlib import *
from qconst import tangency
mp.mp.dps = 25; iv.dps = 25
TG = tangency()
N0 = 10**5; ETA = iv.mpf('0.3'); LPH = 9; TAU = mp.mpf('0.06'); RHO_MAX = mp.mpf('0.91')   # eta = 3/10, enclosed
C0, KS, C1I, C1J, FC, THQ = TG['c0'], TG['ks'], TG['c1I'], TG['c1J'], TG['Fc'], TG['thQ']
LOG = []
def P_(*a):
    s = ' '.join(str(x) for x in a); print(s, flush=True); LOG.append(s)

def maxgap(L):
    pts = []
    for j in range(L):
        x = j*THQ; fl = mp.floor(lo(x)); assert fl == mp.floor(hi(x)); pts.append(x - iv.mpf(fl))
    pts.sort(key=lambda z: z.a)
    for u, v in zip(pts, pts[1:]): assert u.b < v.a
    return max([hi(I(hi(v)) - I(lo(u))) for u, v in zip(pts, pts[1:])] + [hi(1 + I(hi(pts[0])) - I(lo(pts[-1])))])

def Fsig(S, c, k): return G_s(S, c) - k
def Fsig_d(S, c): return ((2-4*c)*S - 1 + 3/(S*S))/8

def krawczyk_sigma(CB, KB, sm, rad):
    Y = 1/Fsig_d(sm, mp.mpf(lo(CB) + hi(CB))/2)
    Yi = iv.mpc(iv.mpf(Y.real), iv.mpf(Y.imag)); smi = iv.mpc(iv.mpf(sm.real), iv.mpf(sm.imag))
    S = iv.mpc(iv.mpf([sm.real-rad, sm.real+rad]), iv.mpf([sm.imag-rad, sm.imag+rad]))
    K = smi - Yi*Fsig(smi, CB, KB) + (1 - Yi*Fsig_d(S, CB))*(S - smi)
    ok = K.real.a > S.real.a and K.real.b < S.real.b and K.imag.a > S.imag.a and K.imag.b < S.imag.b
    return ok, K

def run(name, X, x_lo, x_hi, c1):
    xm = max(abs(x_lo), abs(x_hi))
    CB = iv.mpf([lo(I(lo(C0)) + I(min(x_lo, 0))/N0), hi(I(hi(C0)) + I(max(x_hi, 0))/N0)])
    KB = iv.mpf([lo(I(lo(KS)) - I(1)/N0), hi(I(hi(KS)) + I(LPH-1)/N0)])
    Lk = max(1, LPH-1)
    # complex saddle
    with mp.workdps(30):
        sm = mp.sqrt(-3 + 4/(1 - mp.mpc(lo(TG['x']), lo(TG['y']))))
    ok, Sc = krawczyk_sigma(CB, KB, sm, mp.mpf('3e-3')); assert ok, 'Krawczyk (sigma_c) failed'
    for _ in range(4):     # contraction: Krawczyk again on the enclosure (the root stays inside each new box)
        sm = mp.mpc((lo(Sc.real)+hi(Sc.real))/2, (lo(Sc.imag)+hi(Sc.imag))/2)
        rad = max(hi(Sc.real)-lo(Sc.real), hi(Sc.imag)-lo(Sc.imag))*mp.mpf('0.6')
        ok2, K2 = krawczyk_sigma(CB, KB, sm, rad)
        if not ok2: break
        Sc = K2
    assert Sc.real.a > 0
    T = 1 - 4/(Sc*Sc + 3)
    # real saddle: sigma_r in [s1, s2]
    sr = mp.sqrt(-3 + 4/(1 - lo(TG['tr'])))
    s1, s2 = iv.mpf(sr - mp.mpf('1e-2')), iv.mpf(sr + mp.mpf('1e-2'))
    assert hi(Fsig(s1, CB, KB)) < 0 and lo(Fsig(s2, CB, KB)) > 0
    Sr = iv.mpf([lo(s1), hi(s2)]); assert lo(Fsig_d(Sr, CB)) > 0       # unique real root in [s1, s2]
    Tr = 1 - 4/(Sr*Sr + 3)
    ac = a_s(Sc, CB); ar = a_s(Sr, CB)
    assert lo(ac.real) > 0 and lo(ar) > 0
    # Hessian of the saddle gap G on the box
    Gkk = -(1/ac).real + 1/ar
    Gck = -(T/((1-T)*ac)).real + Tr/((1-Tr)*ar)
    Gcc = -(T*T/((1-T)**2*ac)).real + Tr*Tr/((1-Tr)**2*ar)
    Hkk, Hck, Hcc = absmax(Gkk), absmax(Gck), absmax(Gcc)
    RH = abs(T); RHull = hull(RH, Tr)
    amax = hi(a_s(sig_real(RHull), CB))
    Hkki, Hcki, Hcci, xmi, Lki = I(Hkk), I(Hck), I(Hcc), I(xm), I(Lk)
    Q = hi((Hcci*xmi**2 + 2*Hcki*xmi*Lki + Hkki*Lki**2)/2 + I(amax)*(Hkki*Lki + Hcki*xmi)**2/2)
    Fc = lo(FC)
    lE = hi(-FC*iv.mpf(x_lo) + I(Q)/N0)           # log e^{-n D_c*} <= lE  (worst x = x_lo)
    # amplitude at t_c
    rc = hi(abs(rho_s(Sc))); assert rc < 1
    if X == 'I':
        Bc = lo(I(lo(abs(A_s(Sc))))*(1 - iv.exp((N0+2)*iv.log(I(rc)))))
    else:
        Bc = lo(1 - iv.exp(N0*iv.log(I(rc))))
    # (a) pair arc
    NA = 32; alpha_dir = mp.inf; M3 = mp.mpf(0); M1 = mp.mpf(0); rpair = mp.mpf(0)
    thc = iv.atan2(T.imag, T.real)
    for j in range(NA):
        S = iv.mpf([-TAU + 2*TAU*j/NA, -TAU + 2*TAU*(j+1)/NA])
        aa, SA = a_mv(RH, thc + S, CB); assert SA.real.a > 0        # covers t_c e^{is}, s in S, all parameters
        alpha_dir = min(alpha_dir, lo(aa.real)); M3 = max(M3, hi(abs(da_s(SA, CB))))
        rr = hi(abs(rho_s(SA))); assert rr < RHO_MAX     # B1: N |rho|^{N-1} nonincreasing for N >= 11
        rpair = max(rpair, rr)
        if X == 'I':     # B = A_I (1 - rho^N), N = n+2:  |dB| <= |dA_I|(1 + |rho|^N) + |A_I| N |rho|^{N-1} |drho|
            rN = iv.exp((N0+1)*iv.log(I(rr))); Ni = iv.mpf(N0+2)
            M1 = max(M1, hi(abs(m_s(SA))*(abs(dA_s(SA))*(1 + rN) + abs(A_s(SA))*Ni*rN*abs(drho_s(SA)))))
        else:            # B = 1 + rho^n:  |dB| <= n |rho|^{n-1} |drho|
            rN = iv.exp((N0-1)*iv.log(I(rr))); Ni = iv.mpf(N0)
            M1 = max(M1, hi(abs(m_s(SA))*Ni*rN*abs(drho_s(SA))))
    alpha = min(lo(ac.real), max(alpha_dir, lo(I(lo(ac.real)) - I(M3)*TAU/3))); assert alpha > 0
    acb = hi(abs(ac)); n = I(N0)
    acbi, ali, M3i, M1i, Bci, Ti = I(acb), I(alpha), I(M3), I(M1), I(Bc), I(TAU)
    epsZ = hi(iv.sqrt(acbi/(2*iv.pi*n))*(2*M3i/(3*ali**2) + 2*M1i/(ali*Bci)) \
              + iv.sqrt(n*acbi/(2*iv.pi))*2*iv.exp(-n*ali*Ti**2/2)/(n*ali*Ti))
    assert lo(n*ali*Ti**2/2) > 1
    # (b) main arc on radius R, modulus bound; choose th0
    aR = a_s(sig_real(RH), CB); aR_lo = lo(aR); assert aR_lo > 0
    best = None
    for th0 in [mp.mpf(v) for v in ('0.3', '0.25', '0.2', '0.16', '0.13', '0.1', '0.08', '0.06', '0.045', '0.035', '0.025')]:
        if th0 > lo(thc) - TAU - mp.mpf('0.05'): continue
        al = mp.inf; M3m = mp.mpf(0); Wm = mp.mpf(0); okm = True
        gm = grid(mp.mpf(0), th0, 32)
        for j in range(32):
            S = iv.mpf([gm[j], gm[j+1]])
            try: aa, SA = a_mv(RH, S, CB)
            except ValueError: okm = False; break
            al = min(al, lo(aa.real)); M3m = max(M3m, hi(abs(da_s(SA, CB))))
            rr = hi(abs(rho_s(SA))); assert rr < 1
            Wm = max(Wm, hi(I(hi(abs(A_s(SA))))*(1 + iv.exp((N0+2)*iv.log(I(rr))))) if X == 'I' else hi(1 + iv.exp(N0*iv.log(I(rr)))))
        if not okm: continue
        alm = min(aR_lo, max(al, lo(I(aR_lo) - I(M3m)*th0/3)))
        if alm <= 0: continue
        main = hi(I(Wm)/(2*Bci)*iv.sqrt(acbi/I(alm))*iv.exp(I(lE)))
        # (c) rest pieces, both halves
        restsum = mp.mpf(0); worstD = -mp.inf
        fac = iv.sqrt(n*acbi/(2*iv.pi))/(2*Bci)*iv.exp(I(lE))
        lim1 = lo(I(-1)/(2*N0)); lim3 = lo(I(-3)/(2*N0))
        stack = []
        # the pair arcs cover [lo(thc) - TAU, hi(thc) + TAU] (outward); the rest pieces overlap them
        for (a_, b_) in ((th0, hi(thc) - TAU), (lo(thc) + TAU, PI_HI)):
            g16 = grid(a_, b_, 16); stack += [(g16[i], g16[i+1], 0) for i in range(16)]
        okr = True
        while stack:
            a_, b_, d = stack.pop()
            TH = iv.mpf([a_, b_]); C = iv.cos(TH)
            Dh = D_upper_s(RH, TH, CB, iv.mpf((lo(RH)+hi(RH))/2), iv.mpf((a_+b_)/2))
            if X == 'I':
                W = W_path(RH, C, N0+2)
                if W is None: W = hi((N0+2)*I(W_path_n2(RH, C))); lim = lim3
                else: lim = lim1
            else:
                W = W_cyc(RH, C, N0); lim = lim1
            contrib = hi(2*(I(b_)-I(a_))*I(W)*iv.exp(n*I(Dh))*fac) if Dh < 0 else mp.inf
            if (Dh >= lim or contrib > mp.mpf('0.002')*(b_-a_)) and d < 12:
                m_ = (a_+b_)/2; stack += [(a_, m_, d+1), (m_, b_, d+1)]; continue
            if Dh >= lim: okr = False; break
            restsum = hi(I(restsum) + I(contrib)); worstD = max(worstD, Dh)
        if not okr: continue
        tot = hi(I(epsZ) + I(main) + I(restsum))
        if best is None or tot < best[0]: best = (tot, th0, main, restsum, worstD)
    assert best is not None
    tot, th0, main, restsum, worstD = best
    # phase drift
    Ak = absmax((1/ac).imag); Ac = absmax((T/((1-T)*ac)).imag)
    if X == 'I':
        dlB = m_s(Sc)*dA_s(Sc)/A_s(Sc)
        tinyB = hi((N0+2)*iv.exp((N0+1)*iv.log(I(rc)))*I(hi(abs(m_s(Sc)*drho_s(Sc))))/(1 - iv.exp((N0+2)*iv.log(I(rc)))))
    else:
        dlB = iv.mpc(0, 0)
        tinyB = hi(N0*iv.exp((N0-1)*iv.log(I(rc)))*I(hi(abs(m_s(Sc)*drho_s(Sc))))/(1 - iv.exp(N0*iv.log(I(rc)))))
    Dph = hi(I(absmax((dlB/ac).imag)) + I(tinyB)/I(lo(abs(ac))) + I(absmax((da_s(Sc, CB)/ac/ac).imag))/2)
    jm = LPH - 1
    drift = hi((I(Ak)*jm*(jm+1)/2 + jm*(I(Ac)*xmi + I(Dph)))/n)
    g = maxgap(LPH)
    arg = iv.pi*I(g) + I(drift); assert hi(arg) < hi(iv.pi)/2       # cos decreasing on [0, pi/2]
    cosb = lo(iv.cos(arg))
    P_('%s (S/%s): x in (%s, %s], c in [%s, %s], kappa in [%s, %s]' % (name, X, mp.nstr(x_lo, 6), mp.nstr(x_hi, 6), mp.nstr(lo(CB), 10), mp.nstr(hi(CB), 10), mp.nstr(lo(KB), 10), mp.nstr(hi(KB), 10)))
    P_('   |t_c| in [%s, %s], a_c = %s, Re a_c >= %s, G-Hessian |G_kk|,|G_ck|,|G_cc| <= %s, %s, %s, Q = %s' % (mp.nstr(lo(RH), 8), mp.nstr(hi(RH), 8), mp.nstr(ac.real.a, 5) + '+' + mp.nstr(ac.imag.a, 5) + 'i', mp.nstr(lo(ac.real), 5), mp.nstr(Hkk, 4), mp.nstr(Hck, 4), mp.nstr(Hcc, 4), mp.nstr(Q, 4)))
    P_('   pair arc tau = %s: alpha >= %s, M3 <= %s, M1 <= %s, max |rho| <= %s < %s, eps_Z <= %s' % (TAU, mp.nstr(alpha, 4), mp.nstr(M3, 4), mp.nstr(M1, 4), mp.nstr(rpair, 4), RHO_MAX, mp.nstr(epsZ, 5)))
    P_('   main arc th0 = %s: (main)/(2|Z\'|) <= %s;  rest/(2|Z\'|) <= %s (sup D on rest <= %s)' % (th0, mp.nstr(main, 5), mp.nstr(restsum, 4), mp.nstr(worstD, 4)))
    P_('   phase: L = %d, max gap g <= %s, A_k <= %s, A_c <= %s, D <= %s, drift <= %s, cos(pi g + drift) >= %s' % (LPH, mp.nstr(g, 6), mp.nstr(Ak, 4), mp.nstr(Ac, 4), mp.nstr(Dph, 4), mp.nstr(drift, 3), mp.nstr(cosb, 6)))
    P_('   total %s < %s: %s' % (mp.nstr(tot, 6), mp.nstr(cosb, 6), tot < cosb))
    assert tot < cosb
    return lo(I(cosb) - I(tot))

if __name__ == '__main__':
    c0l, c0h = lo(C0), hi(C0)
    # x = q - c0 n in (c1 + 2 - j c0 - eta, c1 + 3 - j c0 - eta], j = 3 (QN1), 4 (QN2); end points outward
    m1 = run('QN1', 'I', lo(C1I + 2 - 3*C0 - ETA), hi(C1I + 3 - 3*C0 - ETA), C1I)
    m2 = run('QN2', 'J', lo(C1I + 2 - 4*C0 - ETA), hi(C1I + 3 - 4*C0 - ETA), C1J)
    P_('qn_cert: OK (margins %s, %s)' % (mp.nstr(m1, 4), mp.nstr(m2, 4)))
    open('qn_cert.log', 'w').write('\n'.join(LOG) + '\n')
