# Shared helpers for the explicit quotient certificates (proof_part1_all_n.md).
#
# t-plane set-up (B-BC-3/proof_quot.md (1.1)-(1.2), B-BC-2/proof_all_n.md section 0):
#   V_{n,q}(t) = (1-t)^{q-n} P_n(t),  P_n = (Lam+^N - Lam-^N)/((1-t) s),  N = n+2,  s = sqrt((1-t)(1+3t)),
#   Lam+- = ((1-t) +- s)/2.  beta^q_k(S/I_n) = [t^k] V_{n,q}.   For the cycle Q_n = Lam+^n + Lam-^n.
#   On a branch-continuous region:  V t^{-k} = e^{n phi(t)} B(t),  phi = log Lam+ - (1-c) log(1-t) - kappa log t,
#   B = A_I (1 - rho^N) (path),  B = 1 + rho^n (cycle),  A_I = Lam+^2/((1-t) s),  rho = Lam-/Lam+.
#   F = t phi' = T0 + (1-c) T1 - kappa,  T0 = t Lam'/Lam,  T1 = t/(1-t).  a(t) = t F'(t).
# Everything is outward-rounded mpmath.iv arithmetic unless a name ends in _mp.
import mpmath as mp
from mpmath import iv

from mpmath import libmp
# End points, rounded outward to the working precision.  (mp.mpf(x.a) truncates an end point of higher precision, e.g.
# the 50-digit enclosures of qconst.py, so hi() could fall below the true upper end; directed rounding avoids that.)
def lo(x):
    if not hasattr(x, '_mpi_'): x = iv.mpf(x)
    return mp.mpf(libmp.mpf_pos(x._mpi_[0], mp.mp.prec, libmp.round_floor))
def hi(x):
    if not hasattr(x, '_mpi_'): x = iv.mpf(x)
    return mp.mpf(libmp.mpf_pos(x._mpi_[1], mp.mp.prec, libmp.round_ceiling))
def ivm(a, b): return iv.mpf([min(a, b), max(a, b)])
def hull(x, y): return iv.mpf([min(x.a, y.a), max(x.b, y.b)])
def absmax(x): return max(abs(lo(x)), abs(hi(x)))
# Final combinations: the certificates combine enclosure endpoints (upper bounds u, lower bounds l) into totals.
# These combinations are evaluated in iv as well, with each endpoint entered as a thin interval I(u), and the result is
# read off with hi() for an upper bound and lo() for a lower bound.  So the totals are outward rounded too.
def I(x): return iv.mpf(x)
def grid(a, b, n):
    # n+1 subdivision points of [a, b] with the end points exactly a and b (adjacent pieces share their end points)
    return [a] + [a + (b - a)*i/n for i in range(1, n)] + [b]
PI_HI = hi(iv.pi)                 # >= pi: the rest pieces run to PI_HI, so no sliver below pi is left out

def csq(z):
    # principal sqrt of an iv.mpc with Re z > 0 on the whole box (asserted): x = sqrt((|z|+Re z)/2) > 0, y = Im z/(2x)
    a = abs(z); x = iv.sqrt((a + z.real)/2)
    if not x.a > 0: raise ValueError('csq: Re sqrt not bounded away from 0')
    return iv.mpc(x, z.imag/(2*x))

def parts(t, c):
    # principal-branch quantities at a complex box t (needs Re((1-t)(1+3t)) > 0 there), c an interval
    s = csq((1-t)*(1+3*t)); L = ((1-t)+s)/2; Lm = ((1-t)-s)/2
    sp = (1-3*t)/s; spp = (-3*s*s-(1-3*t)**2)/s**3
    Lp = (-1+sp)/2; Lpp = spp/2; Lmp = (-1-sp)/2
    g = Lp/L; gp = Lpp/L - g*g
    sppp = 3*(3*s*s+(1-3*t)**2)*(1-3*t)/s**5; Lppp = sppp/2
    gpp = Lppp/L - Lpp*Lp/L**2 - 2*g*gp
    T0 = t*g; T1 = t/(1-t)
    Fp = g + t*gp + (1-c)/(1-t)**2
    Fpp = 2*gp + t*gpp + 2*(1-c)/(1-t)**3
    AI = L*L/((1-t)*s)
    dlogAI = 2*g + 1/(1-t) - sp/s
    rho = Lm/L; rhop = (Lmp*L - Lm*Lp)/L**2
    return dict(s=s, L=L, Lm=Lm, T0=T0, T1=T1, Fp=Fp, Fpp=Fpp, AI=AI, dlogAI=dlogAI, rho=rho, rhop=rhop)

def real_parts(R, c):
    # same at a real interval R in (0,1) (all quantities real, rho in (-1,0))
    s = iv.sqrt((1-R)*(1+3*R)); L = ((1-R)+s)/2; Lm = ((1-R)-s)/2
    sp = (1-3*R)/s; spp = (-3*s*s-(1-3*R)**2)/s**3
    Lp = (-1+sp)/2; Lpp = spp/2
    g = Lp/L; gp = Lpp/L - g*g
    T0 = R*g; T1 = R/(1-R)
    Fp = g + R*gp + (1-c)/(1-R)**2
    AI = L*L/((1-R)*s)
    return dict(s=s, L=L, Lm=Lm, T0=T0, T1=T1, Fp=Fp, AI=AI, rho=Lm/L, logL=iv.log(L))

def polar(R, TH):   # complex box containing {r e^{i theta}: r in R, theta in TH}
    return iv.mpc(R*iv.cos(TH), R*iv.sin(TH))

def lam2_polar(R, C):
    # |Lam_max|^2, |Lam_min|^2 on |t| = r, cos(theta) = C (branch free):  u = 1-t, v = 1+3t,
    # M^2 = (|u|/4)(|u| + |v| +- sqrt(2(Re(conj(u) v) + |u||v|))),  Re(conj(u) v) = 1 + 2rC - 3r^2.
    au2 = 1 - 2*R*C + R*R; av2 = 1 + 6*R*C + 9*R*R
    au2 = iv.mpf([max(au2.a, mp.mpf(0)), au2.b]); av2 = iv.mpf([max(av2.a, mp.mpf(0)), av2.b])
    au = iv.sqrt(au2); av = iv.sqrt(av2)
    e = 1 + 2*R*C - 3*R*R + au*av
    e = iv.mpf([max(mp.mpf(0), e.a), e.b])
    sq = iv.sqrt(2*e)
    Mp = au/4*(au+av+sq); Mm = au/4*(au+av-sq)
    Mm = iv.mpf([max(mp.mpf(0), Mm.a), max(mp.mpf(0), Mm.b)])
    return Mp, Mm, au, av

def D_plain(R, C, c, logLr, log1mr):
    # D(r, theta; c) = log M(re^{i theta}) - log Lam(r) - (1-c)(log|1-t| - log(1-r)), plain interval evaluation
    Mp, Mm, au, av = lam2_polar(R, C)
    return iv.log(Mp)/2 - logLr - (1-c)*(iv.log(au) - log1mr)

def W_path(R, C, N):
    # upper bound for W = M^2 (1 + rho_m^N)/(|1-t|^{3/2} |1+3t|^{1/2}), where |P_n(t)| |1-t|^{q-n}|t|^{-k} <= e^{n Phi} W;
    # None if |1+3t| is not bounded away from 0 (then use W_path_n2)
    Mp, Mm, au, av = lam2_polar(R, C)
    if not av.a > 0: return None
    rm2 = Mm/Mp
    f = 1 + iv.exp(N*iv.log(I(hi(rm2)))/2) if hi(rm2) < 1 else I(2)
    return hi(Mp/(au*iv.sqrt(au)*iv.sqrt(av))*f)

def W_path_n2(R, C):
    # alternative: |P_n| <= (n+2) M^{n+1}/|1-t|, i.e. factor (n+2) M/|1-t|; returns the upper bound of M/|1-t|
    Mp, Mm, au, av = lam2_polar(R, C)
    return hi(iv.sqrt(Mp)/au)

def W_cyc(R, C, n):
    # |Q_n| |1-t|^{q-n}|t|^{-k} <= e^{n Phi} (1 + rho_m^n)
    Mp, Mm, au, av = lam2_polar(R, C)
    rm2 = Mm/Mp
    return hi(1 + iv.exp(n*iv.log(I(hi(rm2)))/2)) if hi(rm2) < 1 else mp.mpf(2)

def Fk0(t, c):
    # T0 + (1-c) T1 at a complex box t (principal branch); also returns rho = Lam-/Lam+
    s = csq((1-t)*(1+3*t)); L = ((1-t)+s)/2
    Lp = (-1 + (1-3*t)/s)/2
    return t*Lp/L + (1-c)*t/(1-t), ((1-t)-s)/(2*L)

def Fk0_real(R, c):
    s = iv.sqrt((1-R)*(1+3*R)); L = ((1-R)+s)/2
    Lp = (-1 + (1-3*R)/s)/2
    return R*Lp/L + (1-c)*R/(1-R)

def principal_ok(t):
    # Re((1-t)(1+3t)) > 0 on the box: principal sqrt analytic there
    z = (1-t)*(1+3*t)
    return z.real.a > 0

def D_upper(R, TH, c, rm, thm):
    # upper bound of D(r, theta; c) over r in R, theta in TH (both intervals; rm, thm thin midpoints):
    # min of the plain interval value and the mean-value form in (u, theta) = (log r, theta), the latter only where
    # the principal branch is analytic and |rho| < 1 (so that D is smooth and equals the principal-branch expression).
    C = iv.cos(TH)
    sR = iv.sqrt((1-R)*(1+3*R)); logLR = iv.log(((1-R)+sR)/2)
    d1 = hi(D_plain(R, C, c, logLR, iv.log(1-R)))
    t = polar(R, TH)
    if principal_ok(t):
        G, rho = Fk0(t, c)
        if hi(abs(rho)) < 1:
            Gr = Fk0_real(R, c)
            du = G.real - Gr; dth = -G.imag
            sm = iv.sqrt((1-rm)*(1+3*rm)); D0 = D_plain(rm, iv.cos(thm), c, iv.log(((1-rm)+sm)/2), iv.log(1-rm))
            d2 = hi(D0 + du*(iv.log(R) - iv.log(rm)) + dth*(TH - thm))
            return min(d1, d2)
    return d1

# ---------------- sigma-coordinates (fewer cancellations) ----------------
# sigma = sqrt((1+3t)/(1-t)) (principal, Re sigma >= 0),  t = (sigma^2-1)/(sigma^2+3),  1-t = 4/(sigma^2+3),
# s = (1-t) sigma,  Lam+- = (1-t)(1 +- sigma)/2,  rho = (1-sigma)/(1+sigma),  A_I = (1+sigma)^2/(4 sigma),
# T0 + (1-c) T1 = h(sigma) - c (sigma^2-1)/4,  h = (sigma^2 - sigma + 3 - 3/sigma)/8,
# t d/dt = m(sigma) d/dsigma,  m = (sigma^3 + 2 sigma - 3/sigma)/8,
# a = t F'(t) = m (h' - c sigma/2),  h' - c sigma/2 = ((2-4c) sigma - 1 + 3/sigma^2)/8,
# t (F' + t F'') = t d/dt a = m a_sigma,  a_sigma = m' (h' - c sigma/2) + m ((2 - 4c) - 6/sigma^3)/8,
# m' = (3 sigma^2 + 2 + 3/sigma^2)/8.   On |t| = r:  D = log(|1+sigma|/(1+sigma_r)) + c (log|1-t| - log(1-r)).
def sig_box(T): return csq(-3 + 4/(1-T))          # (1+3t)/(1-t) = -3 + 4/(1-t)
def sig_real(R): return iv.sqrt(-3 + 4/(1-R))      # increasing in R, so this is tight
def G_s(S, c): return ((1-2*c)*S*S - S + 3 + 2*c - 3/S)/8          # = h - c(sigma^2-1)/4 = T0 + (1-c) T1 = F + kappa
def m_s(S): return (S*S*S + 2*S - 3/S)/8
def a_s(S, c): return m_s(S)*(((2-4*c)*S - 1 + 3/(S*S))/8)
def da_s(S, c):   # t d/dt a = m a_sigma
    hp = ((2-4*c)*S - 1 + 3/(S*S))/8
    return m_s(S)*((3*S*S + 2 + 3/(S*S))/8*hp + m_s(S)*((2-4*c) - 6/(S*S*S))/8)
def A_s(S): return (1+S)**2/(4*S)
def dA_s(S): return (S*S - 1)/(4*S*S)
def rho_s(S): return (1-S)/(1+S)
def drho_s(S): return -2/(1+S)**2

def D_upper_s(R, TH, c, rm, thm):
    # as D_upper, with the mean-value form in sigma-coordinates
    C = iv.cos(TH)
    sR = iv.sqrt((1-R)*(1+3*R)); logLR = iv.log(((1-R)+sR)/2)
    d1 = hi(D_plain(R, C, c, logLR, iv.log(1-R)))
    t = polar(R, TH)
    z = -3 + 4/(1-t)
    if z.real.a > 0 or z.imag.a > 0 or z.imag.b < 0:
        try:
            S = csq(z)
        except ValueError:
            return d1
        G = G_s(S, c); Gr = G_s(sig_real(R), c)
        du = G.real - Gr; dth = -G.imag
        sm = iv.sqrt((1-rm)*(1+3*rm)); D0 = D_plain(rm, iv.cos(thm), c, iv.log(((1-rm)+sm)/2), iv.log(1-rm))
        d2 = hi(D0 + du*(iv.log(R) - iv.log(rm)) + dth*(TH - thm))
        return min(d1, d2)
    return d1

def a_sig(S, c):   # d a / d sigma
    hp = ((2-4*c)*S - 1 + 3/(S*S))/8
    return (3*S*S + 2 + 3/(S*S))/8*hp + m_s(S)*((2-4*c) - 6/(S*S*S))/8

def a_mv(R, TH, c):
    # enclosure of a = t F'(t) on the polar box (R, TH): intersection of the direct value and the complex
    # mean-value form a(sigma_m) + a_sigma(S) (S - sigma_m)   (S = sigma-box, convex; integral form of the remainder)
    T = polar(R, TH); S = sig_box(T)
    rm = iv.mpf((lo(R)+hi(R))/2); tm = iv.mpf((lo(TH)+hi(TH))/2)
    Sm = sig_box(polar(rm, tm))
    A1 = a_s(S, c); A2 = a_s(Sm, c) + a_sig(S, c)*(S - Sm)
    re = iv.mpf([max(A1.real.a, A2.real.a), min(A1.real.b, A2.real.b)])
    im = iv.mpf([max(A1.imag.a, A2.imag.a), min(A1.imag.b, A2.imag.b)])
    return iv.mpc(re, im), S
