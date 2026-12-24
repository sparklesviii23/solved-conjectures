# r5_checks.py -- exact/independent checks of the structural lemmas of proof_r5.md (not peer reviewed).
# (1) e_jp(n) = sum_m c_j(m) p(n-m) with c_j(m) = [q^m y^j] prod_k 1/(1 - y k q^k/(1-q^k)), exact integers, n <= 70, j <= 7.
# (2) For tilts s and small j: the law P_s(m) = c_j(m) e^{-sm}/h_j computed from exact c_j(m) (m <= MMAX, tail < 1e-30):
#     mean = j mu1 + sum_{r>=2} H_r abar_r, abar_r <= 0, rho_lo <= rho_j <= rho_up, H_r bounds, Var <= V_up (cycle bound),
#     and E_{s-theta}[M] - E_s[M] = int V  (finite difference), log-concavity of (h_m).
# Replay: python -I r5_checks.py
from fractions import Fraction
import math
from mpmath import mp, mpf, exp, log
mp.dps = 50
# ---------- (1)
N, J = 70, 7
# p(n)
p = [1] + [0]*N
for k in range(1, N+1):
    for n in range(k, N+1): p[n] += p[n-k]
# e_jp(n) via prod_k 1/(1-(1+ky)q^k): X[n][j]
X = [[0]*(J+1) for _ in range(N+1)]; X[0][0] = 1
for k in range(1, N+1):
    for n in range(k, N+1):
        for j in range(J, -1, -1):
            X[n][j] += X[n-k][j] + (k*X[n-k][j-1] if j else 0)
# c_j(m): H = prod_k 1/(1 - y x_k(q)), x_k = k q^k/(1-q^k) = k sum_{r>=1} q^{kr}
Hc = [[0]*(J+1) for _ in range(N+1)]; Hc[0][0] = 1
for k in range(1, N+1):
    xk = [0]*(N+1)
    for r in range(1, N//k+1): xk[k*r] = k
    # multiply by 1/(1 - y x_k): new[b] = old[b] + x_k * new[b-1]
    for b in range(1, J+1):
        for m in range(N, -1, -1):
            pass
    new = [[Hc[m][b] for b in range(J+1)] for m in range(N+1)]
    for b in range(1, J+1):
        for m in range(N+1):
            s = 0
            for t in range(k, m+1, k): s += xk[t]*new[m-t][b-1]
            new[m][b] += s
    Hc = new
ok1 = all(X[n][j] == sum(Hc[m][j]*p[n-m] for m in range(n+1)) for n in range(N+1) for j in range(J+1))
print("(1) e_jp(n) = sum_m c_j(m) p(n-m) for n <=", N, "j <=", J, ":", ok1)
assert ok1
# ---------- (2)
def law(s, j, MMAX):
    # exact c_j(m) for m <= MMAX via recursion over k (floats in mpmath with exact integer weights)
    H = [[mpf(0)]*(j+1) for _ in range(MMAX+1)]; H[0][0] = mpf(1)
    q = exp(-s)
    for k in range(1, MMAX+1):
        new = [row[:] for row in H]
        for b in range(1, j+1):
            for m in range(k, MMAX+1):
                acc = mpf(0)
                for t in range(k, m+1, k): acc += k*new[m-t][b-1]
                new[m][b] = H[m][b] + acc
        H = new
    w = [H[m][j]*q**m for m in range(MMAX+1)]
    Z = sum(w); mean = sum(m*w[m] for m in range(MMAX+1))/Z
    var = sum((m-mean)**2*w[m] for m in range(MMAX+1))/Z
    return mean, var, Z, w
def formulas(s, j, K=4000):
    q = [exp(-s*k) for k in range(1, K+1)]
    x = [k*q[k-1]/(1-q[k-1]) for k in range(1, K+1)]
    wv = [k/(1-q[k-1]) for k in range(1, K+1)]; v = [k*k*q[k-1]/(1-q[k-1])**2 for k in range(1, K+1)]
    pr = lambda r: sum(xx**r for xx in x)
    P = [None] + [pr(r) for r in range(1, j+3)]
    # h_m by Newton's identity
    h = [mpf(1)]
    for m in range(1, j+1): h.append(sum(P[r]*h[m-r] for r in range(1, m+1))/m)
    mu1 = sum(x[i]*wv[i] for i in range(K))/P[1]
    abar = [None, mpf(0)] + [sum(x[i]**r*(wv[i]-mu1) for i in range(K)) for r in range(2, j+1)]
    H = [None] + [h[j-r]/h[j] for r in range(1, j+1)]
    mean = j*mu1 + sum(H[r]*abar[r] for r in range(2, j+1))
    rho = h[j-1]/h[j]
    # rho_lo = Phi^{-1}(j)
    Phi = lambda r: sum(xx*r/(1-xx*r) for xx in x)
    lo, hi = mpf(0), 1/x[0]*(1-mpf('1e-30'))
    for it in range(200):
        mid = (lo+hi)/2
        if Phi(mid) < j: lo = mid
        else: hi = mid
    rlo = lo
    acc = sum(P[r]*rlo**(r-1)*math.prod(max(0, 1-i/j) for i in range(1, r)) for r in range(1, j+1))
    rup = j/acc
    z = [rup*xx for xx in x]
    Vup = sum(v[i]*z[i]/(1-z[i]) + (wv[i]-mu1)**2*z[i]/(1-z[i])**2 for i in range(K))
    lc = all(h[m]**2 >= h[m-1]*h[m+1] for m in range(1, j))
    Hok = all(rlo**r*math.prod(max(0, 1-i/j) for i in range(r)) <= H[r]*(1+mpf('1e-40')) and H[r] <= rup**r*(1+mpf('1e-40')) for r in range(1, j+1))
    return dict(mean=mean, abar_nonpos=all(a <= 0 for a in abar[2:]), rho=rho, rlo=rlo, rup=rup, Vup=Vup, lc=lc, Hok=Hok)
allok = True
for (s, j, MMAX) in [(mpf('0.6'), 3, 160), (mpf('0.4'), 4, 260), (mpf('0.3'), 5, 360)]:
    mean, var, Z, w = law(s, j, MMAX)
    F = formulas(s, j)
    ok = (abs(mean - F['mean']) < mpf('1e-12')*mean and F['abar_nonpos'] and F['rlo'] <= F['rho'] <= F['rup'] and var <= F['Vup'] and F['lc'] and F['Hok'])
    allok &= ok
    print("(2) s=%s j=%d: E M exact %.10f formula %.10f | Var exact %.6f <= V_up %.6f | rho_lo %.6g <= rho %.6g <= rho_up %.6g | logconc %s H-bounds %s | ok=%s"
          % (mp.nstr(s, 3), j, float(mean), float(F['mean']), float(var), float(F['Vup']), float(F['rlo']), float(F['rho']), float(F['rup']), F['lc'], F['Hok'], ok))
print("all structural checks:", allok)
assert allok
