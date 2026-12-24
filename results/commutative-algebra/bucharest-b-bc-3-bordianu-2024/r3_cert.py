# Region R3 of proof_H.md: crude circle bound with exponential margin.
# For every box [k_i, k_{i+1}] (kappa = k/n) and c = q/n in [C_LO, C_HI] it certifies, at 4 corners, that
#     rho3(c,kappa) := Re phi(t1) + Xeff^2/mu~ - h0(c,kappa) <= -sigma_i < 0,
# where t1 = r_i e^{i theta_i} is a fixed point per box, Xeff = d/d(cos theta) Re phi at t1 (Xeff = min(X,0) if
# theta_i = 0), mu~ = (c - 0.501) 4 r^2/(1+r)^4.  rho3 is convex in (c, kappa) (affine + (affine)^2/affine - concave),
# so the maximum over a box is at a corner.  Coverage: [KAP1, KS - EPS0] and [KS + EPS0, C_HI].
# Replay: python3 r3_cert.py      (needs mpmath; ~1-2 min)
import sys
from tlib import *
mp.mp.dps = 30; iv.dps = 30
C0 = mp.mpf('0.784240817821717608645460823553078613436')
KS = mp.mpf('0.2395542041624290556695682693278184280622')
EPS1 = mp.mpf('0.00003'); C_LO, C_HI = C0-EPS1, C0+EPS1   # covers abs(q - c0 n) <= 3 once n >= 10^5
KAP1 = mp.mpf('0.006'); EPS0 = mp.mpf('0.03')
def maxcirc(r, k, c):
    f = lambda cc: rephi(r*mp.expj(mp.acos(cc)), c, k, mp)
    if mp.diff(f, 1-mp.mpf(10)**-15) >= 0: return f(1), mp.mpf(1)
    lo, hi = mp.mpf(-1)+mp.mpf(10)**-9, mp.mpf(1)
    for _ in range(70):
        a = lo+(hi-lo)/3; b = hi-(hi-lo)/3
        if f(a) < f(b): lo = a
        else: hi = b
    return f((lo+hi)/2), (lo+hi)/2
def choose(k, c):
    lo, hi = mp.mpf('0.005'), mp.mpf('0.99')
    for _ in range(45):
        a = lo+(hi-lo)/3; b = hi-(hi-lo)/3
        if maxcirc(a, k, c)[0] < maxcirc(b, k, c)[0]: hi = b
        else: lo = a
    r = (lo+hi)/2; return r, maxcirc(r, k, c)[1]
def corner_rate(r, cc, c, k):
    R = iv.mpf(r); c = iv.mpf(c); k = iv.mpf(k)
    mut = (c - iv.mpf('0.501'))*4*R**2/(1+R)**4
    if cc >= 1:
        t = iv.mpc(R, 0)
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
    return re + Xe**2/mut - h0(c, k, iv)
def cert(a, b, depth=0):
    mid = (a+b)/2; r, cc = choose(mid, C0)
    worst = max(corner_rate(r, cc, c, k).b for c in (C_LO, C_HI) for k in (a, b))
    if worst < 0:
        # the Binet error terms need |rho(t1)| < 1 at the box point (log|1 -/+ rho^N| <= log 2, derivatives -> 0)
        th = mp.acos(cc) if cc < 1 else mp.mpf(0)
        R = iv.mpf(r)
        t = iv.mpc(R*iv.cos(iv.mpf(th)), R*iv.sin(iv.mpf(th))) if cc < 1 else None
        if t is None:
            s_ = iv.sqrt((1-R)*(1+3*R)); rho = abs(((1-R)-s_)/((1-R)+s_))
        else:
            rho = abs(Lamm(t, iv)/Lam(t, iv))
        assert rho.b < 1, 'rho >= 1 at box point'
        RHO.append(rho.b)
        return [(a, b, r, cc, worst)]
    if depth > 14: raise SystemExit('FAIL at box [%s,%s]' % (a, b))
    return cert(a, mid, depth+1) + cert(mid, b, depth+1)
boxes = []; RHO = []
for (a, b, w) in ((KAP1, KS-EPS0, mp.mpf('0.004')), (KS+EPS0, C_HI, mp.mpf('0.02'))):
    x = a
    while x < b:
        y = min(b, x+w); boxes += cert(x, y); x = y
print('R3 certified: %d boxes covering [%s, %s] and [%s, %s] for c in [%s, %s]' %
      (len(boxes), mp.nstr(KAP1,4), mp.nstr(KS-EPS0,6), mp.nstr(KS+EPS0,6), mp.nstr(C_HI,6), mp.nstr(C_LO,8), mp.nstr(C_HI,8)))
print('largest (least negative) corner rate: %s' % mp.nstr(max(bx[4] for bx in boxes), 6))
with open('r3_boxes.txt', 'w') as f:
    for a, b, r, cc, w in boxes: f.write('%s %s %s %s %s\n' % (mp.nstr(a,12), mp.nstr(b,12), mp.nstr(r,20), mp.nstr(cc,20), mp.nstr(w,8)))
print('max |rho(t1)| over box points: %s' % mp.nstr(max(RHO), 6))
print('r3_cert: OK')
