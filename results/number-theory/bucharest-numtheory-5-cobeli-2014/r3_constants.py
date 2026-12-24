# r3_constants.py : rigorous constants for round3.md.
# (a) sigma = sum_{j>=2} 1/Phi(j) (upper bound); (b) F(n) >= n/4 for 2<=n<=NF (exact), analytic beyond;
# (c) GAP 1, case k=1 and 4<=v<VSTAR: lambda(v,m) > 1/6 and the threshold Q0 above which the
#     inequality g-1 >= 1 + (Q/v)(F(m)+F(v-m)) - Phi(m-1) - Phi(v-m-1) >= (Q+5)/6 holds.
from fractions import Fraction as Fr
from math import log, pi
import mpmath as mp
mp.mp.dps = 40
J = 4000
phi = list(range(J+1))
for p in range(2, J+1):
    if phi[p] == p:
        for k in range(p, J+1, p): phi[k] -= phi[k]//p
Phi = [0]*(J+1)
for n in range(1, J+1): Phi[n] = Phi[n-1] + phi[n]
# prime zeta P(2) upper bound: sum_{p<=10^5} 1/p^2 + sum_{n>10^5} 1/n^2
L = 10**5
sieve = bytearray([1])*(L+1); sieve[0] = sieve[1] = 0
for i in range(2, int(L**0.5)+1):
    if sieve[i]: sieve[i*i::i] = bytearray(len(sieve[i*i::i]))
P2 = mp.fsum(mp.mpf(1)/(p*p) for p in range(2, L+1) if sieve[p]) + mp.mpf(1)/L
cphi = (1 - P2)/2            # Phi(n) >= cphi * n^2  (all n >= 1)
assert all(Phi[n] >= cphi*n*n for n in range(1, J+1))
part = mp.fsum(mp.mpf(1)/Phi[j] for j in range(2, J+1))
tail = 1/(cphi*J)            # sum_{j>J} 1/(cphi j^2) <= 1/(cphi J)
sig_up = part + tail + mp.mpf(10)**-30
print("P(2) <= %s ; Phi(n) >= %s n^2" % (mp.nstr(P2, 12), mp.nstr(cphi, 8)))
print("sigma = sum_{j>=2} 1/Phi(j) in [%s, %s]" % (mp.nstr(part, 12), mp.nstr(sig_up, 12)))
# (b)
def F(n): return sum(Fr(n-j, n)*Fr(phi[j], j) for j in range(1, n))
NF = 120
Fv = {n: F(n) for n in range(1, NF+1)}
okF = all(Fv[n] >= Fr(n, 4) for n in range(2, NF+1))
minr = min((Fv[n]/n, n) for n in range(2, NF+1))
# analytic: F(n) >= 3n/pi^2 - n/(2(n-1)) - H_{n-1}/2 >= n/4 once (3/pi^2-1/4) n >= 1 + (1+log n)/2
n0 = next(n for n in range(2, 10**6) if all((3/pi**2-0.25)*m >= 1 + (1+log(m))/2 for m in range(n, n+2000)))
print("F(n) >= n/4 for 2<=n<=%d exactly: %s ; min F(n)/n = %s at n=%d ; analytic bound covers n >= %d" % (NF, okF, float(minr[0]), minr[1], n0))
# (c)
VSTAR = 20
worst = (0, None)
rows = []
for v in range(4, VSTAR):
    for m in range(1, v):
        mp_ = v - m
        lam = (Fv[m] + Fv[mp_])/v
        assert lam > Fr(1, 6), (v, m)
        Err = Phi[m-1] + Phi[mp_-1]
        Q0 = (Err - Fr(1, 6))/(lam - Fr(1, 6))
        rows.append((v, m, float(lam), Err, float(Q0)))
        if Q0 > worst[0]: worst = (Q0, (v, m))
print("k=1, 4<=v<%d: min lambda = %.6f ; max Q0 = %.1f at (v,m)=%s" % (VSTAR, min(r[2] for r in rows), float(worst[0]), worst[1]))
s = float(sig_up)
print("k=1, v>=%d: need Q*(2-sigma-6/v) >= 2-sigma ; with sigma<=%.6f this holds for Q >= %.2f" % (VSTAR, s, (2-s)/(2-s-6/VSTAR)))
print("k>=2: (Q/2+1+sigma)/(1+sigma) >= (Q+5)/6 holds for all Q since 2-sigma>0:", 2-s > 0)
