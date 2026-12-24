# Quotient case (proof_quot.md): shared helpers.  Same exponent phi as tlib.py; q < n/2 now.
#   gamma_k = [t^k] p(t),  p(t) t^{-k} = e^{n phi(t)} A_X(t) (1 -/+ rho^N),  A_SI = A_I of tlib, A_SJ = 1.
import mpmath as mp
from mpmath import iv
from tlib import csqrt, Lam, Lamm, T0, T1, AI, h0, rephi, tphip
QC0 = ('0.438198676101709063907092748501613211606352395', '0.438198676101709063907092748501613211606495888')
QKS = ('0.164730849263454619742410513669591441427029499', '0.164730849263454619742410513669591441427675217')
def Fp(t, c, M):     # F'(t), F(t) = t phi'(t) = T0 + (1-c) T1 - kappa
    s = csqrt((1-t)*(1+3*t), M); L = ((1-t)+s)/2
    sp = (1-3*t)/s; spp = (-3*s*s-(1-3*t)**2)/s**3
    Lp = (-1+sp)/2; Lpp = spp/2
    return Lp/L + t*Lpp/L - t*(Lp/L)**2 + (1-c)/(1-t)**2
def F(t, c, k, M): return tphip(t, c, k, M)
def t_real(c, k):
    f = lambda r: mp.re(F(mp.mpc(r, 0), c, k, mp))
    lo, hi = mp.mpf('1e-9'), mp.mpf('0.999999')
    assert f(lo) < 0 < f(hi)
    for _ in range(120):
        mid = (lo+hi)/2
        if f(mid) < 0: lo = mid
        else: hi = mid
    return (lo+hi)/2
def t_cplx(c, k, g=mp.mpc('0.55', '0.55')): return mp.findroot(lambda z: F(z, c, k, mp), g)
def PhiMax(t, c, k, M):
    # max-branch exponent: log max(|Lam+|,|Lam-|) - (1-c) log|1-t| - k log|t|   (valid upper-bound exponent everywhere)
    a = abs(Lam(t, M)); b = abs(Lamm(t, M))
    m = a if M is mp and a >= b else (b if M is mp else iv.mpf([max(a.a, b.a), max(a.b, b.b)]))
    return M.log(m) - (1-c)*M.log(abs(1-t)) - k*M.log(abs(t))
def csq(z):
    # principal sqrt for iv.mpc with Re z > 0 or Im z of definite sign: x = sqrt((|z|+Re z)/2) > 0, y = Im z/(2x)
    a = abs(z); x = iv.sqrt((a + z.real)/2)
    assert x.a > 0, 'csq: Re sqrt not bounded away from 0'
    return iv.mpc(x, z.imag/(2*x))
def Fp_iv(t, c):
    s = csq((1-t)*(1+3*t)); L = ((1-t)+s)/2
    sp = (1-3*t)/s; spp = (-3*s*s-(1-3*t)**2)/s**3
    Lp = (-1+sp)/2; Lpp = spp/2
    return Lp/L + t*Lpp/L - t*(Lp/L)**2 + (1-c)/(1-t)**2
def F_iv(t, c, k):
    s = csq((1-t)*(1+3*t)); L = ((1-t)+s)/2
    dL = (-1 + (2-6*t)/(2*s))/2
    return t*dL/L + (1-c)*t/(1-t) - k
def lam2(t):
    # |Lam_+|^2 and |Lam_-|^2 (max/min branch), branch-free:  (|u|/4)(|u|+|v| +/- sqrt(2(Re(conj(u)v)+|u||v|)))
    u = 1-t; v = 1+3*t; au = abs(u); av = abs(v)
    e = u.real*v.real + u.imag*v.imag + au*av
    e = iv.mpf([max(mp.mpf(0), e.a), e.b])
    sq = iv.sqrt(2*e)
    return au/4*(au+av+sq), au/4*(au+av-sq)
def PhiMax_iv(t, c, k):
    Mp, Mm = lam2(t)
    return iv.log(Mp)/2 - (1-c)*iv.log(abs(1-t)) - k*iv.log(abs(t))
def rho2_iv(t):
    Mp, Mm = lam2(t); return Mm/Mp
def arc(R, TH):   # complex interval box covering {rho e^{i theta}: rho in R, theta in TH}
    return iv.mpc(R*iv.cos(TH), R*iv.sin(TH))
def phi_real_iv(R, c, k):   # phi at real r (all branches agree, Lam_+ > 0)
    s = iv.sqrt((1-R)*(1+3*R)); return iv.log(((1-R)+s)/2) - (1-c)*iv.log(1-R) - k*iv.log(R)
def Freal_iv(R, c, k):
    s = iv.sqrt((1-R)*(1+3*R)); L = ((1-R)+s)/2; dL = (-1+(1-3*R)/s)/2
    return R*dL/L + (1-c)*R/(1-R) - k
def Fpreal_iv(R, c):
    s = iv.sqrt((1-R)*(1+3*R)); L = ((1-R)+s)/2
    sp = (1-3*R)/s; spp = (-3*s*s-(1-3*R)**2)/s**3
    Lp = (-1+sp)/2; Lpp = spp/2
    return Lp/L + R*Lpp/L - R*(Lp/L)**2 + (1-c)/(1-R)**2
def real_root_box(c, k, rm, rad):
    # 1D Krawczyk for F(r) = 0 near rm, for all parameters in the interval boxes c, k
    R = iv.mpf([rm-rad, rm+rad]); rmi = iv.mpf(rm)
    Y = iv.mpf(1/mp.mpf(Fpreal_iv(rmi, iv.mpf(c.mid)).mid))
    K = rmi - Y*Freal_iv(rmi, c, k) + (1 - Y*Fpreal_iv(R, c))*(R - rmi)
    return (K.a > R.a and K.b < R.b), K
def cplx_root_box(c, k, tm, rad):
    Y = 1/Fp(tm, mp.mpf(c.mid), mp); Yi = iv.mpc(iv.mpf(Y.real), iv.mpf(Y.imag))
    tmi = iv.mpc(iv.mpf(tm.real), iv.mpf(tm.imag))
    T = iv.mpc(iv.mpf([tm.real-rad, tm.real+rad]), iv.mpf([tm.imag-rad, tm.imag+rad]))
    # F'(T) as the hull over a 3 x 3 grid of sub-boxes (less overestimation)
    xs = [mp.mpf(T.real.a) + (mp.mpf(T.real.b)-mp.mpf(T.real.a))*j/3 for j in range(4)]
    ys = [mp.mpf(T.imag.a) + (mp.mpf(T.imag.b)-mp.mpf(T.imag.a))*j/3 for j in range(4)]
    vals = [Fp_iv(iv.mpc(iv.mpf([xs[i], xs[i+1]]), iv.mpf([ys[j], ys[j+1]])), c) for i in range(3) for j in range(3)]
    FpT = iv.mpc(iv.mpf([min(v.real.a for v in vals), max(v.real.b for v in vals)]), iv.mpf([min(v.imag.a for v in vals), max(v.imag.b for v in vals)]))
    K = tmi - Yi*F_iv(tmi, c, k) + (1 - Yi*FpT)*(T - tmi)
    ok = (K.real.a > T.real.a and K.real.b < T.real.b and K.imag.a > T.imag.a and K.imag.b < T.imag.b)
    return ok, K
