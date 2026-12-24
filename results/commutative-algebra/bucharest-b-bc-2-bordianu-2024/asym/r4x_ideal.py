# Explicit version of the local saddle lemma (B-BC-3/proof_H.md, Lemma 5) for the ideals I_n, J_n, and the
# explicit inequalities (P_I), (P_J) [region R4] and (N_I), (N_J) [one negative coefficient] of
# B-BC-2/proof_all_n.md, valid for all n >= NMIN = 10^5 and all q with |q - c0 n| <= 3.
#
# Set-up (proof_H.md (1.3)): gamma_k = (2 pi)^{-1} int e^{n psi(theta)} B(theta) d theta on |t| = r = |t_c|,
#   psi(theta) = phi(r e^{i theta}; c, kappa),  B = A_X (1 -/+ rho^N),  c = q/n, kappa = k/n,
#   psi' = i F(t), psi'' = -t F'(t), psi''' = -i t (F'(t) + t F''(t)),  F = t phi'.
# Main term Z = (2 pi)^{-1} e^{n psi(theta_c)} B(theta_c) sqrt(2 pi / (n a)),  a = t_c F'(t_c),  Re a > 0.
# Arc |s| <= tau (s = theta - theta_c): with alpha = min Re(t F') on the arc, M3 = max|psi'''|, M1 = max|dB/dtheta|,
#   |int_arc - B(theta_c) sqrt(2 pi/(n a))| <= |B(theta_c)| 2 M3/(3 n alpha^2) + 2 M1/(n alpha)
#                                            + |B(theta_c)| 2 e^{-n alpha tau^2/2}/(n alpha tau),
# so the relative error is eps_arc(n) = sqrt(|a|/(2 pi n)) [2 M3/(3 alpha^2) + 2 M1/(alpha |B|)] + tail(n).
# Off the two arcs (Lemma 3 of proof_H.md, concavity of f(cos theta) = log|p|^2, -f'' >= M_q):
#   |p r^{-k}| <= |p(t_c) r^{-k}| exp(|f'(c1)| nu/2 - M_q nu^2/4)  (needs M_q nu >= |f'(c1)|),
#   so off-arc / |Z| <= eps_off(n) = sqrt(2 pi n |a|) exp(|f'| nu/2 - M_q nu^2/4),
#   f'(c1) = 2 d/dc log|B| (the n-part vanishes at the saddle), |f'| <= 2 M1/(|B| sin theta_c).
# Hence |gamma_k - 2 Re Z_k| <= 2 |Z_k| eps_tot,  eps_tot = eps_arc + eps_off/2.        (Lemma 5x)
# Envelope: log(2|Z_k|/C(m+k-1,k)) = n G + L_X + log|1 -/+ rho^N(t_c)| - theta_S (Robbins), G = Re phi(t_c) - h0,
#   L_X = log(2|A_X(t_c)|/(sqrt|a| amp0)),  L_X(c0,kappa*) = -F_c c1^X.  Taylor about the tangency point
#   (G = G_kappa = 0, G_c = F_c there) with interval bounds on second derivatives and on grad L_X.
# All quantities are enclosed with outward-rounded interval arithmetic (mpmath.iv) on 400 kappa-boxes covering
# |kappa - kappa*| <= 0.0301, c in [c0 - 3e-5, c0 + 3e-5], and 16 sub-arcs.
# Replay: python r4x_ideal.py        (writes r4x_ideal.log; about 1-2 min)
import sys
from tlib import *
mp.mp.dps = 30; iv.dps = 30
NMIN = 10**5
# certified enclosures from krawczyk.py (this folder) -- containment asserted below
C0 = iv.mpf(['0.784240817821717608645460823553078613435913218', '0.784240817821717608645460823553078613436143007'])
KS = iv.mpf(['0.239554204162429055669568269327818428061951051', '0.239554204162429055669568269327818428062519483'])
TH = iv.mpf(['0.267642277984266212543074143188080037870989651', '0.267642277984266212543074143188080037871736014'])
with mp.workdps(80):
    E = {l.split()[0]: (mp.mpf(l.split()[1]), mp.mpf(l.split()[2])) for l in open('krawczyk_ideal.txt')}
    for nm, X in (('c0', C0), ('kappa', KS), ('theta', TH)):
        assert mp.mpf(X.a) <= E[nm][0] and E[nm][1] <= mp.mpf(X.b)
c0m, ksm = mp.mpf(C0.mid), mp.mpf(KS.mid)
EPS1 = mp.mpf('0.00003'); EPS0 = mp.mpf('0.0301'); TAU = mp.mpf('0.15'); NARC = 16; NB = 400

def parts(t, c, M):
    s = csqrt((1-t)*(1+3*t), M); L = ((1-t)+s)/2; Lm = ((1-t)-s)/2
    sp = (1-3*t)/s; spp = (-3*s*s-(1-3*t)**2)/s**3; sppp = 3*(3*s*s+(1-3*t)**2)*(1-3*t)/s**5
    Lp = (-1+sp)/2; Lpp = spp/2; Lppp = sppp/2; Lmp = (-1-sp)/2
    g = Lp/L; gp = Lpp/L - g*g; gpp = Lppp/L - Lpp*Lp/L**2 - 2*g*gp
    Fp = g + t*gp + (1-c)/(1-t)**2
    Fpp = 2*gp + t*gpp + 2*(1-c)/(1-t)**3
    AI = L*L/((1-t)*s)
    dlogAI = 2*g + 1/(1-t) - sp/s
    rho = Lm/L; rhop = (Lmp*L - Lm*Lp)/L**2
    return dict(s=s, L=L, Fp=Fp, Fpp=Fpp, AI=AI, dlogAI=dlogAI, rho=rho, rhop=rhop)
def F(t, c, k, M): return tphip(t, c, k, M)
def root_mp(c, k, guess): return mp.findroot(lambda z: F(z, c, k, mp), guess)
def krawczyk(c, k, tm, rad):
    Y = 1/parts(tm, mp.mpf(c.mid), mp)['Fp']
    Yi = iv.mpc(iv.mpf(Y.real), iv.mpf(Y.imag)); tmi = iv.mpc(iv.mpf(tm.real), iv.mpf(tm.imag))
    T = iv.mpc(iv.mpf([tm.real-rad, tm.real+rad]), iv.mpf([tm.imag-rad, tm.imag+rad]))
    K = tmi - Yi*F(tmi, c, k, iv) + (1 - Yi*parts(T, c, iv)['Fp'])*(T - tmi)
    ok = (K.real.a > T.real.a and K.real.b < T.real.b and K.imag.a > T.imag.a and K.imag.b < T.imag.b)
    return ok, K
def hi(x): return mp.mpf(x.b)
def lo(x): return mp.mpf(x.a)
def hull(a, b): return iv.mpf([min(a.a, b.a), max(a.b, b.b)])
def lg(x): return mp.log(x) if x > 0 else -mp.inf

CI = iv.mpf([c0m-EPS1, c0m+EPS1]); MU = 1 - CI
acc = {}
def upd(key, val, how):
    acc[key] = val if key not in acc else (max(acc[key], val) if how == 'max' else min(acc[key], val))
guess = mp.mpc('-0.058', '0.523')
for i in range(NB):
    ka = ksm-EPS0 + 2*EPS0*i/NB; kb = ksm-EPS0 + 2*EPS0*(i+1)/NB
    KI = iv.mpf([ka, kb])
    tm = root_mp(c0m, (ka+kb)/2, guess); guess = tm
    ok, T = krawczyk(CI, KI, tm, mp.mpf('0.0004')); assert ok, 'Krawczyk failed on box %d' % i
    assert lo(T.imag) > 0
    P = parts(T, CI, iv)
    a = T*P['Fp']; assert lo(a.real) > 0
    r = abs(T); th = iv.atan2(T.imag, T.real)
    # second derivatives of the saddle gap and gradient of L_X, phase derivatives (at t_c)
    tF = a; Fp = P['Fp']
    gkk = -(1/tF).real + 1/KI - 1/(MU+KI)
    gck = -(1/((1-T)*Fp)).real + 1/(MU+KI)
    gcc = -(T/((1-T)**2*Fp)).real + 1/MU - 1/(MU+KI)
    ap = Fp + T*P['Fpp']                       # d a / dt
    dt_dk = 1/Fp; dt_dc = T/((1-T)*Fp)
    for X in ('I', 'J'):
        dA = P['dlogAI'] if X == 'I' else iv.mpc(0, 0)
        Lk = (dA*dt_dk).real - (ap/a*dt_dk).real/2 + 1/(2*KI) + 1/(2*(MU+KI))
        Lc = (dA*dt_dc).real - ((ap*dt_dc - T/(1-T)**2)/a).real/2 + (1/(2*MU) - 1/(2*(MU+KI)))
        Dk = abs((dA*dt_dk).imag) + abs((ap/a*dt_dk).imag)/2
        upd('Lk'+X, max(abs(lo(Lk)), abs(hi(Lk))), 'max'); upd('Lc'+X, max(abs(lo(Lc)), abs(hi(Lc))), 'max')
        # phase of (1 -/+ rho^N): |d/dkappa arg(1 -/+ rho^N)| <= N |rho|^{N-1} |rho'| |dt/dkappa| / (1 - |rho|^N), N >= NMIN
        rb = hi(abs(P['rho'])); assert rb < 1
        Dtiny = NMIN*mp.exp((NMIN-1)*mp.log(rb))*hi(abs(P['rhop']))*hi(abs(dt_dk))/(1 - rb**NMIN)
        upd('D'+X, hi(Dk) + Dtiny, 'max')
    Ak = (1/tF).imag; Ac = (1/((1-T)*Fp)).imag
    upd('Ak', max(abs(lo(Ak)), abs(hi(Ak))), 'max'); upd('Ac', max(abs(lo(Ac)), abs(hi(Ac))), 'max')
    upd('Gkk_hi', hi(gkk), 'max'); upd('Gkk_lo', lo(gkk), 'min'); upd('Gck', max(abs(lo(gck)), abs(hi(gck))), 'max')
    upd('Gcc', max(abs(lo(gcc)), abs(hi(gcc))), 'max')
    upd('rho_tc', hi(abs(P['rho'])), 'max')
    # arcs
    alpha = mp.inf; M3 = 0; M1 = {'I': 0, 'J': 0}; rhoarc = 0; rhoparc = 0; AIarc = 0
    for j in range(NARC):
        S = iv.mpf([-TAU + 2*TAU*j/NARC, -TAU + 2*TAU*(j+1)/NARC])
        TA = T*iv.mpc(iv.cos(S), iv.sin(S))
        z = (1-TA)*(1+3*TA); assert lo(z.real) > 0      # principal sqrt analytic on the arc
        Q = parts(TA, CI, iv)
        alpha = min(alpha, lo((TA*Q['Fp']).real))
        M3 = max(M3, hi(abs(TA)*abs(Q['Fp'] + TA*Q['Fpp'])))
        M1['I'] = max(M1['I'], hi(abs(TA)*abs(Q['AI']*Q['dlogAI'])))
        AIarc = max(AIarc, hi(abs(Q['AI'])))
        rhoarc = max(rhoarc, hi(abs(Q['rho']))); rhoparc = max(rhoparc, hi(abs(Q['rhop'])))
    assert alpha > 0 and rhoarc < 1
    # rho^N terms: |d/dtheta rho^N| <= |t| N rho^{N-1} |rho'|; bound log of N rho^{N-1} at N = NMIN (decreasing in N)
    lrho = (NMIN - 1)*mp.log(rhoarc) + mp.log(NMIN)
    tiny = mp.exp(lrho) * (hi(r)*rhoparc*(AIarc + 1))            # astronomically small
    upd('tiny', tiny, 'max'); upd('rhoarc', rhoarc, 'max')
    for X in ('I', 'J'):
        Blo = (lo(abs(P['AI'])) if X == 'I' else mp.mpf(1)) * (1 - mp.exp(NMIN*mp.log(rhoarc)))
        m1 = (M1[X] if X == 'I' else 0) * (1 + mp.exp(NMIN*mp.log(rhoarc))) + tiny
        aab = hi(abs(a))
        n = NMIN
        eps_arc = mp.sqrt(aab/(2*mp.pi*n))*(2*M3/(3*alpha**2) + 2*m1/(alpha*Blo)) \
                  + mp.sqrt(n*aab/(2*mp.pi))*2*mp.exp(-n*alpha*TAU**2/2)/(n*alpha*TAU)
        # off-arc
        thlo, thhi = lo(th), hi(th)
        assert thlo - TAU > 0 and thhi + TAU < mp.pi
        nu = 2*mp.sin(TAU/2)*min(mp.sin(thlo - TAU/2), mp.sin(thhi + TAU/2), mp.sin(thhi - TAU/2), mp.sin(thlo + TAU/2))
        fp = 2*m1/(Blo*min(mp.sin(thlo), mp.sin(thhi)))
        Mq = n*(lo(CI) - mp.mpf('0.501'))*4*lo(r)**2/(1+lo(r))**4      # 4r^2/(1+r)^4 increases in r < 1
        assert Mq*nu >= fp
        eps_off = mp.sqrt(2*mp.pi*n*aab)*mp.exp(fp*nu/2 - Mq*nu**2/4)
        upd('eps_arc'+X, eps_arc, 'max'); upd('eps_off'+X, eps_off, 'max')
        upd('eps_tot'+X, eps_arc + eps_off/2, 'max')
        # monotonicity in n: d/dn [log eps_off] = 1/(2n) - (Mq/n) nu^2/4 < 0
        assert 1/(2*mp.mpf(n)) < (Mq/n)*nu**2/4
        upd('nuMqn', (Mq/n)*nu**2/4, 'min')

# constants at the tangency point
tm = root_mp(c0m, ksm, guess)
ok, t = krawczyk(C0, KS, tm, mp.mpf(10)**-20); assert ok
mu = 1-C0; t0 = KS/(mu+KS)
Pc = parts(t, C0, iv); tF = t*Pc['Fp']
Fc = iv.log(abs(1-t)) - iv.log(1-t0)
amp0 = iv.sqrt((mu+KS)/(KS*mu))*mu/(mu+KS)
LI = iv.log(2*abs(Pc['AI'])/iv.sqrt(abs(tF))/amp0); LJ = iv.log(2/iv.sqrt(abs(tF))/amp0)
c1I = -LI/Fc; c1J = -LJ/Fc; dI = c1I - c1J
th0 = iv.atan2(t.imag, t.real)/(2*iv.pi)
assert lo(th0) <= hi(TH) and lo(TH) <= hi(th0)   # independent t-plane value overlaps the w-plane enclosure

out = []
def P_(*a):
    s = ' '.join(str(x) for x in a); print(s); out.append(s)
P_('R4x: %d kappa-boxes x %d sub-arcs, |kappa-kappa*| <= %s, |c-c0| <= %s, tau = %s, n >= %d' % (NB, NARC, EPS0, EPS1, TAU, NMIN))
for kk in sorted(acc): P_('  %-10s %s' % (kk, mp.nstr(acc[kk], 8)))
P_('  F_c in [%s, %s]' % (mp.nstr(lo(Fc), 20), mp.nstr(hi(Fc), 20)))
P_('  c1^I in [%s, %s], c1^J in [%s, %s], delta_I in [%s, %s]' % tuple(mp.nstr(v, 20) for v in (lo(c1I), hi(c1I), lo(c1J), hi(c1J), lo(dI), hi(dI))))

# ---- the four inequalities at n >= NMIN.  All error terms below are decreasing in n.
Fc_lo = lo(Fc); dlo = lo(dI); dhi = hi(dI)
ap_ = -acc['Gkk_hi']/2; Gkk_abs = -acc['Gkk_lo']; Gck = acc['Gck']; Gcc = acc['Gcc']
XM = 3       # |x| <= 3
def env_up(n, X):        # upper bound for [log(2|Z|/C) - F_c (x - c1^X)] uniformly on R4
    Lk = acc['Lk'+X]; Lc = acc['Lc'+X]
    return (Gck*XM + Lk)**2/(4*ap_*n) + Gcc*XM**2/(2*n) + Lc*XM/n + mp.exp(n*mp.log(acc['rho_tc'])) + mp.mpf(2)/(12*mp.mpf('0.2')*n)
def env_dn(n, X, L):     # upper bound for [F_c(x - c1^X) - log(2|Z|/C)] at |kappa-kappa*| <= L/n
    Lk = acc['Lk'+X]; Lc = acc['Lc'+X]
    return Gck*XM*L/n + Gkk_abs*L**2/(2*n) + Gcc*XM**2/(2*n) + Lk*L/n + Lc*XM/n + 2*mp.exp(n*mp.log(acc['rho_tc'])) + mp.mpf(1)/(12*n*mp.mpf('0.4'))
# certified gap of {j theta_I}
def maxgap(L):
    pts = []
    for j in range(L):
        x = j*TH; f = x - iv.mpf(int(mp.floor(x.a))); assert mp.floor(x.a) == mp.floor(x.b); pts.append(f)
    pts.sort(key=lambda z: z.a)
    for u, v in zip(pts, pts[1:]): assert u.b < v.a
    return max([v.b - u.a for u, v in zip(pts, pts[1:])] + [1 + pts[0].b - pts[-1].a])
LPH = 16; g = maxgap(LPH)
def phase_err(n, X): return (LPH-1)*(acc['Ak']*LPH + 3*acc['Ac'] + acc['D'+X])/n
ETA, ETA2 = mp.mpf('0.06'), mp.mpf('0.40')
n = NMIN
res = {}
# (P_I): x - c1^I <= -ETA ;  (P_J): x - c1^J <= -ETA2   [R4 part]
for X, eta in (('I', ETA), ('J', ETA2)):
    U = -Fc_lo*eta + env_up(n, X) + mp.log(1 + acc['eps_tot'+X])
    res['P_'+X] = U; assert U < 0
# (N_J): x - c1^J >= dI - ETA ;  (N_I): x - c1^I >= 1 - dI - ETA2
for X, mu_ in (('J', dlo - ETA), ('I', 1 - dhi - ETA2)):
    cosb = mp.cos(mp.pi*hi(g) + phase_err(n, X))
    V = Fc_lo*mu_ - env_dn(n, X, LPH) + mp.log(cosb - acc['eps_tot'+X])
    res['N_'+X] = V; assert V > 0
P_('  ETA = %s, ETA2 = %s, L = %d phase points, max gap g = %s' % (ETA, ETA2, LPH, mp.nstr(hi(g), 8)))
P_('  (P_I) log-bound %s < 0   (P_J) log-bound %s < 0' % (mp.nstr(res['P_I'], 6), mp.nstr(res['P_J'], 6)))
P_('  (N_J) log-margin %s > 0   (N_I) log-margin %s > 0' % (mp.nstr(res['N_J'], 6), mp.nstr(res['N_I'], 6)))
P_('r4x_ideal: OK')
open('r4x_ideal.log', 'w').write('\n'.join(out) + '\n')
