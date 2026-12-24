# Quotient case, regions R3 and R4 of proof_quot.md (interval arithmetic, mpmath.iv).
# Parameters: c = q/n in [c0 - EPS1, c0 + EPS1] (|q - c0 n| <= 3, n >= 10^8), kappa = k/n.
# R3: kappa in [KAP_LO, kappa* - EPS0] u [kappa* + EPS0, c0 + EPS1].  Contour: circle |t| = t_r(c,kappa).
#     (M) main arc |theta| <= TH0: Re(t F'(t)) >= LAM > 0 and |rho| < 1;  (O) TH0 <= theta <= pi: PhiMax - phi(t_r) < 0.
# R4: |kappa - kappa*| <= EPS0.  Contour: |t| = t_r for |theta| <= THJ, |t| = |t_c| for THJ <= |theta| <= pi,
#     radial segments at +-THJ.  Checks (M), inner arc, segment, outer arc off the pair arc, concavity on the
#     pair arc |theta - theta_c| <= TAU, and interval bounds on the Hessian of the saddle gap G = Re phi(t_c) - phi(t_r).
# Replay: python3 qcert.py noR4   (R3 and constants);  python3 qcert.py R4only r4seg=a,b verbose   (R4 on [a,b]);
#         see verify_quot.sh for the four R4 segments and qcert_R4_post.py for the coverage check
import sys
from qlib import *
mp.mp.dps = 30; iv.dps = 30
C0 = iv.mpf(list(QC0)); KS = iv.mpf(list(QKS)); c0m, ksm = mp.mpf(C0.mid), mp.mpf(KS.mid)
EPS1 = mp.mpf('3e-8'); CI = iv.mpf([c0m-EPS1, c0m+EPS1])
KAP_LO = mp.mpf('0.02'); EPS0 = mp.mpf('0.0301'); EPS4 = EPS0; TH0 = mp.mpf('0.2'); THJ = mp.mpf('0.35'); TAU = mp.mpf('0.2')
KMAX = mp.mpf('0.44'); PI = mp.pi; stat = {'margin': -mp.inf, 'lam': mp.inf, 'rho': 0, 'boxes': 0}
def ivr(a, b): return iv.mpf([a, b])
def Fboth_abs(T, KI):
    # max over the branches b = +,- of |F_b(t)|, F_b = t Lam_b'/Lam_b + (1-c) t/(1-t) - kappa (complex intervals);
    # |d/d rho PhiMax(rho e^{i theta})| <= max_b |F_b(t)| / rho
    sq = csq((1-T)*(1+3*T)); sp = (1-3*T)/sq
    Lp_, Lm_ = ((1-T)+sq)/2, ((1-T)-sq)/2
    rest = (1-CI)*T/(1-T) - KI
    return max(abs(T*(-1+sp)/2/Lp_ + rest).b, abs(T*(-1-sp)/2/Lm_ + rest).b)
def off_ok(R, TH, KI, ref, depth=0):
    # sup over rho in R, theta in TH of PhiMax(rho e^{i theta}) - phi(t_r) < 0, phi(t_r) >= ref.a
    rm = iv.mpf(R.mid); w = max(R.b - rm.a, rm.b - R.a)
    if TH.b <= mp.mpf('2.6'):
        T = arc(R, TH)
        lip = Fboth_abs(T, KI)/R.a           # |d/d rho PhiMax| <= max_b |F_b(t)|/rho
        v = (PhiMax_iv(arc(rm, TH), CI, KI) - ref).b + lip*w
    else:
        v = (PhiMax_iv(arc(R, TH), CI, KI) - ref).b
    if v < 0: stat['margin'] = max(stat['margin'], v); return True
    if depth > 9: return False
    m = mp.mpf(TH.mid)
    return off_ok(R, ivr(TH.a, m), KI, ref, depth+1) and off_ok(R, ivr(m, TH.b), KI, ref, depth+1)
def conc_ok(R, TH, depth=0):
    T = arc(R, TH)
    try:
        lam = (T*Fp_iv(T, CI)).real.a; rho = rho2_iv(T).b
    except AssertionError:
        lam, rho = -1, 2
    if lam > 0 and rho < 1:
        stat['lam'] = min(stat['lam'], lam); stat['rho'] = max(stat['rho'], rho); return True
    if depth > 8: return False
    m = mp.mpf(TH.mid)
    return conc_ok(R, ivr(TH.a, m), depth+1) and conc_ok(R, ivr(m, TH.b), depth+1)
def rsplit(R, w=mp.mpf('1e-4')):
    a, b = mp.mpf(R.a), mp.mpf(R.b); k = int((b-a)/w) + 1
    return [iv.mpf([a+(b-a)*j/k, a+(b-a)*(j+1)/k]) for j in range(k)]
def main_arc(R):
    # largest th0 in the list for which (M) holds on [0, th0] for every radius in R; the main arc shrinks near
    # the Stokes line
    for th0 in ('0.2', '0.15', '0.1', '0.07', '0.05', '0.035'):
        th0 = mp.mpf(th0)
        if all(conc_ok(Rj, TH) for Rj in rsplit(R) for TH in split(mp.mpf(0), th0, th0/4)):
            stat['th0'] = min(stat.get('th0', 1), th0); return th0
    return None
def split(a, b, w):
    out = []; x = a
    while x < b: y = min(b, x+w); out.append(ivr(x, y)); x = y
    return out
def R_of(KI):
    # t_r is increasing in kappa and in c (dF/dkappa = -1, dF/dc = -r/(1-r), F' > 0), so on the box it lies in
    # [t_r(c_lo, k_lo), t_r(c_hi, k_hi)]; the corner roots are enclosed by point Krawczyk tests, and F' > 0 is
    # checked on the hull (uniqueness).
    ends = []
    for cc, kk in ((CI.a, KI.a), (CI.b, KI.b)):
        rm = mp.re(t_real(mp.mpf(cc), mp.mpf(kk)))
        ok, Rp = real_root_box(iv.mpf(cc), iv.mpf(kk), rm, mp.mpf(10)**-14)
        if not ok: raise AssertionError('corner Krawczyk failed')
        ends.append(Rp)
    R = iv.mpf([ends[0].a, ends[1].b])
    npc = int(mp.mpf((R.b - R.a).b)/mp.mpf('5e-5')) + 1
    for j in range(npc):
        wR = mp.mpf((R.b-R.a).b); Rj = iv.mpf([mp.mpf(R.a) + wR*j/npc, min(mp.mpf(R.b), mp.mpf(R.a) + wR*(j+1)/npc)])
        if not Fpreal_iv(Rj, CI).a > 0: raise AssertionError('F\' > 0 not certified on hull')
    return R
def phi_ref(R, KI):
    # centred form: phi(t_r) in phi(r_m) + phi'(R)(R - r_m), phi'(r) = F(r)/r  (t_r in R)
    rm = iv.mpf(R.mid)
    return phi_real_iv(rm, CI, KI) + (Freal_iv(R, CI, KI)/R)*(R - rm)
def r3_box(KI, depth=0):
    try:
        R = R_of(KI); ref = phi_ref(R, KI)
    except AssertionError:
        R = None
    th0 = main_arc(R) if R is not None else None
    # contour: main arc on |t| = t_r (|theta| <= th0), radial segments at +-th0 to the fixed radius rho_i = mid R,
    # then the circle |t| = rho_i
    rho = iv.mpf(R.mid) if R is not None else None
    good = th0 is not None and off_ok(R, ivr(th0, th0), KI, ref) and \
           all(off_ok(rho, TH, KI, ref) for TH in split(th0, PI, mp.mpf('0.05')))
    if good: stat['boxes'] += 1; return
    if depth > 13: raise SystemExit('R3 FAIL at kappa box %s' % KI)
    m = mp.mpf(KI.mid); r3_box(ivr(KI.a, m), depth+1); r3_box(ivr(m, KI.b), depth+1)
ARGS = [x for x in sys.argv[1:] if x.startswith('seg=')]
SEGS = [tuple(mp.mpf(v) for v in x[4:].split(',')) for x in ARGS] if ARGS else \
       ((KAP_LO, ksm-EPS0), (ksm+EPS0, c0m+EPS1))
for a, b in (() if 'R4only' in sys.argv else SEGS):
    for KI in split(a, b, mp.mpf('0.004')):
        r3_box(KI); print('  R3 done up to kappa %s (%d boxes)' % (mp.nstr(KI.b, 5), stat['boxes']), flush=True)
print('R3: %d kappa-boxes certified on %s' % (stat['boxes'], [(mp.nstr(a, 6), mp.nstr(b, 6)) for a, b in SEGS]))
print('    worst off-arc margin %s, min Re(tF\') on main arcs %s, max |rho|^2 %s, smallest main arc %s' % (mp.nstr(stat['margin'], 5), mp.nstr(stat['lam'], 5), mp.nstr(stat['rho'], 5), stat.get('th0')))
# ---------------- R4 ----------------
stat = {'margin': -mp.inf, 'lam': mp.inf, 'rho': 0, 'boxes': 0}
Hs = {'kk': -mp.inf, 'ck': [mp.inf, -mp.inf], 'cc': [mp.inf, -mp.inf]}; GUESS = [mp.mpc('0.6345', '0.565')]
def r4_box(KI, depth=0):
    tm = t_cplx(c0m, mp.mpf(KI.mid), GUESS[0])
    if abs(tm - GUESS[0]) > mp.mpf('0.01') or mp.im(tm) < mp.mpf('0.2'):   # guard against jumping to another root
        tm = t_cplx(c0m, mp.mpf(KI.mid), mp.mpc('0.64', '0.45'))
    GUESS[0] = tm
    ok = False; rad = mp.mpf('2e-5')
    try:
        R = R_of(KI)
        for _ in range(7):
            ok, T = cplx_root_box(CI, KI, tm, rad)
            if ok: break
            rad *= 2
    except AssertionError:
        ok = False
    good = ok
    if good:
        ref = phi_ref(R, KI); rc = abs(T); thc = iv.atan2(T.imag, T.real)
        th0 = main_arc(R); good = th0 is not None
        tau = None
        if good:
            # (a) whole outer circle below phi(t_r): no pair arc needed (the box is exponentially safe)
            lo = mp.mpf(thc.a) - mp.mpf('0.2'); thj = (th0 + lo)/2
            seg = ivr(min(R.a, rc.a), max(R.b, rc.b))
            good = all(off_ok(R, TH, KI, ref) for TH in split(th0, thj, mp.mpf('0.05'))) and \
                   all(off_ok(Sj, ivr(thj, thj), KI, ref) for Sj in rsplit(seg, mp.mpf('1e-3')))
            if good and all(off_ok(rc, TH, KI, ref) for TH in split(thj, PI, mp.mpf('0.05'))):
                stat['nopair'] = stat.get('nopair', 0) + 1
            elif good:
                # (b) concavity on a pair arc |theta - theta_c| <= tau, strict inequality on the rest
                for tt in ('0.2', '0.15', '0.1', '0.07', '0.05', '0.035', '0.025'):
                    tt = mp.mpf(tt); lo2, hi2 = mp.mpf(thc.a) - tt, mp.mpf(thc.b) + tt
                    if lo2 > thj and all(conc_ok(rc, TH) for TH in split(lo2, hi2, (hi2-lo2)/8)):
                        tau = tt; break
                good = tau is not None and \
                       all(off_ok(rc, TH, KI, ref) for TH in split(thj, lo2, mp.mpf('0.05')) + split(hi2, PI, mp.mpf('0.05')))
                if good: stat['tau'] = min(stat.get('tau', 1), tau)
    if not good:
        if depth > 6: raise SystemExit('R4 FAIL at kappa box %s' % KI)
        m = mp.mpf(KI.mid); r4_box(ivr(KI.a, m), depth+1); r4_box(ivr(m, KI.b), depth+1); return
    stat['boxes'] += 1
    Ft = Fp_iv(T, CI); Fr = Fpreal_iv(R, CI)
    gkk = -(1/(T*Ft)).real + 1/(R*Fr)
    gck = -(1/((1-T)*Ft)).real + 1/((1-R)*Fr)
    gcc = -(T/((1-T)**2*Ft)).real + R/((1-R)**2*Fr)
    print('  BOX %s %s pair=%d gkk_hi=%s gck=[%s,%s] gcc=[%s,%s]' % (mp.nstr(mp.mpf(KI.a), 20), mp.nstr(mp.mpf(KI.b), 20), tau is not None,
          mp.nstr(mp.mpf(gkk.b), 8), mp.nstr(mp.mpf(gck.a), 8), mp.nstr(mp.mpf(gck.b), 8), mp.nstr(mp.mpf(gcc.a), 8), mp.nstr(mp.mpf(gcc.b), 8)), flush=True)
    if tau is None: return   # box without pair arc: covered as in R3, the Hessian of G is not used there
    Hs['kk'] = max(Hs['kk'], gkk.b); Hs['ck'] = [min(Hs['ck'][0], gck.a), max(Hs['ck'][1], gck.b)]; Hs['cc'] = [min(Hs['cc'][0], gcc.a), max(Hs['cc'][1], gcc.b)]
R4A = [x for x in sys.argv[1:] if x.startswith('r4seg=')]
R4LO, R4HI = (tuple(mp.mpf(v) for v in R4A[0][6:].split(',')) if R4A else (ksm-EPS4, ksm+EPS4))
import time as _time
for i, KI in enumerate([] if (ARGS or 'noR4' in sys.argv) else split(R4LO, R4HI, mp.mpf('1.5e-5'))):
    _t0 = _time.time(); _b0 = stat['boxes']; r4_box(KI)
    if 'verbose' in sys.argv: print('  box %s: %d leaves, %.1f s' % (mp.nstr(KI.a, 8), stat['boxes']-_b0, _time.time()-_t0), flush=True)
    if i % 200 == 0: print('  R4 done up to kappa %s (%d boxes)' % (mp.nstr(KI.b, 6), stat['boxes']), flush=True)
print('R4: %d boxes, |kappa - kappa*| <= %s: contour certified; worst margin %s, min Re(tF\') %s, max |rho|^2 %s, smallest main arc %s, smallest pair arc %s, boxes without pair arc %s' %
      (stat['boxes'], EPS0, mp.nstr(stat['margin'], 5), mp.nstr(stat['lam'], 5), mp.nstr(stat['rho'], 5), stat.get('th0'), stat.get('tau'), stat.get('nopair', 0)))
print('    G_kk <= %s,  G_ck in [%s, %s],  G_cc in [%s, %s]' % (mp.nstr(Hs['kk'], 6), mp.nstr(Hs['ck'][0], 5), mp.nstr(Hs['ck'][1], 5), mp.nstr(Hs['cc'][0], 5), mp.nstr(Hs['cc'][1], 5)))
assert Hs['kk'] < 0
# constants at the tangency point
R = real_root_box(C0, KS, mp.re(t_real(c0m, ksm)), mp.mpf(10)**-14)[1]
ok, T = cplx_root_box(C0, KS, t_cplx(c0m, ksm), mp.mpf(10)**-14); assert ok
G0 = rephi(T, C0, KS, iv) - phi_real_iv(R, C0, KS); Gk0 = -iv.log(abs(T)) + iv.log(R)
Fc = iv.log(abs(1-T)) - iv.log(1-R)
Lr = lambda A: iv.log(A/iv.sqrt(R*Fpreal_iv(R, C0)))
AIr = (((1-R)+iv.sqrt((1-R)*(1+3*R)))/2)**2/((1-R)*iv.sqrt((1-R)*(1+3*R)))
sT = csq((1-T)*(1+3*T)); AIc = (((1-T)+sT)/2)**2/((1-T)*sT)
Lc = lambda A: iv.log(2*abs(A)/iv.sqrt(abs(T*Fp_iv(T, C0))))
c1SI = -(Lc(AIc) - Lr(AIr))/Fc; c1SJ = -(Lc(iv.mpf(1)) - Lr(iv.mpf(1)))/Fc; dQ = c1SI - c1SJ
th = iv.atan2(T.imag, T.real)/(2*iv.pi)
for nm, X in (('gap', G0), ('G_kappa', Gk0), ('F_c', Fc), ('c1 SI', c1SI), ('c1 SJ', c1SJ), ('delta_Q', dQ), ('1-delta_Q', 1-dQ), ('theta_Q', th)):
    print('  %-9s in [%s, %s]' % (nm, mp.nstr(mp.mpf(X.a), 22), mp.nstr(mp.mpf(X.b), 22)))
assert abs(G0).b < mp.mpf(10)**-15 and abs(Gk0).b < mp.mpf(10)**-15
print('qcert: OK')
