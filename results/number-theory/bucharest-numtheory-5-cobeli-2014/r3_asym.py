# r3_asym.py GAPSLOG : numerics for Theorem 2 of round3.md (not part of any proof).
# Reads N(D) from an r2_gaps log (complete for D <= DM when QM >= 6*DM-11, by Theorem 1), builds
# G(X) = sum_{D<=X} N(D) and C(r) = sum_{m=3}^{r+1} G(m) - (r-1), and compares with kappa, c.
import sys
from fractions import Fraction as Fr
import mpmath as mp
mp.mp.dps = 30
M_est = mp.mpf('0.3844439098')          # r3_M_corr.log (estimate); rigorous bracket in r3_M_raw.log
kappa = mp.pi**4*M_est/9; c = kappa/6
lines = open(sys.argv[1]).read().split('\n')
QM = int(lines[0].split()[0].split('=')[1])
N = {}
for L in lines[1:]:
    if L.strip():
        D, n, mq = map(int, L.split()); N[D] = n
DM = max(N)
assert QM >= 6*DM - 11, "log not complete for all D <= DM"
G = {}; s = 0
for X in range(1, DM+1):
    s += N.get(X, 0) if X >= 3 else 0; G[X] = s
C = {}
for r in range(1, DM):
    C[r] = sum(G[m] for m in range(3, r+2)) - (r-1)
print("QM=%d DM=%d ; kappa = pi^4 M/9 = %s ; c = %s" % (QM, DM, mp.nstr(kappa, 10), mp.nstr(c, 10)))
print("published C(1..20) reproduced:", [C[r] for r in range(1, 21)] == [0,3,15,41,84,153,247,367,523,721,961,1251,1588,1983,2437,2963,3548,4219,4954,5761])
print(" X    G(X)/X^2   (kappa/2 = %s)" % mp.nstr(kappa/2, 8))
for X in (50, 100, 200, 400, 600, 800, DM):
    print("%4d  %.6f" % (X, G[X]/X**2))
print(" r    C(r)/r^3   (C(r)-c r^3)/r^2")
for r in (50, 100, 200, 300, 400, 600, 800, DM-1):
    print("%4d  %.6f  %.4f" % (r, C[r]/r**3, float((C[r]-c*r**3)/r**2)))
# best rational approximations of kappa (continued fraction)
cf = mp.identify  # unused; keep plain CF below
x = kappa; a = []
for _ in range(12):
    q = int(mp.floor(x)); a.append(q); x = 1/(x-q)
print("continued fraction of kappa (estimate):", a)
# least denominator of a rational inside the rigorous bracket kappa in [klo, khi]
klo = mp.pi**4*(mp.mpf('0.384443914') - mp.mpf('5.3e-7'))/9
khi = mp.pi**4*(mp.mpf('0.384443914') + mp.mpf('5.3e-7'))/9
q = 1
while True:
    if mp.floor(khi*q) >= mp.ceil(klo*q): break
    q += 1
print("rigorous bracket kappa in [%s, %s]; least denominator of a rational in it: %d" % (mp.nstr(klo, 10), mp.nstr(khi, 10), q))
with open('r3_C_values.txt', 'w') as f:
    for r in range(1, DM):
        f.write("%d %d\n" % (r, C[r]))
# quasi-linearity test of N on the top range: N(D+2P) - 2N(D+P) + N(D) = 0 for all D in [D1, DM-2P]?
D1 = DM//2
passing = [P for P in range(1, (DM - D1)//4 + 1)
           if all(N[D+2*P] - 2*N[D+P] + N[D] == 0 for D in range(D1, DM-2*P+1))]
print("periods P <= %d for which N is linear on every class mod P over [%d, %d]: %s" % ((DM-D1)//4, D1, DM, passing))
