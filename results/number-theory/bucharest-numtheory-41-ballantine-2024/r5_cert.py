# r5_cert.py -- certificate for Theorem S of proof_r5.md (not peer reviewed).
# Column (0, SB] in the tilt s and boxes [b0, b1] in beta = j s.  For every box the script evaluates explicit upper/lower
# bounds (valid for ALL s in (0, SB], beta in [b0, b1], integer j = beta/s >= 21) of the quantities of Proposition S, all
# divided by beta*kappa_a, and checks  gain - loss - Gamma > 0.
# Scaled sums: S_t[F] = t sum_{k>=1} F(k t).  For decreasing F >= 0 and 0 < t <= tb:  S_t[F] in [S_tb[F] - tb F(0), S_tb[F] + tb F(0)];
# for F of bounded variation: S_t[F] in S_tb[F] -+ 2 tb TV(F).  Float64 sums carry a relative safety factor 1e-10.
# Replay: python -I r5_cert.py SB_NPRIME BETA_MAX [WIDTH]     e.g.  python -I r5_cert.py 20000 0.30 0.01
import numpy as np, math, sys
from mpmath import mp, mpf
mp.dps = 30
bL, bD, g2, UMAX = [float(t) for t in open('r5_lemmas.out').read().split()]
bL *= 1.0001; bD *= 1.0001; g2 *= 1.0001; UMAX *= 1.0001
C = math.pi*math.sqrt(2/3); c = C/2
REL = 1e-10
UMAXU = 60.0
LEVELS = [0.25, 0.4, 0.55, 0.7, 0.85]
VA = 0.95
KD = int(sys.argv[4]) if len(sys.argv) > 4 else 20   # cutoff K0 = ceil(n/KD)
TBMIN_MAIN = 1.0e-3     # sandwich step used is max(tb, TBMIN): valid since the sandwich holds for all t <= tb'
TBMIN_TAIL = 4.0e-3
# ------------------------------------------------------------------ scaled k-sums
class Arr:
    def __init__(s_, tb):
        K = int(UMAXU/tb) + 2
        u = tb*np.arange(1, K+1, dtype=float)
        s_.tb = tb
        s_.f = u/np.expm1(u)                  # f = u/(e^u-1), decreasing, f(0)=1
        s_.g = u/(-np.expm1(-u))              # g = u/(1-e^{-u}), increasing
        s_.h = s_.f*s_.g                      # h = u^2 e^u/(e^u-1)^2, decreasing, h(0)=1
        s_.U = s_.g*s_.h                      # unimodal, U(0)=1, max <= UMAX
    def dec(s_, F, F0):
        S = s_.tb*F.sum()
        return S*(1-REL) - s_.tb*F0 - 1e-300, S*(1+REL) + s_.tb*F0 + 1e-18*max(F0, 1.0)
    def bv(s_, F, TV):
        S = s_.tb*F.sum()
        return S*(1-REL) - 2*s_.tb*TV, S*(1+REL) + 2*s_.tb*TV + 1e-18*max(TV, 1.0)
_arrcache = {}
def arr(tb):
    key = round(tb, 15)
    if key not in _arrcache: _arrcache[key] = Arr(tb)
    return _arrcache[key]
RMAX = 70
class Marks:
    """bounds valid for all t in (0, tb], beta' in [blo, bhi] (blo >= 0), j >= 21"""
    def __init__(s_, tb, blo, bhi, roots=True):
        tb = max(tb, TBMIN_MAIN if roots else TBMIN_TAIL)
        A = arr(tb); f, g, h = A.f, A.g, A.h
        P = []; E = []; fr = np.ones_like(f)
        for r in range(1, RMAX+1):
            fr = fr*f
            P.append(A.dec(fr, 1.0)); E.append(A.dec(fr*g, 1.0))  # f^r g = f^{r-1} h decreasing, value 1 at 0
        s_.P = P
        Sh = A.dec(h, 1.0)
        s_.M1 = (Sh[0]/P[0][1], Sh[1]/P[0][0])                    # M1 = S[h]/S[f]
        s_.Er_lo = [E[r][0]/P[r][1] for r in range(RMAX)]         # E_r = S[f^r g]/S[f^r] (index r-1 -> r)
        s_.Ahat = [max(0.0, P[r][1]*(s_.M1[1]-s_.Er_lo[r])) for r in range(RMAX)]  # |A_r| upper, r>=1 (A_1 = 0 anyway)
        s_.Ahat[0] = 0.0
        def Phi(rho, which):
            F = rho*f/(1-rho*f); F0 = rho/(1-rho)
            return A.dec(F, F0)[which]
        def root(target, which):
            if target <= 0: return 0.0
            lo, hi = 0.0, 0.9
            if Phi(hi, which) < target: return None
            for it in range(55):
                mid = 0.5*(lo+hi)
                if Phi(mid, which) < target: lo = mid
                else: hi = mid
            return lo if which == 1 else hi
        P1lo = P[0][0]
        rt_hi = 1.0/P1lo                                          # rho/beta <= 1/S[f]
        if roots:
            rA = root(bhi, 1)                                     # lower bound of rho at beta=bhi (Phi_hi(rA) <= bhi)
            rB = root(bhi, 0)                                     # upper bound of rho at beta=bhi
            if rB is None: s_.ok = False; return
            rBlo = root(blo, 0) if blo > 0 else 0.0
            rt_B = rt_hi if blo == 0 else min(rt_hi, rBlo/blo*(1+1e-12))
        else:
            rB = min(0.999999, bhi*rt_hi); rt_B = rt_hi
        s_.rB = rB; s_.rtB = rt_B
        # eta <= t*etahat,  etahat = sum_{r>=2} P_r rho^{r-2} (rho/beta) r(r-1)/(2 P1)
        eh = 0.0
        for r in range(2, RMAX+1):
            eh += P[r-1][1]*rB**(r-2)*rt_B*r*(r-1)/(2*P1lo)
        eh += 1e-12 + 1.1*rB**(RMAX-1)*rt_B*RMAX**3/(1-rB)**3/P1lo
        eta_abs = sum(P[r-1][1]/P1lo*rB**(r-1)*r*(r-1)/42 for r in range(2, RMAX+1)) + rB**RMAX*RMAX**3
        s_.etahat = eh
        eta = min(eta_abs, tb*eh)
        s_.rup = rB*(1+eta); s_.rtup = rt_B*(1+eta)
        s_.ok = s_.rup < 0.999
        if not s_.ok: return
        z = s_.rup*f; Z0 = s_.rup
        # V/beta <= rt_up * ( S[h f/(1-z)] + S[(g-M1)^2 f/(1-z)^2] )
        T1 = A.dec(h*f/(1-z), 1.0/(1-Z0))[1]
        D0 = 1.0/(1-Z0)**2
        Sgg = A.bv(g*h/(1-z)**2, 3*UMAX*D0)[1]                     # g^2 f/(1-z)^2 = U/(1-z)^2
        Sg = A.dec(h/(1-z)**2, D0)[0]
        S0 = A.dec(f/(1-z)**2, D0)[1]
        T2 = max(Sgg - 2*m*Sg + m*m*S0 for m in s_.M1)
        s_.Vt = s_.rtup*(T1 + max(T2, 0.0))
        # mean per beta: a/beta in [M1lo - sum |A_r| rho_up^{r-1} rt_up, M1hi]
        cl = sum(s_.Ahat[r-1]*s_.rup**(r-1) for r in range(2, RMAX+1)) + 1.1*s_.M1[1]*s_.rup**RMAX/(1-s_.rup)
        s_.at = (s_.M1[0] - cl*s_.rtup, s_.M1[1])
        # delta: delta <= beta*deltat/s with deltat <= 1/2 sum |A_r| rt_B [rho_B^{r-1} r etahat (1+tb etahat)^{r-1} + rho_B^{r-2} rt_B r(r-1)/2]
        dt = 0.0
        for r in range(2, RMAX+1):
            dt += s_.Ahat[r-1]*rt_B*(rB**(r-1)*r*eh*(1+tb*eh)**(r-1) + rB**(r-2)*rt_B*r*(r-1)/2)
        dt = 0.5*dt + 1.1*s_.M1[1]*rt_B*(1+rt_B)*rB**(RMAX-2)*RMAX**3*(1+tb*eh)**RMAX/(1-rB*(1+tb*eh))**3
        s_.dt = dt
# ------------------------------------------------------------------ l-side (column)
def kfun(Y): return 1 - 6/Y + (2*Y-1)/(Y-1)**2
def column(SBN):
    # SB = l'(SBN) upper bound: l'(N) <= c/lambda_N
    lamb = math.sqrt(SBN - 1/24); SB = c/lamb
    Yb = C*c/SB
    for it in range(50): Yb = C*c/SB*(1 - 2/Yb - 17*math.exp(-2*Yb))
    wlo = 1 - 2/Yb - 17*math.exp(-2*Yb)
    return dict(SB=SB, Yb=Yb, wlo=wlo, kb=kfun(Yb))
def eta_rad(K):
    # Rademacher remainder eta(K) = -log(1 - 1.0209 cosh(C lam/2)/M(K)), K >= 299 (decreasing)
    K = mpf(K); l = mp.sqrt(K - mpf(1)/24); y = C*l
    M = (y*mp.cosh(y) - mp.sinh(y))/(2*mp.sqrt(2)*mp.pi*l**3)
    return float(-mp.log(1 - mpf('1.0209')*mp.cosh(C*l/2)/M))
def lp_upper(y): return c/math.sqrt(y - 1/24)
# ------------------------------------------------------------------ the box check
def check(col, b0, b1, verbose=False):
    SB = col['SB']; Yb = col['Yb']; wlo = col['wlo']; kb = col['kb']
    Nh_lo = c*c*wlo*wlo; Nh_hi = c*c + SB*SB/24; Npp_lo = c*c*wlo*wlo; Npp_hi = c*c
    jmin = max(21.0, b0/SB)
    kap_lo = (1/(2*c*c))*(kb - 1e-33); kap_hi = (1/(2*c*c))*(1+1e-33)/wlo**3      # kappa_a / s^3
    tauf = 110*Yb**2*math.exp(-2*Yb)                                              # T-part relative size
    main = Marks(SB, b0, b1)
    if not main.ok: return False, 'cond', None
    at_lo, at_hi = main.at; dt = main.dt; Vt0 = main.Vt
    xa_max = b1*at_hi/Npp_lo
    if xa_max > VA: return False, 'xa', None
    # --- tilt-cell variance bounds (per beta)
    fL = 1.5*SB/Npp_lo; fD = 0.5*SB/Npp_lo
    fsm = max(fL, fD)
    Vc_sm = Marks(SB, (1-fsm)*b0, b1).Vt*(1-fsm)**-2
    Vref = Vt0
    z = 1.0
    fz = z/math.sqrt(jmin*Vref)                    # zeta/s <= fz
    Mz = Marks(SB*(1+fz), b0, b1*(1+fz)); Mzm = Marks(SB, (1-fz)*b0, b1)
    if not (Mz.ok and Mzm.ok): return False, 'condz', None
    Vc_zp = Mz.Vt; Vc_zm = Mzm.Vt*(1-fz)**-2       # (1+f)^{-2} <= 1 for the upward tilt
    f3b = g2*SB/Npp_lo + fz
    M3 = Marks(SB, (1-f3b)*b0, b1)
    Vc_3 = M3.Vt*(1-f3b)**-2
    # MGF at small tilts f*s (f = kappa_f s): log MGF <= f beta deltat + (beta/s) Vc f^2/2
    def lmgf_small(fs_coef_over_s, Vc):
        # theta = fs*s with fs = fs_coef_over_s * s  ->  f beta dt = fs_coef*s*beta*dt, (beta/s)Vc f^2/2 = beta s Vc fs_coef^2/2
        return fs_coef_over_s*SB*b1*dt + b1*SB*Vc*fs_coef_over_s**2/2
    # E_{s-theta}[u^2] * s^3/beta <= (1-f)^-2 Vc + beta s (dt + Vc fcoef)^2
    def m2_small(fcoef, Vc):
        return Vc + b1*SB*(dt + Vc*fcoef)**2
    # (1) E[u^2 e^{2 gamma_L u}] * s^3 / beta
    cL = 1.5/Npp_lo
    EuL = math.exp(lmgf_small(cL, Vc_sm))*m2_small(cL, Vc_sm)
    cD = 0.5/Npp_lo
    EuD = math.exp(lmgf_small(cD, Vc_sm))*m2_small(cD, Vc_sm)
    Eu2 = Vt0 + b1*SB*dt*dt                         # E u^2 s^3/beta
    # (2) MGF(+-zeta): log <= zeta delta + zeta^2 Vbar/2 ;  zeta*delta = fz_true*beta*dt with fz_true = z/sqrt(j Vref)
    #     zeta*delta <= z dt sqrt(beta s / Vref);  zeta^2 V/2 <= z^2 Vc/(2 Vref)
    lz = z*dt*math.sqrt(b1*SB/Vref)
    mgf_zp = math.exp(lz + z*z*Vc_zm/(2*Vref)); mgf_zm = math.exp(lz + z*z*Vc_zp/(2*Vref))
    K4 = 12*(mgf_zp + mgf_zm)*Vref**2/z**4          # E u^4 <= beta^2 K4 / s^6
    # (3) majorant extra terms (per beta, times kappa_a = kap s^3)
    eL = 4.2/(Yb*kb)*(1 + bL*VA**2)                 # e_L * N''
    eD = 2.05/(Yb*kb)*(1 + bD*VA**2)
    Eu3 = math.sqrt(Eu2*K4)                         # E|u|^3 <= beta^1.5 s^-4.5 sqrt(Eu2 K4)
    # kappa_a * B_L E u^4 / beta = kap * bL * K4 * beta s / N''^2 ; kappa_a * e_L E|u|^3 / beta = kap*(eL/N'')*sqrt(beta s)*Eu3
    BL_t = bL*K4*b1*SB/Npp_lo**2; EL_t = eL/Npp_lo*math.sqrt(b1*SB)*Eu3
    BD_t = bD*K4*b1*SB/Npp_lo**2; ED_t = eD/Npp_lo*math.sqrt(b1*SB)*Eu3
    # (4) tails: cells on phi in [0, 0.98]
    edges = [0.0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 0.95, 0.98]
    Vcell = []
    for i in range(len(edges)-1):
        p0, p1 = edges[i], edges[i+1]
        Mc = Marks(SB*(1-p0), (1-p1)*b0, (1-p0)*b1, roots=(i < 4))
        if not Mc.ok: Vcell.append(float('inf')); continue
        Vcell.append(Mc.Vt*(1-p1)**-2)
    def Wt(f):
        w = 0.0; w1 = 0.0
        for i in range(len(edges)-1):
            p0, p1 = edges[i], min(edges[i+1], f)
            if p1 <= p0: break
            w += Vcell[i]*((f-p0)**2 - (f-p1)**2)/2; w1 += Vcell[i]*(p1-p0)
        return w, w1
    def tail(v, p2, pref_pow):
        # bound of  s^{-pref_pow} * P(u > v N'')  [p2=False]  or  s^{-pref_pow}*(s^3/beta) E[u^2 1{u > v N''}]  [p2=True], all s<=SB
        best = float('inf')
        for f in [0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 0.95, 0.98]:
            w, w1 = Wt(f)
            if not math.isfinite(w): continue
            E = f*v*Npp_lo - b1*w            # exponent -E/s + f beta dt
            if E <= 0: continue
            extra = 1.0
            if p2:
                ip = max(i for i in range(len(edges)-1) if edges[i] < f)
                Vf = Vcell[ip]
                # (1-f)^-2 Vt_f + j (s dt + W1)^2 , j <= b1/s ; (s dt + W1)^2 <= (SB dt + W1)^2
                extra_c = Vf; extra_s1 = b1*(SB*dt + w1)**2      # second piece carries an extra 1/s
                # s^{-p} e^{-E/s} (A + B/s) <= at s = SB if SB <= E/(p+1)
                if SB > E/(pref_pow+1): continue
                val = math.exp(-E/SB + f*b1*dt)*SB**(-pref_pow)*(extra_c + extra_s1/SB)
            else:
                if SB > E/max(pref_pow, 1e-9) and pref_pow > 0: continue
                val = math.exp(-E/SB + f*b1*dt)*SB**(-pref_pow)
            best = min(best, val)
        return best
    Pu1 = tail(LEVELS[0], False, 0)
    # (5) Z_lo = 1 - P(u>N''/4) - (kappa_a/2) E_D ; kappa_a E_D = beta * kap * (EuD + BD_t + ED_t)
    KED = b1*kap_hi*(EuD + BD_t + ED_t)
    Zlo = 1 - Pu1 - KED/2
    if Zlo <= 0.05: return False, 'Z', None
    # (6) loss per beta (divided by kappa_a beta)
    lossm = kap_hi*(EuL + BL_t + EL_t)*(1+3e-33)
    tl = 0.0
    for i in range(len(LEVELS)-1):
        rho2 = (1-LEVELS[i+1])**-3*(1+3e-33)
        tl += kap_hi*rho2*tail(LEVELS[i], True, 0)
    # last level: l'(K0)^2 P / (kappa_a beta) <= (41 c^2/(Nh kap)) P/(s beta) ,  beta >= 21 s  -> P/(21 s^2)
    tl += (KD+1)*c*c/(Nh_lo*kap_lo)*tail(LEVELS[-1], False, 2)/21
    loss = (lossm + tl)/Zlo
    # (7) gain per beta: (at/N'') phi(x)/x - 1.5 x_d/beta - tau terms
    eps = 2.05/(Yb*kb)
    xm = xa_max
    phi = 1 - (1+xm)**-1.5*(1+eps*xm)
    gain1 = (at_lo/Npp_hi)*phi/xm
    # x_d/beta <= [ s dt/N'' + (kap/2) sqrt(beta s) MGF3 m2_3 sqrt(Vref)/(e z N'') + tails ] / Zlo
    fz3 = g2/Npp_lo                     # gamma2 = g2/N'' -> f = g2 s/N'' ; plus zeta
    l3 = (fz3*SB + 0)*b1*dt + z*dt*math.sqrt(b1*SB/Vref) + (z/math.sqrt(Vref) + math.sqrt(b1*SB)*g2/Npp_lo)**2*Vc_3/2
    m23 = Vc_3 + (math.sqrt(b1*SB)*dt + Vc_3*(z/math.sqrt(Vref) + math.sqrt(b1*SB)*g2/Npp_lo))**2
    t3 = (kap_hi/2)*math.sqrt(b1*SB)*math.exp(l3)*m23*math.sqrt(Vref)/(math.e*z*Npp_lo)
    # 2 E[u^+ 1{u>u1}] s^2/(N'' beta): <= 2 e^{-theta u1} MGF(theta+zeta)/(e zeta) ... bounded crudely by tail with p2 (u <= u^2/u1):
    # E[u^+ 1{u>u1}] <= E[u^2 1{u>u1}]/u1 ;  -> s^2/(N'' beta) * (beta/s^3)*X/(v1 N''/s^2) = X s/(v1 N''^2)
    tu = 2*tail(LEVELS[0], True, 0)*SB/(LEVELS[0]*Npp_lo**2)
    xd_b = (SB*dt/Npp_lo + t3 + tu)/Zlo
    gain = gain1 - 1.5*xd_b - 4*tauf/(21*SB)
    # (8) Gamma / (kappa_a beta)
    G1 = 1.0001/(jmin*kap_lo*(Nh_lo - SB*SB)**2)
    K0min = (Nh_lo/SB**2 - 1)/KD
    # K0 <= (x+1)/KD + 1 must leave room for the levels: K0 + 2 <= 0.15 N'' (all s <= SB)
    assert (Nh_hi + b1*at_hi)/KD + 4*SB*SB <= 0.15*Npp_lo
    assert Nh_lo/(KD*(KD+1)) >= 0.07*SB*SB   # l'(K0)^2 <= (KD+1) c^2 s^2/Nh
    assert K0min >= 299
    # s^-4 eta(K0(s)) and s^-4 e^{-e0/s} are increasing on (0, SB]: eta(K) <= K e^{-C sqrt(K-1/24)/2}*const, K0 ~ Nh/(40 s^2)
    assert SB <= (C/2)*math.sqrt(Nh_lo/(KD+1))/8
    G2 = 8*eta_rad(K0min)/(21*SB**4*kap_lo)
    # b: log b <= 2 eta + 2 l'(K0) - e0/s + 4 + 2s + s/24 + tau  - log Zlo
    e0 = c*c*wlo*(2-wlo) - C*math.sqrt((Nh_hi + b1*at_hi)/KD + 2.1*SB*SB)
    if e0 <= 0: return False, 'e0', None
    assert SB <= e0/4
    logb = 2*eta_rad(K0min) + 2*lp_upper(K0min) - e0/SB + 2*math.log(c*math.sqrt(KD/Nh_lo)) + 1e-9 + 3*SB - math.log(Zlo)
    G3 = 2*math.exp(logb)/(21*SB**4*kap_lo)
    Gam = G1 + G2 + G3
    margin = gain - loss - Gam
    info = dict(b0=b0, b1=b1, gain=gain, loss=loss, Gam=Gam, Zlo=Zlo, xa=xa_max, at=main.at, Vt=Vt0, dt=dt,
                lossm=lossm, tl=tl, xd=xd_b, EuL=EuL, Eu2=Eu2, K4=K4)
    return margin > 0, margin, info
if __name__ == "__main__":
    SBN = float(sys.argv[1]); BMAX = float(sys.argv[2]); W = float(sys.argv[3]) if len(sys.argv) > 3 else 0.01
    col = column(SBN)
    print("column: N'_b = %g  s_b = %.6g  Y_b = %.2f  omega_lo = %.6f  k(Y_b) = %.6f" % (SBN, col['SB'], col['Yb'], col['wlo'], col['kb']))
    edges = [0.0, 0.002]
    while edges[-1] < BMAX: edges.append(min(BMAX, edges[-1]*(1+W) if edges[-1] >= 0.02 else edges[-1]+0.002))
    allok = True; worst = None; nb = 0; atmax = 0.0
    for i in range(len(edges)-1):
        ok, m, info = check(col, edges[i], edges[i+1])
        nb += 1
        if not ok:
            allok = False
            print("FAIL box [%.5f, %.5f]: %s" % (edges[i], edges[i+1], m if isinstance(m, str) else "margin %.4g" % m)); sys.stdout.flush()
            if info: print("   ", {k: (round(v, 5) if isinstance(v, float) else v) for k, v in info.items()})
            break
        atmax = max(atmax, float(info['at'][1]))
        ratio = (info['loss'] + info['Gam'])/info['gain']
        if worst is None or ratio > worst[0]: worst = (ratio, edges[i], edges[i+1])
        if i % 20 == 0 or i == len(edges)-2:
            print("box [%.5f, %.5f]: gain %.4f loss %.4f Gamma %.2e Z %.4f  (loss+Gam)/gain %.4f" % (edges[i], edges[i+1], info['gain'], info['loss'], info['Gam'], info['Zlo'], ratio)); sys.stdout.flush()
    print("RESULT column N'_b=%g beta in (0, %.6f]: %d boxes, all OK = %s, worst ratio %s ATMAX %.6f" % (SBN, edges[-1] if allok else edges[i], nb, allok, worst, atmax))
