# r6_proto.py -- NOT a proof.  Float prototype of the one-variable saddle point of proof_r6.md.
#   Lambda_j(t) = log h_j(x(e^{-t})) and its t-derivatives up to order 4 by Newton's identity carried with
#   Taylor jets (float64, scaled variables rho*x_k).  Saddle: n = N'(t) + a(t), N'(t) = c^2/t^2 - 1/(2t) + 1/24,
#   a = -Lambda'.  Predicted (log I)'' = -1/A - D/(2A^3) + B^2/A^4 with A, B, D = Phi'', Phi''', Phi'''' and
#   Phi = c^2/t + (1/2) log t - t/24 + Lambda_j(t).  Compared with kappa(n) = -ell''(n) and, for n <= S, with the
#   exact second differences from the r4_etable table.
# Usage: python -I r6_proto.py [etable S]
import numpy as np, math, sys
from mpmath import mp, mpf
mp.dps = 40
C = math.pi*math.sqrt(2/3); c = C/2

def jet_mul(a, b):
    r = np.zeros(5)
    for d in range(5):
        r[d] = sum(a[e]*b[d-e] for e in range(d+1))
    return r

def jet_log(a):  # log of jet a (a[0] > 0): coefficients of log(a0 (1+u)), returns Taylor coeffs
    u = a/a[0]; u[0] = 0.0
    # log(1+u) = u - u^2/2 + u^3/3 - u^4/4
    r = np.zeros(5); p = np.zeros(5); p[0] = 1.0
    for m in range(1, 5):
        p = jet_mul(p, u)
        r += ((-1)**(m+1)/m)*p
    r[0] = math.log(a[0])
    return r

def Lambda_jet(t, j):
    """Taylor coefficients (d-th derivative / d!) of Lambda_j at t, d = 0..4.  Variables z_k = x_k/x_1 (<= 1),
    h_j(x) = x_1^j h_j(z); Newton's identity in log-scale with normalised jets."""
    K = int(60/t) + 10
    k = np.arange(1, K+1, dtype=float); q = np.exp(-t*k); om = -np.expm1(-t*k)
    x = k*q/om; w = k/om; v = k*k*q/om**2
    u3 = k**3*q*(1+q)/om**3; u4 = k**4*q*(1+4*q+q*q)/om**4
    lx = [np.log(x), -w, v/2, -u3/6, u4/24]
    lz = [lx[d] - lx[d][0] for d in range(5)]
    z = np.exp(lz[0])
    lzz = np.log(np.maximum(z, 1e-300))
    Pn = np.zeros((j+1, 5)); lp = np.zeros(j+1)
    for r in range(1, j+1):
        kr = np.searchsorted(-lzz, 42.0/r)        # z^r >= e^-42
        kr = max(kr, 1)
        W = np.exp(r*lzz[:kr]); L1, L2, L3, L4 = lz[1][:kr], lz[2][:kr], lz[3][:kr], lz[4][:kr]
        S0 = W.sum()
        Pn[r, 0] = 1.0
        Pn[r, 1] = r*(W*L1).sum()/S0
        Pn[r, 2] = (r*(W*L2).sum() + r*r*(W*L1*L1).sum()/2)/S0
        Pn[r, 3] = (r*(W*L3).sum() + r*r*(W*L1*L2).sum() + r**3*(W*L1**3).sum()/6)/S0
        Pn[r, 4] = (r*(W*L4).sum() + r*r*(W*(L1*L3 + L2*L2/2)).sum() + r**3*(W*L1*L1*L2).sum()/2
                    + r**4*(W*L1**4).sum()/24)/S0
        lp[r] = math.log(S0)
    Hn = np.zeros((j+1, 5)); lh = np.zeros(j+1); Hn[0, 0] = 1.0
    for mm in range(1, j+1):
        E = lp[1:mm+1] + lh[mm-1::-1]
        mx = E.max(); wt = np.exp(E - mx)
        X = Pn[1:mm+1]; Y = Hn[mm-1::-1]
        S = np.zeros(5)
        for d in range(5):
            S[d] = sum((wt*X[:, e]*Y[:, d-e]).sum() for e in range(d+1))
        lh[mm] = mx + math.log(S[0]/mm); Hn[mm] = S/S[0]
    J = Hn[j].copy()
    L = jet_log(J); L[0] = lh[j]
    for d in range(5): L[d] += j*lx[d][0]
    return L

def Phi0_derivs(t):
    # Phi0 = c^2/t + 0.5 log t - t/24
    d1 = -c*c/t**2 + 0.5/t - 1/24
    d2 = 2*c*c/t**3 - 0.5/t**2
    d3 = -6*c*c/t**4 + 1/t**3
    d4 = 24*c*c/t**5 - 3/t**4
    return d1, d2, d3, d4

def derivs(t, j):
    L = Lambda_jet(t, j)
    Ld = [L[1], 2*L[2], 6*L[3], 24*L[4]]
    P0 = Phi0_derivs(t)
    return [P0[i] + Ld[i] for i in range(4)], Ld

def saddle(n, j):
    # solve n = -Phi'(t) by Newton in t using Phi''
    t = c/math.sqrt(n)
    for it in range(40):
        d, _ = derivs(t, j)
        f = -d[0] - n; fp = -d[1]
        tn = t - f/fp
        if tn <= 0: tn = t/2
        if tn > 3*t: tn = 3*t
        if abs(tn - t) < 1e-12*t: t = tn; break
        t = tn
    return t

def kappa(n):
    x = mpf(n)
    f = lambda y: mp.log((C*mp.sqrt(y-mpf(1)/24))*mp.cosh(C*mp.sqrt(y-mpf(1)/24)) - mp.sinh(C*mp.sqrt(y-mpf(1)/24))) - 1.5*mp.log(y-mpf(1)/24)
    return float(-mp.diff(f, x, 2))

def predict(n, j):
    t = saddle(n, j)
    d, Ld = derivs(t, j)
    A, B, D = d[1], d[2], d[3]
    main = 1/A
    corr = D/(2*A**3) - B*B/A**4
    kap = kappa(n)
    marg = main + corr - kap
    return dict(t=t, beta=j*t, a=-Ld[0], V=Ld[1], A=A, main=main, corr=corr, kap=kap,
                marg=marg, norm=n*n*(marg - 1.0/n**2)/(j-1))

def exact_d2(tab, S, n, j):
    def le(s, i):
        off = s*(s+1)//2
        return tab[off+i]
    def lp(s): return le(s, 0)
    return (le(n+1, j) + le(n-1, j) - 2*le(n, j)) - (lp(n+1) + lp(n-1) - 2*lp(n))

if __name__ == "__main__":
    tab = None
    if len(sys.argv) > 2:
        S = int(sys.argv[2]); tab = np.fromfile(sys.argv[1], dtype=np.float64)
        print("exact comparison: n^2*(-(D2 log e - D2 log p) - 1/n^2)/(j-1) vs saddle prediction")
        for (n, j) in [(2999, 102), (2999, 200), (2999, 400), (2999, 600), (2000, 102), (1499, 102), (1499, 300),
                       (2999, 30), (2999, 60), (2999, 1000)]:
            if n+1 > S: continue
            ex = -exact_d2(tab, S, n, j)
            pr = predict(n, j)
            print("n=%5d j=%4d alpha=%.2f t=%.4f beta=%.2f  exact norm=%.4f  pred norm=%.4f  (corr/main=%.2e, kap/main=%.3f)"
                  % (n, j, j/math.sqrt(n), pr['t'], pr['beta'], n*n*(ex - 1/n**2)/(j-1), pr['norm'],
                     pr['corr']/pr['main'], pr['kap']/pr['main']))
    print("gap-region predictions")
    for (n, j) in [(10**4, 102), (5*10**4, 102), (10**5, 102), (10**4, 300), (10**5, 300), (10**6, 300),
                   (10**5, 1000), (10**6, 1000), (10**7, 1000), (10**6, 2000), (10**7, 2000)]:
        pr = predict(n, j)
        print("n=%.0e j=%4d alpha=%.3f t=%.3e beta=%.3f a/n=%.3f Vt/a=%.3f  norm=%.4f corr/main=%.2e kap/main=%.3f"
              % (n, j, j/math.sqrt(n), pr['t'], pr['beta'], pr['a']/n, pr['V']*pr['t']/pr['a'], pr['norm'],
                 pr['corr']/pr['main'], pr['kap']/pr['main']))
