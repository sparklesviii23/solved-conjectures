# Region R4 of proof_H.md: |kappa - kappa*| <= EPS0, c = q/n in [c0 - EPS1, c0 + EPS1].
# (i) parametric complex Krawczyk: on each sub-box P the saddle equation F(t) = t phi'(t) = T0(t) + (1-c) T1(t) - kappa = 0
#     has a unique root t_c in an explicit complex box T (K(T,P) inside T);
# (ii) interval bounds on G_kk, G_ck, G_cc (G = Re phi(t_c) - h0, the saddle gap) over the whole region;
# (iii) |rho(t_c)| < 1, 0 < arg t_c < pi, Re(t_c F'(t_c)) > 0 on the region; constants at the tangency point.
# Replay: python3 r4_cert.py    (needs mpmath)
import sys
from tlib import *
mp.mp.dps = 30; iv.dps = 30
C0 = iv.mpf(['0.784240817821717608645460823553078613435913218', '0.784240817821717608645460823553078613436143007'])   # krawczyk.py enclosure, widened outward by 1e-43
KS = iv.mpf(['0.239554204162429055669568269327818428061951051', '0.239554204162429055669568269327818428062519483'])   # krawczyk.py enclosure, widened outward by 1e-43
def _check_against_krawczyk(names_vals):
    # the hard-coded intervals must contain the enclosures certified by krawczyk.py (written to krawczyk_ideal.txt)
    import os
    fn = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'krawczyk_ideal.txt')
    with mp.workdps(80):   # exact comparison: the iv endpoints are binary numbers, the file values 45-digit decimals
        E = {l.split()[0]: (mp.mpf(l.split()[1]), mp.mpf(l.split()[2])) for l in open(fn)}
        for nm, X in names_vals:
            a, b = E[nm]
            assert mp.mpf(X.a) <= a and b <= mp.mpf(X.b), 'hard-coded %s does not contain the krawczyk.py enclosure' % nm
_check_against_krawczyk((('c0', C0), ('kappa', KS)))
c0m, ksm = mp.mpf(C0.mid), mp.mpf(KS.mid)
EPS1 = mp.mpf('0.00003'); EPS0 = mp.mpf('0.0301')   # overlaps the R3 coverage (r3_cert.py stops at kappa* -/+ 0.03)
def Fp(t, c, M):  # F'(t) = T0'(t) + (1-c)/(1-t)^2
    s = csqrt((1-t)*(1+3*t), M); L = ((1-t)+s)/2
    sp = (1-3*t)/s; spp = (-3*s*s-(1-3*t)**2)/s**3
    Lp = (-1+sp)/2; Lpp = spp/2
    return Lp/L + t*Lpp/L - t*(Lp/L)**2 + (1-c)/(1-t)**2
def F(t, c, k, M): return tphip(t, c, k, M)
def root_mp(c, k, guess):
    return mp.findroot(lambda z: F(z, c, k, mp), guess)
def krawczyk(c, k, tm, rad):
    # c, k: iv intervals; tm: mp complex centre; rad: half-width
    Y = 1/Fp(tm, mp.mpf(c.mid), mp)
    Yi = iv.mpc(iv.mpf(Y.real), iv.mpf(Y.imag))
    tmi = iv.mpc(iv.mpf(tm.real), iv.mpf(tm.imag))
    T = iv.mpc(iv.mpf([tm.real-rad, tm.real+rad]), iv.mpf([tm.imag-rad, tm.imag+rad]))
    K = tmi - Yi*F(tmi, c, k, iv) + (1 - Yi*Fp(T, c, iv))*(T - tmi)
    ok = (K.real.a > T.real.a and K.real.b < T.real.b and K.imag.a > T.imag.a and K.imag.b < T.imag.b)
    return ok, K
NB = 400
CI = iv.mpf([c0m-EPS1, c0m+EPS1])
Gkk_hi = -mp.inf; Gck = [mp.inf, -mp.inf]; Gcc = [mp.inf, -mp.inf]; rho_hi = 0; ReT_lo = mp.inf
guess = mp.mpc('-0.058', '0.523')
for i in range(NB):
    ka = ksm-EPS0 + 2*EPS0*i/NB; kb = ksm-EPS0 + 2*EPS0*(i+1)/NB
    KI = iv.mpf([ka, kb])
    tm = root_mp(c0m, (ka+kb)/2, guess); guess = tm
    ok, K = krawczyk(CI, KI, tm, mp.mpf('0.0004'))
    assert ok, 'Krawczyk failed on box %d' % i
    t = K
    mu = 1-CI
    tF = t*Fp(t, CI, iv)
    gkk = -(1/tF).real + 1/KI - 1/(mu+KI)
    gck = -(1/((1-t)*Fp(t, CI, iv))).real + 1/(mu+KI)
    gcc = -(t/((1-t)**2*Fp(t, CI, iv))).real + 1/mu - 1/(mu+KI)
    Gkk_hi = max(Gkk_hi, gkk.b); Gck = [min(Gck[0], gck.a), max(Gck[1], gck.b)]; Gcc = [min(Gcc[0], gcc.a), max(Gcc[1], gcc.b)]
    rho_hi = max(rho_hi, abs(Lamm(t, iv)/Lam(t, iv)).b)
    ReT_lo = min(ReT_lo, tF.real.a)
    assert t.imag.a > 0
print('R4: %d sub-boxes, kappa in [kappa* - %s, kappa* + %s], c in [c0 - %s, c0 + %s]' % (NB, EPS0, EPS0, EPS1, EPS1))
print('  G_kk <= %s   (so a\' = %s)' % (mp.nstr(Gkk_hi, 8), mp.nstr(-Gkk_hi/2, 8)))
print('  G_ck in [%s, %s],  G_cc in [%s, %s]' % (mp.nstr(Gck[0],6), mp.nstr(Gck[1],6), mp.nstr(Gcc[0],6), mp.nstr(Gcc[1],6)))
print('  |rho(t_c)| <= %s,  Re(t_c^2 phi\'\'(t_c)) >= %s,  Im t_c > 0' % (mp.nstr(rho_hi, 6), mp.nstr(ReT_lo, 6)))
assert Gkk_hi < 0 and rho_hi < 1 and ReT_lo > 0
# constants at the tangency point (c0, kappa*) from the certified enclosure
tm = root_mp(c0m, ksm, guess)
ok, t = krawczyk(C0, KS, tm, mp.mpf(10)**-20); assert ok
mu = 1-C0; t0 = KS/(mu+KS)
G0 = rephi(t, C0, KS, iv) - h0(C0, KS, iv)
Gk0 = -iv.log(abs(t)) + iv.log(t0)
Fc = iv.log(abs(1-t)) - iv.log(1-t0)
amp0 = iv.sqrt((mu+KS)/(KS*mu))*mu/(mu+KS)
tF = t*Fp(t, C0, iv)
LI = iv.log(2*abs(AI(t, iv))/iv.sqrt(abs(tF))/amp0); LJ = iv.log(2/iv.sqrt(abs(tF))/amp0)
c1I = -LI/Fc; c1J = -LJ/Fc; dI = c1I - c1J
th = iv.atan2(t.imag, t.real)/(2*iv.pi)
def sh(nm, X): print('  %-10s in [%s, %s]' % (nm, mp.nstr(mp.mpf(X.a), 25), mp.nstr(mp.mpf(X.b), 25)))
sh('t_c re', t.real); sh('t_c im', t.imag); sh('gap', G0); sh('G_kappa', Gk0); sh('F_c', Fc)
sh('c1 (I)', c1I); sh('c1 (J)', c1J); sh('delta_I', dI); sh('1-delta_I', 1-dI); sh('theta_I', th)
assert abs(G0).b < mp.mpf(10)**-15 and abs(Gk0).b < mp.mpf(10)**-15
open('r4_consts.txt','w').write('%s %s\n%s %s\n' % (mp.nstr(mp.mpf(dI.a),30), mp.nstr(mp.mpf(dI.b),30), mp.nstr(mp.mpf(th.a),30), mp.nstr(mp.mpf(th.b),30)))
print('r4_cert: OK')
