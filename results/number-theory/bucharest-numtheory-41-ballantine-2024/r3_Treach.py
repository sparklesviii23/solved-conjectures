# r3_Treach.py -- HEURISTIC (not part of any proof): how far the Theorem T mixture argument could reach
# if the e_j-weighted law of (s, i) were exactly the Boltzmann law of F(q,y) at (q, y) = (delta, 1-delta)
# (true for delta fixed, n -> infinity; false once j = O(n^{3/4}), where the falling-factorial damping matters).
# Prints  ratio = [n(d+1) Var(u) + n(d+1) * C/(4 sqrt n) + E i] / j  with u ~ s(1/d - 1/n) - i/n;
# the T argument needs ratio < 1 (with room for the losses of rigorous bounds).
# Replay: python -I r3_Treach.py
from mpmath import mp, mpf, sqrt, pi, log
mp.dps = 30
def mom(q, y, K=10**7):
    Es = Vs = Ei = Vi = Cv = mpf(0)
    for k in range(1, K):
        qk = q**k; r = (1 + k*y)*qk
        if k > 5 and r < mpf(10)**-30: break
        a = 1/(1 - r); t = k*y*qk
        Es += k*r*a; Vs += k*k*r*a*a; Ei += t*a; Vi += t*a + t*t*a*a; Cv += k*t*a*a
    return Es, Vs, Ei, Vi, Cv
C = pi*sqrt(mpf(2)/3)
def ratio(n, d):
    dl = mpf(d)/n; j = n - d
    Es, Vs, Ei, Vi, Cv = mom(dl, 1 - dl)
    a = (1 - dl)/(dl*n); b = mpf(1)/n
    Vu = a*a*Vs + b*b*Vi - 2*a*b*Cv
    return Es, (n*(d+1)*Vu + (d+1)*(C/4)/sqrt(n) + Ei)/j
print("fixed delta, n = 5000 (Boltzmann E s and E s^2/(2d): the comparison with Boltzmann needs the latter << 1)")
for dl in ['0.5', '0.6', '0.7', '0.75', '0.8', '0.9']:
    n = 5000; d = int(mpf(dl)*n); Es, r = ratio(n, d)
    print("  delta=%s  E s=%.4g  ratio=%.3f" % (dl, Es, r))
print("j = A sqrt(n):")
for n in [10**6, 10**8]:
    for A in [3, 4, 6, 8, 12]:
        j = int(A*sqrt(n)); Es, r = ratio(n, n - j)
        print("  n=%.0e A=%d  E s/n=%.3g  ratio=%.3f" % (n, A, Es/n, r))
