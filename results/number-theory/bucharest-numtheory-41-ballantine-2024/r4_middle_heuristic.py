# r4_middle_heuristic.py -- NOT a proof.  Gaussian (local-limit) prediction of the margin of Conjecture 5(ii) in the
# middle range, from the two-variable Boltzmann model of F(q,y) = prod_k 1/(1-(1+ky)q^k) at its saddle point.
# For (n, j) the saddle (q, y) = (e^{-t}, e^u) solves E N = n, E J = j.  With K the covariance matrix of (N, J),
# W = (K^{-1})_{NN} = 1/sigma^2_{N|J} predicts -Delta^2 log e_jp(n) (proof_r4.md, Section 4, Lemma W).
# Printed: margin = n^2 (W - kappa0 - 1/n^2)/(j-1), kappa0 = C/(4 n^{3/2}); (ii) needs margin > 0.
# Also printed: rho_1 = (1+y)q and the mean number of parts equal to 1, rho_1/(1-rho_1): when rho_1 -> 1 the
# saddle degenerates (a condensate of parts 1) and the Gaussian prediction is meaningless.
import numpy as np
C = np.pi*np.sqrt(2/3)
def sums(t, u):
    y = np.exp(u); K = int(80/t) + 50
    k = np.arange(1, K, dtype=float); qk = np.exp(-t*k); r = (1 + k*y)*qk
    if r.max() >= 1: return None
    a = 1/(1 - r); tt = k*y*qk
    return (np.sum(-np.log1p(-r)), np.sum(k*r*a), np.sum(tt*a), np.sum(k*k*r*a*a),
            np.sum(k*tt*a + k*tt*r*a*a), np.sum(tt*a + tt*tt*a*a), r[0])
def solve(n, j):
    t = 1.28/np.sqrt(n); u = np.log(j/n)
    while sums(t, u) is None: u -= 0.5
    for it in range(300):
        lF, EN, EJ, KNN, KNJ, KJJ, r1 = sums(t, u)
        psi = lF + t*n - u*j
        g = np.array([n - EN, EJ - j]); H = np.array([[KNN, -KNJ], [-KNJ, KJJ]])
        d = -np.linalg.solve(H, g); s = 1.0
        while True:
            tn, un = t + s*d[0], u + s*d[1]
            if tn > 0:
                S = sums(tn, un)
                if S is not None and S[0] + tn*n - un*j <= psi + 1e-4*s*(g @ d): break
            s /= 2
            if s < 1e-12: return t, u, False
        t, u = tn, un
        if abs(EN - n) < 1e-9*n and abs(EJ - j) < 1e-9*j: return t, u, True
    return t, u, False
print("n, j, alpha=j/sqrt(n), t sqrt(n), rho_1, mean # of 1-parts, margin")
for n in [10**4, 10**5, 10**6, 10**7]:
    for al in [0.02, 0.05, 0.1, 0.3, 0.6, 1.0, 1.5, 2.0, 2.5, 3.0]:
        j = int(round(al*np.sqrt(n)))
        if j < 2: continue
        t, u, ok = solve(n, j)
        lF, EN, EJ, KNN, KNJ, KJJ, r1 = sums(t, u)
        W = 1/(KNN - KNJ**2/KJJ)
        m = (W - C/4/n**1.5 - 1/n**2)*n*n/(j - 1)
        print("%8d %6d %6.3f %7.3f %.6f %12.1f %8.3f %s" % (n, j, j/np.sqrt(n), t*np.sqrt(n), r1, r1/(1 - r1), m,
              "" if (ok and r1 < 0.9999) else ("(no saddle found: condensate of parts 1)" if not ok else "(rho_1 > 0.9999: near the condensate, unreliable)")))
