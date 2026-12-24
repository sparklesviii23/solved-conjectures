# r4_exactvar.py -- NOT a proof.  (1) Exact (float64) mean and variance of the marked mass M given J = j at tilt t,
#   mu = -d/dt log h_j(x(e^{-t})),  Var = d^2/dt^2 log h_j(x(e^{-t})),  x_k = k q^k/(1-q^k),
# by Newton's identity j h_j = sum_r p_r h_{j-r} carried with first and second t-derivatives (scaled variables
# rho x_k to avoid overflow; h_j(x) = h_j(rho x)/rho^j).  Compared with the bounds (1), (2) of proof_r4.md
# Section 4.2.  (2) The prototype chain of r4_smallalpha_proto.py rerun with these exact moments in place of the
# bounds, to see how far the method could reach with an exact conditional variance.  Replay: python -I r4_exactvar.py
import numpy as np, math, sys
sys.path.insert(0, '.')
import r4_smallalpha_proto as P

def exact_mu_var(t, j, n):
    K = int(min(n + 1, 80/t)) + 5
    k = np.arange(1, K + 1, dtype=float); q = np.exp(-t*k)
    x = k*q/(1 - q); w = k/(1 - q); v = k*k*q/(1 - q)**2
    rho = j/x.sum()*0.5
    xs = rho*x
    p = np.zeros(j + 1); dp = np.zeros(j + 1); d2p = np.zeros(j + 1)
    pw = xs.copy()
    for r in range(1, j + 1):          # p_r, p_r' = -r sum xs^r w, p_r'' = sum (r^2 xs^r w^2 + r xs^r v)
        p[r] = pw.sum(); dp[r] = -r*(pw*w).sum(); d2p[r] = (r*r*pw*w*w + r*pw*v).sum()
        pw = pw*xs
    h = np.zeros(j + 1); dh = np.zeros(j + 1); d2h = np.zeros(j + 1); h[0] = 1
    for m in range(1, j + 1):
        rr = np.arange(1, m + 1)
        h[m] = np.sum(p[rr]*h[m - rr])/m
        dh[m] = np.sum(dp[rr]*h[m - rr] + p[rr]*dh[m - rr])/m
        d2h[m] = np.sum(d2p[rr]*h[m - rr] + 2*dp[rr]*dh[m - rr] + p[rr]*d2h[m - rr])/m
    mu = -dh[j]/h[j]
    return mu, d2h[j]/h[j] - mu*mu

def centre(n, j):
    m0 = 2*j*math.sqrt(n)/P.c
    for it in range(60):
        t = P.ellp(n - m0); B = P.nu_bounds(t, j, n); new = 0.5*(B['mulo'] + B['muhi'])
        if abs(new - m0) < 1e-10*m0: break
        m0 = new
    return t, m0, B

if __name__ == "__main__":
    print("(1) exact conditional moments versus the bounds of Section 4.2")
    pairs = [(1e5, 16), (1e6, 20), (1e6, 50), (1e6, 100), (1e6, 200), (1e8, 500), (1e8, 1000)]
    for (n, j) in pairs:
        t, m0, B = centre(n, j)
        mu, var = exact_mu_var(t, j, n)
        print("n=%.0e j=%d al=%.3f  [mulo,muhi]/mu=[%.4f,%.4f]  Var t^2/(2j)=%.4f  NA bound/Var=%.3f"
              % (n, j, j/math.sqrt(n), B['mulo']/mu, B['muhi']/mu, var*t*t/(2*j), B['V']/var))
    print("(2) prototype chain with exact moments: S/j = n^2(gain - loss)/j (needs S >= 1)")
    orig = P.nu_bounds
    def nb(t, j, n):
        B = orig(t, j, n); mu, var = exact_mu_var(t, j, n)
        B['mulo'] = mu; B['muhi'] = mu; B['V'] = var
        return B
    P.nu_bounds = nb
    for (n, j) in [(1e5, 16), (1e5, 32), (1e5, 63), (1e6, 50), (1e6, 100), (1e6, 200), (1e6, 300), (1e8, 1000)]:
        P.crit(n, j, kw=10.0, verbose=True)
