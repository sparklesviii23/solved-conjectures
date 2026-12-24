# STATUS: INCOMPLETE, NOT USED IN ANY PROOF. Development version of an explicit two-saddle certificate for the
# quotients (see proof_all_n.md sec. 4.3 for what works and what does not). The R3 test segment [0.02, 0.028]
# passed; the full R3 sweep is too slow in this form, and R4 fails near the R3/R4 boundary and needs tighter
# enclosures (interval overestimation of the Hessian of G and of the arc constants).
# Quotients S/I_n, S/J_n: explicit two-saddle certificate for kappa = k/n >= 0.02 (regions R3, R4 of
# B-BC-3/proof_quot.md), for all n >= NMIN = 10^5 and c = q/n in [c0 - EPS1, c0 + EPS1], EPS1 = 2e-5 (|q - c0 n| <= 2).
# Geometry (contours, Phi bounds) follows B-BC-3/qcert.py; here every constant is explicit:
#   gamma_k = (2 pi i)^{-1} oint_Gamma p(t) t^{-k-1} dt,  p t^{-k} = e^{n phi} B,  B = A_X (1 -/+ rho^N).
#   Gamma (R3): main arc |t| = t_r, |theta| <= TH0; radial segments at +-TH0 to rho_i = mid(hull t_r); |t| = rho_i.
#   Gamma (R4): main arc |t| = t_r, |theta| <= TH0; inner arcs |t| = t_r, TH0 <= |theta| <= THJ; radial segments at
#               +-THJ from t_r to |t_c|; |t| = |t_c| for THJ <= |theta| <= pi, containing the pair arcs |theta -/+ theta_c| <= TAU.
#   Main arc and pair arcs: explicit Laplace bound (B-BC-2/asym/r4x_ideal.py header), relative errors eps_M, eps_Z.
#   Rest: |p t^{-k}| <= W e^{n Phi} (S/I; W = 2|Lam_d|^2/(|1-t|^{3/2}|1+3t|^{1/2})) or 2 e^{n Phi} (S/J),
#         and Phi - phi(t_r) <= -SIGMIN on every rest piece (certified), so rest/M_k <= LEN W e^{-SIGMIN n} sqrt(n a_r/(2pi)) / B_r.
#   R3 positivity: gamma_k >= M_k (1 - eps_M - rest/M) > 0.
#   R4: gamma_k = M_k (1 + e1) + 2 Re Z_k + e2 |Z_k| 2 + rest, |e1| <= eps_M, |e2| <= eps_Z, and
#       log(2|Z_k|/M_k) = n G + L_X + log|1-/+rho^N(t_c)| - log(1-/+rho^N(t_r)),  G = Re phi(t_c) - phi(t_r),
#       L_X = log(2|A_X(t_c)|/A_X(t_r)) + (1/2) log(a_r/|a_c|);  Taylor about the tangency point (G = G_kappa = 0, G_c = F_c).
# Output: global constants for the final inequalities (QP), (QN1), (QN2) of proof_all_n.md; checked at the end.
# Replay: python qx_cert.py [R3only|R4only] [seg=a,b] > log      (several hours on one core for the full run)
import sys, time
from qlib import *
mp.mp.dps = 30; iv.dps = 30
NMIN = 10**5
C0 = iv.mpf(list(QC0)); KS = iv.mpf(list(QKS)); c0m, ksm = mp.mpf(C0.mid), mp.mpf(KS.mid)
EPS1 = mp.mpf('2e-5'); CI = iv.mpf([c0m-EPS1, c0m+EPS1])
KAP_LO = mp.mpf('0.02'); EPS0 = mp.mpf('0.0301'); KMAXQ = c0m + EPS1
TH0 = mp.mpf('0.06'); TAU = mp.mpf('0.12'); PI = mp.pi
def hi(x): return mp.mpf(x.b)
def lo(x): return mp.mpf(x.a)
def ivr(a, b): return iv.mpf([a, b])
def split(a, b, w):
    out = []; x = a
    while x < b: y = min(b, x+w); out.append(ivr(x, y)); x = y
    return out
def rsplit(R, w=mp.mpf('1e-4')):
    a, b = lo(R), hi(R); k = int((b-a)/w) + 1
    return [iv.mpf([a+(b-a)*j/k, a+(b-a)*(j+1)/k]) for j in range(k)]
G = {}
def upd(key, val, how='max'):
    G[key] = val if key not in G else (max(G[key], val) if how == 'max' else min(G[key], val))

def parts(t, c):
    s = csq((1-t)*(1+3*t)); L = ((1-t)+s)/2; Lm = ((1-t)-s)/2
    sp = (1-3*t)/s; spp = (-3*s*s-(1-3*t)**2)/s**3; sppp = 3*(3*s*s+(1-3*t)**2)*(1-3*t)/s**5
    Lp = (-1+sp)/2; Lpp = spp/2; Lppp = sppp/2; Lmp = (-1-sp)/2
    g = Lp/L; gp = Lpp/L - g*g; gpp = Lppp/L - Lpp*Lp/L**2 - 2*g*gp
    Fp = g + t*gp + (1-c)/(1-t)**2
    Fpp = 2*gp + t*gpp + 2*(1-c)/(1-t)**3
    AI = L*L/((1-t)*s); dlogAI = 2*g + 1/(1-t) - sp/s
    rho = Lm/L; rhop = (Lmp*L - Lm*Lp)/L**2
    return dict(Fp=Fp, Fpp=Fpp, AI=AI, dlogAI=dlogAI, rho=rho, rhop=rhop)
def parts_real(R, c):     # same on the real axis (all branches agree, Lam_+ > 0)
    return parts(iv.mpc(R, iv.mpf(0)), c)

def retf_lo(B, Cj):
    # centred form: Re(t F'(t)) >= Re(t_m F'(t_m)) - sup_B |F' + t F''| * max|t - t_m|, t_m = centre of the box B
    tm = iv.mpc(iv.mpf(B.real.mid), iv.mpf(B.imag.mid))
    Pm = parts(tm, Cj); Pb = parts(B, Cj)
    rad = iv.sqrt(((hi(B.real) - lo(B.real))/2)**2 + ((hi(B.imag) - lo(B.imag))/2)**2)
    return lo((tm*Pm['Fp']).real) - hi(abs(Pb['Fp'] + B*Pb['Fpp']))*hi(rad)
def R_of(Cj, KI):
    # t_r increases in kappa and in c (dF/dkappa = -1, dF/dc = -r/(1-r), F' > 0): hull from two corner roots
    ends = []
    for cc, kk in ((lo(Cj), lo(KI)), (hi(Cj), hi(KI))):
        rm = mp.re(t_real(cc, kk))
        ok, Rp = real_root_box(iv.mpf(cc), iv.mpf(kk), rm, mp.mpf(10)**-14)
        assert ok, 'corner Krawczyk failed'
        ends.append(Rp)
    R = iv.mpf([lo(ends[0]), hi(ends[1])])
    for Rj in rsplit(R, mp.mpf('5e-5')):
        assert lo(Fpreal_iv(Rj, Cj)) > 0, "F' > 0 not certified on hull"
    return R
def phi_ref(R, Cj, KI):
    rm = iv.mpf(R.mid)
    return phi_real_iv(rm, Cj, KI) + (Freal_iv(R, Cj, KI)/R)*(R - rm)
def Fboth_abs(T, Cj, KI):
    sq = csq((1-T)*(1+3*T)); sp = (1-3*T)/sq
    Lp_, Lm_ = ((1-T)+sq)/2, ((1-T)-sq)/2
    rest = (1-Cj)*T/(1-T) - KI
    return max(hi(abs(T*(-1+sp)/2/Lp_ + rest)), hi(abs(T*(-1-sp)/2/Lm_ + rest)))
ST = {'W': 0}
def off_ok(R, TH, Cj, KI, ref, depth=0):
    # sup over radius in R, angle in TH of PhiMax - phi(t_r) < -SIGMIN; records the worst value and W = M/|1-t|
    rm = iv.mpf(R.mid); w = max(hi(R) - lo(rm), hi(rm) - lo(R))
    T = arc(R, TH)
    try:
        if hi(TH) <= mp.mpf('2.6') and w > 0:
            lip = Fboth_abs(T, Cj, KI)/lo(R)
            v = hi(PhiMax_iv(arc(rm, TH), Cj, KI) - ref) + lip*w
        else:
            v = hi(PhiMax_iv(T, Cj, KI) - ref)
    except AssertionError:
        v = mp.inf
    if v < -SIGMIN:
        # |p^{S/I} t^{-k}| = |(1-t)^{q-n-1} (Lam+^{n+2} - Lam-^{n+2})/(Lam+ - Lam-)| t^{-k}| <= W e^{n Phi},
        # W = 2 |Lam_d|^2 / (|1-t| |Lam+ - Lam-|), |Lam+ - Lam-| = sqrt(|1-t||1+3t|)  (branch-free; Lam_d = larger root)
        Mp, Mm = lam2(T); Wv = hi(2*Mp/(abs(1-T)*iv.sqrt(abs(1-T)*abs(1+3*T))))
        ST['W'] = max(ST['W'], Wv); upd('margin', v); return True
    if depth > 9: return False
    m = mp.mpf(TH.mid)
    return off_ok(R, ivr(lo(TH), m), Cj, KI, ref, depth+1) and off_ok(R, ivr(m, hi(TH)), Cj, KI, ref, depth+1)
SIGMIN = mp.mpf('1.6e-4')     # every rest piece must satisfy Phi - phi(t_r) < -SIGMIN

def laplace_consts(boxes, Cj):
    # boxes: complex interval boxes covering the arc; returns alpha, M3, M1I (|dA_I/dtheta|), Amax, rho, rho'
    al = mp.inf; M3 = 0; M1 = 0; Amax = 0; rb = 0; rpb = 0
    for TA in boxes:
        z = (1-TA)*(1+3*TA); assert lo(z.real) > 0
        Q = parts(TA, Cj)
        al = min(al, retf_lo(TA, Cj))
        M3 = max(M3, hi(abs(TA)*abs(Q['Fp'] + TA*Q['Fpp'])))
        M1 = max(M1, hi(abs(TA)*abs(Q['AI']*Q['dlogAI'])))
        Amax = max(Amax, hi(abs(Q['AI']))); rb = max(rb, hi(abs(Q['rho']))); rpb = max(rpb, hi(abs(Q['rhop'])))
    return al, M3, M1, Amax, rb, rpb
def eps_lap(al, M3, M1, Blo, aab, th, n=NMIN):
    return mp.sqrt(aab/(2*mp.pi*n))*(2*M3/(3*al**2) + 2*M1/(al*Blo)) + mp.sqrt(n*aab/(2*mp.pi))*2*mp.exp(-n*al*th**2/2)/(n*al*th)
def tinyN(rb, rpb, extra):   # N rb^{N-1} rb' * extra at N = NMIN (decreasing in N)
    return mp.exp((NMIN-1)*mp.log(rb) + mp.log(NMIN))*rpb*extra

def alpha_eff(R, Cj, th0, NP=24):
    # Re(psi(s) - psi(0)) = -h(s), h(s) = int_0^s (s-u) Re(t F'(t_r e^{iu})) du (Taylor, psi'(0) = 0).  With
    # alpha_i <= Re(tF') on the i-th of NP sub-arcs, h is bounded below piecewise; returns alpha with h(s) >= alpha s^2/2
    # for 0 <= s <= th0 (and the same for -s by conjugation), or None.
    d = th0/NP; al = []
    for i in range(NP):
        S = ivr(i*d, (i+1)*d)
        al.append(min(retf_lo(arc(Rj, S), Cj) for Rj in rsplit(R, mp.mpf('1e-4'))))
    if al[0] <= 0: return None
    best = al[0]; h = iv.mpf(0); hp = iv.mpf(0); d = iv.mpf(d); al = [iv.mpf(a) for a in al]
    for j in range(1, NP):
        h = h + hp*d + al[j-1]*d*d/2; hp = hp + al[j-1]*d          # h(s_j), h'(s_j) bounds, s_j = j d (intervals)
        h = iv.mpf(h.a); hp = iv.mpf(hp.a)                          # keep the lower ends
        # on s = s_j + u, 0 <= u <= d: h(s) >= h + hp u + al_j u^2/2 (al_j may be negative); ratio 2h/s^2 by intervals
        for i in range(8):
            U = iv.mpf([d*i/8, d*(i+1)/8])
            Rr = 2*(h + hp*U + al[j]*U*U/2)/(j*d + U)**2
            best = min(best, lo(Rr))
    return best if best > 0 else None
def main_arc(R, Cj, th0, KI=None, ref=None, NT=96):
    boxes = [arc(Rj, TH) for Rj in rsplit(R, mp.mpf('1e-4')) for TH in split(mp.mpf(0), th0, th0/NT)]
    _, M3, M1, Amax, rb, rpb = laplace_consts(boxes, Cj)
    aeff = alpha_eff(R, Cj, th0)
    assert aeff is not None and rb < 1
    Pr = parts_real(R, Cj)
    # a_r = t_r F'(t_r) <= rm F'(rm) + sup|F' + tF''| |t_r - rm|, and sup|F' + tF''| <= M3/lo(R) on the arc (theta = 0 included)
    rm = iv.mpf(R.mid); w = max(hi(R) - lo(rm), hi(rm) - lo(R))
    aab = hi((rm*parts_real(rm, Cj)['Fp']).real) + M3/lo(R)*w
    tiny = tinyN(rb, rpb, hi(R)*(Amax + 1))
    out = {}
    for X in ('I', 'J'):
        Blo = (lo(abs(Pr['AI'])) if X == 'I' else mp.mpf(1))*(1 - rb**NMIN)
        m1 = (M1*(1 + rb**NMIN) if X == 'I' else 0) + tiny
        out[X] = (eps_lap(aeff, M3, m1, Blo, aab, th0), Blo, aab)
    return out, rb

def rest_ratio(Blo, aab, W, LEN, X, sig, n=NMIN):
    pref = W if X == 'I' else mp.mpf(2)
    return LEN*pref*mp.exp(-sig*n)*mp.sqrt(n*aab/(2*mp.pi))/Blo

TH0S = [mp.mpf(x) for x in ('0.6', '0.45', '0.3', '0.2', '0.15', '0.1', '0.07', '0.05')]
def r3_try(Cj, KI, R, ref, th0):
    ma, rb = main_arc(R, Cj, th0, KI, ref, NT=24)
    if max(ma['I'][0], ma['J'][0]) > mp.mpf('0.5'): return None
    rho_i = iv.mpf(R.mid)
    if not (off_ok(R, ivr(th0, th0), Cj, KI, ref) and all(off_ok(rho_i, TH, Cj, KI, ref) for TH in split(th0, PI, mp.mpf('0.05')))):
        return None
    return ma
def r3_box(Cj, KI, depth=0):
    ma = None
    try:
        R = R_of(Cj, KI); ref = phi_ref(R, Cj, KI)
        for th0 in TH0S:
            try:
                ma = r3_try(Cj, KI, R, ref, th0)
            except AssertionError:
                ma = None
            if ma is not None: break
    except AssertionError:
        ma = None
    if ma is None:
        if depth > 14: raise SystemExit('R3 FAIL at kappa box %s c %s' % (KI, Cj))
        m = mp.mpf(KI.mid); r3_box(Cj, ivr(lo(KI), m), depth+1); r3_box(Cj, ivr(m, hi(KI)), depth+1); return
    LEN = 2*PI + 2*abs(mp.log(hi(R)/lo(R)))
    upd('LEN', LEN)
    for X in ('I', 'J'):
        eps, Blo, aab = ma[X]
        upd('R3_eps_'+X, eps); upd('Blo_min_'+X, Blo, 'min'); upd('aab_r', aab)
    upd('th0_min', th0, 'min')
    G['R3_boxes'] = G.get('R3_boxes', 0) + 1

GUESS = [mp.mpc('0.6345', '0.565')]
def r4_box(Cj, KI, depth=0):
    good = True
    try:
        tm = t_cplx(mp.mpf(Cj.mid), mp.mpf(KI.mid), GUESS[0])
        if abs(tm - GUESS[0]) > mp.mpf('0.01') or mp.im(tm) < mp.mpf('0.2'):
            tm = t_cplx(mp.mpf(Cj.mid), mp.mpf(KI.mid), mp.mpc('0.64', '0.45'))
        rad = mp.mpf('2e-5'); ok = False
        for _ in range(8):
            ok, T = cplx_root_box(Cj, KI, tm, rad)
            if ok: break
            rad *= 2
        assert ok and lo(T.imag) > 0
        R = R_of(Cj, KI); ref = phi_ref(R, Cj, KI)
        rc = abs(T); thc = iv.atan2(T.imag, T.real)
        seg = ivr(min(lo(R), lo(rc)), max(hi(R), hi(rc)))
        good = False
        for th0 in [mp.mpf(x) for x in ('0.15', '0.12', '0.1', '0.085', '0.07', '0.05')]:
            try:
                ma, rbr = main_arc(R, Cj, th0, KI, ref, NT=192)
            except AssertionError:
                continue
            if max(ma['I'][0], ma['J'][0]) > mp.mpf('0.5'): continue
            for tau in [mp.mpf(x) for x in ('0.12', '0.08', '0.05')]:
                thlo, thhi = lo(thc) - tau, hi(thc) + tau
                if thlo <= th0 + mp.mpf('0.02'): continue
                THJ = (th0 + thlo)/2
                try:
                    S = [ivr(-tau + 2*tau*j/384, -tau + 2*tau*(j+1)/384) for j in range(384)]
                    pboxes = [T*iv.mpc(iv.cos(s_), iv.sin(s_)) for s_ in S]
                    al, M3, M1, Amax, rb, rpb = laplace_consts(pboxes, Cj)
                    if not (al > 0 and rb < 1): continue
                except AssertionError:
                    continue
                if all(off_ok(R, TH, Cj, KI, ref) for TH in split(th0, THJ, mp.mpf('0.05'))) and \
                   all(off_ok(Sj, ivr(THJ, THJ), Cj, KI, ref) for Sj in rsplit(seg, mp.mpf('1e-3'))) and \
                   all(off_ok(rc, TH, Cj, KI, ref) for TH in split(THJ, thlo, mp.mpf('0.05')) + split(thhi, PI, mp.mpf('0.05'))):
                    good = True; break
            if good: break
    except AssertionError:
        good = False
    if not good:
        if depth > 6: raise SystemExit('R4 FAIL at kappa box %s c %s' % (KI, Cj))
        m = mp.mpf(KI.mid); r4_box(Cj, ivr(lo(KI), m), depth+1); r4_box(Cj, ivr(m, hi(KI)), depth+1); return
    GUESS[0] = tm
    P = parts(T, Cj); ac = T*P['Fp']; aab_c = hi(abs(ac)); assert lo(ac.real) > 0
    Pr = parts_real(R, Cj); ar = R*Pr['Fp']
    tiny = tinyN(rb, rpb, hi(rc)*(Amax + 1))
    LEN = 2*PI + 2*abs(mp.log(hi(seg)/lo(seg)))
    for X in ('I', 'J'):
        eps_M, Blo_r, aab_r = ma[X]
        Blo_c = (lo(abs(P['AI'])) if X == 'I' else mp.mpf(1))*(1 - rb**NMIN)
        m1 = (M1*(1 + rb**NMIN) if X == 'I' else 0) + tiny
        eps_Z = eps_lap(al, M3, m1, Blo_c, aab_c, tau)
        upd('R4_epsM_'+X, eps_M); upd('R4_epsZ_'+X, eps_Z); upd('Blo_min_'+X, Blo_r, 'min'); upd('aab_r', aab_r)
    upd('LEN', LEN); upd('th0_min', th0, 'min'); upd('tau_min', tau, 'min')
    dmin = max(mp.mpf(0), lo(KI) - hi(KS), lo(KS) - hi(KI))
    print('BOX4 %s %s %s %s %s %s %s' % tuple(mp.nstr(v, 20) for v in (lo(KI), hi(KI), dmin, ma['I'][0], eps_lap(al, M3, (M1*(1 + rb**NMIN)) + tiny, (lo(abs(P['AI'])))*(1 - rb**NMIN), aab_c, tau), ma['J'][0], eps_lap(al, M3, tiny, (1 - rb**NMIN), aab_c, tau))), flush=True)
    # Taylor data: Hessian of G, gradient of L_X, phase derivatives
    Fc_ = P['Fp']; Fr = Pr['Fp']; MU = 1 - Cj
    gkk = -(1/(T*Fc_)).real + 1/(R*Fr)
    gck = -(1/((1-T)*Fc_)).real + 1/((1-R)*Fr)
    gcc = -(T/((1-T)**2*Fc_)).real + R/((1-R)**2*Fr)
    upd('Gkk_hi', hi(gkk)); upd('Gkk_lo', lo(gkk), 'min'); upd('Gck', max(abs(lo(gck)), abs(hi(gck)))); upd('Gcc', max(abs(lo(gcc)), abs(hi(gcc))))
    apc = Fc_ + T*P['Fpp']; apr = Fr + R*Pr['Fpp']
    dtc_dk = 1/Fc_; dtc_dc = T/((1-T)*Fc_); dtr_dk = 1/Fr; dtr_dc = R/((1-R)*Fr)
    for X in ('I', 'J'):
        dAc = P['dlogAI'] if X == 'I' else iv.mpc(0, 0); dAr = Pr['dlogAI'] if X == 'I' else iv.mpc(0, 0)
        Lk = (dAc*dtc_dk).real - (dAr*dtr_dk).real + (apr/ar*dtr_dk).real/2 - (apc/ac*dtc_dk).real/2
        Lc = (dAc*dtc_dc).real - (dAr*dtr_dc).real + ((apr*dtr_dc - R/(1-R)**2)/ar).real/2 - ((apc*dtc_dc - T/(1-T)**2)/ac).real/2
        Dk = abs((dAc*dtc_dk).imag) + abs((apc/ac*dtc_dk).imag)/2
        rbc = hi(abs(P['rho'])); Dk_t = NMIN*mp.exp((NMIN-1)*mp.log(rbc))*hi(abs(P['rhop']))*hi(abs(dtc_dk))/(1 - rbc**NMIN)
        upd('Lk_'+X, max(abs(lo(Lk)), abs(hi(Lk)))); upd('Lc_'+X, max(abs(lo(Lc)), abs(hi(Lc)))); upd('D_'+X, hi(Dk) + Dk_t)
    Ak = (1/(T*Fc_)).imag; Ac = (1/((1-T)*Fc_)).imag
    upd('Ak', max(abs(lo(Ak)), abs(hi(Ak)))); upd('Ac', max(abs(lo(Ac)), abs(hi(Ac))))
    upd('rho_tc', hi(abs(P['rho']))); upd('rho_tr', hi(abs(Pr['rho'])))
    G['R4_boxes'] = G.get('R4_boxes', 0) + 1

def report(tag):
    print(tag, ' '.join('%s=%s' % (k, mp.nstr(v, 20)) for k, v in sorted(G.items())), ' W=%s' % mp.nstr(ST['W'], 20), flush=True)

if __name__ == '__main__':
    args = sys.argv[1:]
    segs = [tuple(mp.mpf(v) for v in a[4:].split(',')) for a in args if a.startswith('seg=')]
    t0 = time.time()
    if 'R4only' not in args:
        S3 = segs or [(KAP_LO, ksm-EPS0), (ksm+EPS0, KMAXQ)]
        for a, b in S3:
            for KI in split(a, b, mp.mpf('0.004')):
                r3_box(CI, KI); report('R3 up to %s (%.0fs)' % (mp.nstr(hi(KI), 6), time.time()-t0))
    if 'R3only' not in args:
        S4 = segs or [(ksm-EPS0, ksm+EPS0)]
        for a, b in S4:
            for i, KI in enumerate(split(a, b, mp.mpf('5e-5'))):
                r4_box(CI, KI)
                if i % 20 == 0: report('R4 up to %s (%.0fs)' % (mp.nstr(hi(KI), 8), time.time()-t0))
    report('FINAL (%.0fs)' % (time.time()-t0))
