# STATUS: INCOMPLETE, NOT USED IN ANY PROOF (needs complete qx_cert.py logs, which do not exist yet).
# Final inequalities (QP), (QN1), (QN2) of proof_all_n.md for the quotients, n >= NMIN = 10^5.
# Reads the FINAL lines of the qx_cert.py logs given on the command line (they must together cover
# kappa in [0.02, kappa*-0.0301] u [kappa*-0.0301, kappa*+0.0301] u [kappa*+0.0301, c0+2e-5]; the coverage is printed
# by the runs themselves), combines the constants (max of upper bounds, min of lower bounds, inflated by 1e-12 for the
# 20-digit printing), recomputes the tangency constants, and checks the three inequalities.
# Replay: python final_q.py qx_R3a.log qx_R3b.log ... qx_R4.log
import sys
from qlib import *
mp.mp.dps = 30; iv.dps = 30
NMIN = 10**5; SIGMIN = mp.mpf('1.6e-4')
MINKEYS = ('Blo_min_I', 'Blo_min_J', 'Gkk_lo', 'th0_min', 'tau_min')
vals = {}; boxes = {'R3': 0, 'R4': 0}
for fn in sys.argv[1:]:
    line = [l for l in open(fn) if l.startswith('FINAL')][-1]
    for tok in line.split()[2:]:
        k, v = tok.split('='); v = mp.mpf(v)
        if k in ('R3_boxes', 'R4_boxes'): boxes[k[:2]] += int(v); continue
        if k in MINKEYS: v = v - abs(v)*mp.mpf('1e-12'); vals[k] = min(vals.get(k, mp.inf), v)
        else: v = v + abs(v)*mp.mpf('1e-12'); vals[k] = max(vals.get(k, -mp.inf), v)
print('boxes:', boxes)
for k in sorted(vals): print('  %-10s %s' % (k, mp.nstr(vals[k], 10)))
assert vals['margin'] < -SIGMIN
# tangency constants (as B-BC-3/qcert.py, t-plane, interval)
C0 = iv.mpf(list(QC0)); KS = iv.mpf(list(QKS)); c0m, ksm = mp.mpf(C0.mid), mp.mpf(KS.mid)
R = real_root_box(C0, KS, mp.re(t_real(c0m, ksm)), mp.mpf(10)**-14)[1]
ok, T = cplx_root_box(C0, KS, t_cplx(c0m, ksm), mp.mpf(10)**-14); assert ok
G0 = rephi(T, C0, KS, iv) - phi_real_iv(R, C0, KS); Gk0 = -iv.log(abs(T)) + iv.log(R)
assert abs(G0).b < mp.mpf(10)**-15 and abs(Gk0).b < mp.mpf(10)**-15
Fc = iv.log(abs(1-T)) - iv.log(1-R)
Lr = lambda A: iv.log(A/iv.sqrt(R*Fpreal_iv(R, C0)))
AIr = (((1-R)+iv.sqrt((1-R)*(1+3*R)))/2)**2/((1-R)*iv.sqrt((1-R)*(1+3*R)))
sT = csq((1-T)*(1+3*T)); AIc = (((1-T)+sT)/2)**2/((1-T)*sT)
Lc = lambda A: iv.log(2*abs(A)/iv.sqrt(abs(T*Fp_iv(T, C0))))
c1SI = -(Lc(AIc) - Lr(AIr))/Fc; c1SJ = -(Lc(iv.mpf(1)) - Lr(iv.mpf(1)))/Fc; dQ = c1SI - c1SJ
TH = iv.atan2(T.imag, T.real)/(2*iv.pi)
lo = lambda x: mp.mpf(x.a); hi = lambda x: mp.mpf(x.b)
print('  F_c in [%s, %s], c1SI in [%s, %s], c1SJ in [%s, %s], delta_Q in [%s, %s], theta_Q in [%s, %s]' %
      tuple(mp.nstr(v, 12) for v in (lo(Fc), hi(Fc), lo(c1SI), hi(c1SI), lo(c1SJ), hi(c1SJ), lo(dQ), hi(dQ), lo(TH), hi(TH))))
n = NMIN; ETA = mp.mpf('0.3'); XM = 2
def rest(X):
    pref = vals['W'] if X == 'I' else mp.mpf(2)
    return vals['LEN']*pref*mp.exp(-SIGMIN*n)*mp.sqrt(n*vals['aab_r']/(2*mp.pi))/vals['Blo_min_'+X]
ap = -vals['Gkk_hi']/2; assert ap > 0
def env_up(X):
    return (vals['Gck']*XM + vals['Lk_'+X])**2/(4*ap*n) + vals['Gcc']*XM**2/(2*n) + vals['Lc_'+X]*XM/n \
           + 2*mp.exp(n*mp.log(vals['rho_tc'])) + 2*mp.exp(n*mp.log(vals['rho_tr']))
def env_dn(X, L):
    return vals['Gck']*XM*L/n + (-vals['Gkk_lo'])*L**2/(2*n) + vals['Gcc']*XM**2/(2*n) + vals['Lk_'+X]*L/n + vals['Lc_'+X]*XM/n \
           + 2*mp.exp(n*mp.log(vals['rho_tc'])) + 2*mp.exp(n*mp.log(vals['rho_tr']))
res = {}
# (QP): S/I positive at x - c1SI <= -ETA, all kappa >= 0.02 (R3 boxes: 1 - eps - rest > 0; R4: also the pair)
r3 = 1 - vals['R3_eps_I'] - rest('I'); res['QP_R3'] = r3; assert r3 > 0
ratio = mp.exp(-lo(Fc)*ETA + env_up('I'))
r4 = 1 - vals['R4_epsM_I'] - rest('I') - ratio*(1 + vals['R4_epsZ_I']); res['QP_R4'] = r4; assert r4 > 0
# phase points
def maxgap(L):
    pts = []
    for j in range(L):
        x = j*TH; f = x - iv.mpf(int(mp.floor(x.a))); assert mp.floor(x.a) == mp.floor(x.b); pts.append(f)
    pts.sort(key=lambda z: z.a)
    for u, v in zip(pts, pts[1:]): assert u.b < v.a
    return max([v.b - u.a for u, v in zip(pts, pts[1:])] + [1 + pts[0].b - pts[-1].a])
LPH = 12; g = hi(maxgap(LPH))
for X, mu_ in (('I', 2 - 3*hi(C0) - ETA), ('J', 2 - 4*hi(C0) + lo(dQ) - ETA)):
    E = (LPH-1)*(vals['Ak']*LPH + 2*vals['Ac'] + vals['D_'+X])/n
    cosb = mp.cos(mp.pi*g + E)
    lhs = mp.exp(lo(Fc)*mu_ - env_dn(X, LPH))*(cosb - vals['R4_epsZ_'+X])
    rhs = 1 + vals['R4_epsM_'+X] + rest(X)
    res['QN_'+X] = mp.log(lhs/rhs); assert lhs > rhs, (X, lhs, rhs)
print('  ETA = %s, phase points L = %d, max gap %s' % (ETA, LPH, mp.nstr(g, 8)))
for k in res: print('  %s: %s' % (k, mp.nstr(res[k], 8)))
print('final_q: OK')
