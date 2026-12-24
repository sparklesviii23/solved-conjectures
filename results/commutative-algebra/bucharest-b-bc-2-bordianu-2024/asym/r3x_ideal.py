# Region R3 of B-BC-3/proof_H.md with every O(1) term made explicit (ideals I_n, J_n), for n >= NMIN = 10^5,
# c = q/n in [c0 - 3e-5, c0 + 3e-5], kappa = k/n in [0.006, kappa* - 0.03] u [kappa* + 0.03, c].
# Uses the boxes and box points t1 = r e^{i theta1} written by r3_cert.py (this folder) to r3_boxes.txt; the corner
# rates are recomputed here at the stored (printed) values of r and cos(theta1).
#
# Bound (Cauchy on |t| = r and Lemma 3(i) of proof_H.md; f(c) = log|p(r e^{i theta})|^2, -f'' >= M_q >= n mu~):
#   log(|gamma_k| / C(m+k-1,k)) <= n rho3 + log|B(t1)| + 2 |X_eff| |b'| / mu~ + b'^2/(n mu~) - log amp0
#                                  + (1/2) log(2 pi n) + 1/(12 m) + 1/(12 k),
#   rho3 = Re phi(t1) + X_eff^2/mu~ - h0  (convex in (c,kappa): maximum at the 4 corners),
#   B = A_X (1 -/+ rho^N),  b' = d/d(cos theta) log|B| at t1  (exact formula below),
#   f'(c1) = 2 n X + 2 b',  X = d/d(cos theta) Re phi at t1;  X_eff = X, or min(X, 0) when theta1 = 0 (then
#   min(f'(1), 0)^2 <= (2 n |X_eff| + 2|b'|)^2 as well).
#   b' for theta1 > 0:  b' = Im(t (log B)'(t)) / sin theta1;   for theta1 = 0:  b' = Re[t (log B)' + t^2 (log B)''].
#   Robbins: log C(m+k-1,k) >= n h0 + log amp0 - (1/2) log(2 pi n) - 1/(12m) - 1/(12k).
# The right side is checked < 0 at n = NMIN; its n-derivative is rho3 + 1/(2n) + O(1/n^2) < 0, so it stays < 0.
# Replay: python r3_cert.py && python r3x_ideal.py
from tlib import *
mp.mp.dps = 30; iv.dps = 30
NMIN = 10**5
C0 = mp.mpf('0.784240817821717608645460823553078613436')
KS = mp.mpf('0.2395542041624290556695682693278184280622')
EPS1 = mp.mpf('0.00003'); C_LO, C_HI = C0-EPS1, C0+EPS1
def hi(x): return mp.mpf(x.b)
def lo(x): return mp.mpf(x.a)
def derivs(t):
    s = csqrt((1-t)*(1+3*t), iv); L = ((1-t)+s)/2; Lm = ((1-t)-s)/2
    sp = (1-3*t)/s; spp = (-3*s*s-(1-3*t)**2)/s**3
    Lp = (-1+sp)/2; Lpp = spp/2; Lmp = (-1-sp)/2; Lmpp = -spp/2
    g = Lp/L; gp = Lpp/L - g*g
    AI = L*L/((1-t)*s)
    d1 = 2*g + 1/(1-t) - sp/s                          # (log A_I)'
    d2 = 2*gp + 1/(1-t)**2 - (spp/s - (sp/s)**2)       # (log A_I)''
    rho = Lm/L; rhop = (Lmp*L - Lm*Lp)/L**2
    rhopp = (Lmpp*L - Lm*Lpp)/L**2 - 2*rhop*Lp/L
    return AI, d1, d2, rho, rhop, rhopp
def corner_rate(r, cc, c, k):
    R = iv.mpf(r); c = iv.mpf(c); k = iv.mpf(k)
    mut = (c - iv.mpf('0.501'))*4*R**2/(1+R)**4
    if cc >= 1:
        s = iv.sqrt((1-R)*(1+3*R)); L = ((1-R)+s)/2
        sp = (1-3*R)/s; spp = (-3*s**2-(1-3*R)**2)/s**3
        Lp = (-1+sp)/2; Lpp = spp/2
        T0p = Lp/L + R*Lpp/L - R*(Lp/L)**2
        X = R*T0p + (1-c)*R/(1-R)**2
        Xe = X if X.b < 0 else (iv.mpf(0) if X.a >= 0 else iv.mpf([X.a, 0]))
        re = iv.log(L) - (1-c)*iv.log(1-R) - k*iv.log(R)
    else:
        th = mp.acos(cc); t = iv.mpc(R*iv.cos(iv.mpf(th)), R*iv.sin(iv.mpf(th)))
        X = (T0(t, iv).imag + (1-c)*T1(t, iv).imag)/iv.sin(iv.mpf(th))
        Xe = X
        re = rephi(t, c, k, iv)
    return re + Xe**2/mut - h0(c, k, iv), Xe, mut
worst_total = -mp.inf; worst_rate = -mp.inf; nbox = 0; out = []
for line in open('r3_boxes.txt'):
    a, b, r, cc = [mp.mpf(x) for x in line.split()[:4]]
    nbox += 1
    rates = []; Xabs = 0; mut_lo = mp.inf
    for c in (C_LO, C_HI):
        for k in (a, b):
            rr, Xe, mut = corner_rate(r, cc, c, k)
            rates.append(hi(rr)); Xabs = max(Xabs, abs(lo(Xe)), abs(hi(Xe))); mut_lo = min(mut_lo, lo(mut))
    rate = max(rates); assert rate < 0
    R = iv.mpf(r)
    if cc >= 1: t = iv.mpc(R, 0); th = None
    else:
        thv = mp.acos(cc); t = iv.mpc(R*iv.cos(iv.mpf(thv)), R*iv.sin(iv.mpf(thv))); th = iv.mpf(thv)
    AI, d1, d2, rho, rhop, rhopp = derivs(t)
    rb = hi(abs(rho)); assert rb < 1
    N = NMIN
    # rho^N terms: (log(1 -/+ rho^N))' and '' are bounded by  N rb^{N-1}|rho'|/(1-rb^N)  and
    # [N^2 rb^{N-2}|rho'|^2 + N rb^{N-1}|rho''|]/(1-rb^N)^2  (crude, both astronomically small; decreasing in N)
    e1 = N*mp.exp((N-1)*mp.log(rb))*hi(abs(rhop))/(1-rb**N)
    e2 = (N**2*mp.exp((N-2)*mp.log(rb))*hi(abs(rhop))**2 + N*mp.exp((N-1)*mp.log(rb))*hi(abs(rhopp)))/(1-rb**N)**2
    for X in ('I', 'J'):
        if X == 'I': logA = hi(iv.log(abs(AI))); D1 = d1; D2 = d2
        else: logA = mp.mpf(0); D1 = iv.mpc(0, 0); D2 = iv.mpc(0, 0)
        logB = logA + mp.log(1 + rb**N)
        if th is None:
            bp = hi(abs((t*D1 + t*t*D2).real)) + hi(abs(t))*e1 + hi(abs(t))**2*(e2 + e1**2)
        else:
            bp = (hi(abs((t*D1).imag)) + hi(abs(t))*e1)/lo(iv.sin(th))
        kmin = mp.mpf('0.006'); mmin = mp.mpf('0.2')
        amp_lo = mp.inf
        for c in (C_LO, C_HI):
            for k in (a, b):
                mu = 1 - iv.mpf(c); kk = iv.mpf(k)
                amp_lo = min(amp_lo, lo(iv.sqrt((mu+kk)/(kk*mu))*mu/(mu+kk)))
        # amp0 = sqrt(mu/(kappa(mu+kappa))) is decreasing in kappa and increasing in mu: corner minimum is exact
        O1 = logB + 2*Xabs*bp/mut_lo + bp**2/(N*mut_lo) - mp.log(amp_lo) + mp.log(2*mp.pi*N)/2 + (1/(12*mmin) + 1/(12*kmin))/N
        total = N*rate + O1
        assert total < 0, (a, b, X, total)
        worst_total = max(worst_total, total)
    worst_rate = max(worst_rate, rate)
s = 'R3x: %d boxes; worst corner rate %s; worst log(|gamma|/C) bound at n = %d: %s < 0' % (nbox, mp.nstr(worst_rate, 6), NMIN, mp.nstr(worst_total, 6))
print(s); assert worst_rate + 1/(2*mp.mpf(NMIN)) < 0
print('r3x_ideal: OK'); open('r3x_ideal.log', 'w').write(s + '\nr3x_ideal: OK\n')
