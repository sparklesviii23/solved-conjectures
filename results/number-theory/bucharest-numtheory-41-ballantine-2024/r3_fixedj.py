# r3_fixedj.py (copy of r2_fixedj.py with a start index J0 for the uniform check) -- explicit analytic bound B_j(n) = S1+S2+S3 >= n^2 * LHS(*) of Lemma 6 (proof.md),
# for n >= 5001, cutoff K (default 300).  Conjecture 5(ii) holds at (j,n) whenever B_j(n) <= j-1.
# All factors of B_j(n) are nonincreasing in n (proof.md, Lemma 9), so B_j(n0) <= j-1 gives all n >= n0.
# Replay: python -I r2_fixedj.py JMAX [K]      (per-j thresholds n0(j))
#         python -I r2_fixedj.py uniform K A JC (uniform statement, Lemma 10)
import sys
from mpmath import mp, mpf, sqrt, pi, cosh, sinh, exp, log, zeta, binomial, e, ceil
mp.dps = 50
C = pi*sqrt(mpf(2)/3); c = C/2; K = int(sys.argv[2]) if len(sys.argv) > 2 else 300
lam = lambda x: sqrt(mpf(x)-mpf(1)/24)
def M(x):
    l = lam(x); y = C*l
    return (y*cosh(y)-sinh(y))/(2*sqrt(2)*pi*l**3)
def etab(x):  # eta bound at real x >= 999
    return -log(1-mpf('1.0209')*cosh(C*lam(x)/2)/M(x))
def part(N):
    p = [1]+[0]*N
    for n in range(1, N+1):
        s = 0; k = 1
        while True:
            g1 = k*(3*k-1)//2
            if g1 > n: break
            sg = 1 if k % 2 else -1
            s += sg*p[n-g1]; g2 = k*(3*k+1)//2
            if g2 <= n: s += sg*p[n-g2]
            k += 1
        p[n] = s
    return p
P999 = mpf(part(K)[K-1])   # p(K-1)
yK1 = C*lam(K-1)
tau = 17*exp(-2*yK1)/3   # 3*tau = 17 e^{-2y}: Cauchy bound for |T'| (Lemma P2)
eta = etab(K-1)
beta = 3*C/8*(1+mpf(10)**-33)
KAP = mpf(5)/2*log(2)*2   # (1-x)^(-5/2) <= exp(KAP*x) for 0 <= x <= 1/2
# side checks: max of f(x) = x^2/(e^x-1) (Lemma P4) and Lemma P3(b) at n = 5000
from mpmath import findroot
x0 = findroot(lambda t: 2*(exp(t)-1)-t*exp(t), 1.6)
assert x0**2/(exp(x0)-1) < mpf('0.6477')
lhs = C*(1+mpf(10)**-33)/(4*lam(4999)**3)+4*etab(4999)
assert lhs <= mpf(1)/5001
print('max f = %s at x0 = %s;  P3(b) at n=5000: %s <= 1/5001' % (mp.nstr(x0**2/(exp(x0)-1), 8), mp.nstr(x0, 6), mp.nstr(lhs, 4)))
def plow(x): return M(x)-mpf('1.0209')*cosh(C*lam(x)/2)
def Tbar(n, nu):
    w = 1-2/(C*lam(n))-3*tau
    return exp(2*eta)*(2*zeta(3)/(c**3*w**3*sqrt(nu*n)) + mpf('0.6477')/(c**2*w**2*nu*n)) + zeta(2)*K*P999/plow(n)
def B(j, n, nu, nu2, nu3):
    n = mpf(n); yn = C*lam(n)
    W1 = 1-nu**-0.5-2/yn-3*tau-KAP*lam(n)/(c*n)
    if W1 <= 0: return (mpf('inf'),)*4
    U1 = min(mpf(1), binomial(j, 2)*Tbar(n, nu))
    S1 = beta*exp(KAP*1.05/n+4*eta)*(nu+1/n)**j*U1/(e*c*W1) + 8*etab(n/2-3)*n**2
    s2 = (c/lam(n))*(1-nu2**-0.5-2/yn-3*tau)
    S2 = n**2*(n*beta*lam(K-1)**-5+8*eta)*exp(-s2*(n/2-1.05)+4*eta)*(nu2+1/n)**j
    yK = C*lam(n+K)
    s3 = (c/lam(n+K))*(1-nu3**-0.5-2/yK-3*tau)
    S3 = 3*n**2*exp(K*c/lam(n)+2*eta)*exp(-s3*(n-K)+4*eta)*(nu3*(n+K)/n+1/n)**j
    return S1+S2+S3, S1, S2, S3
def best(j, n):
    bb = None
    for th in [0.5+0.1*i for i in range(26)]:
        nu = 1+mpf(th)/j
        for nu2 in [2, 3, 4, 6]:
            r = B(j, n, nu, nu2, 4)
            if r[0] != mpf('inf') and (bb is None or r[0] < bb[0]): bb = (r[0], th, nu2, r)
    return bb if bb is not None else (mpf('inf'), 0, 0, (mpf('inf'),)*4)
def n0(j):  # smallest n0 (on a 1% grid, then refined) with B_j(n0) <= (j-1)(1-1e-6)
    lo, hi = 5001, 5001
    while best(j, hi)[0] > (j-1)*(1-mpf(10)**-6): hi *= 2
    if hi == 5001: return 5001, best(j, 5001)
    lo = hi//2
    while hi-lo > max(1, lo//1000):
        mid = (lo+hi)//2
        if best(j, mid)[0] <= (j-1)*(1-mpf(10)**-6): hi = mid
        else: lo = mid
    return hi, best(j, hi)
if sys.argv[1] == 'uniform':
    # Lemma 10: B_j(n) <= j-1 for all j >= 2 and n >= max(5001, A j^4).
    A = mpf(sys.argv[3]); JC = int(sys.argv[4]); TH = mpf('1.4'); J0 = int(sys.argv[5]) if len(sys.argv) > 5 else 2
    worst = 0
    for j in range(J0, JC):
        n = max(5001, int(ceil(A*j**4)))
        r = best(j, n)
        worst = max(worst, r[0]/(j-1))
        assert r[0] <= (j-1)*(1-mpf(10)**-6), (j, n, r[0])
    print('A=%s: max_{J0<=j<%d} B_j(max(5001,A j^4))/(j-1) = %s' % (A, JC, mp.nstr(worst, 6)))
    def Bmaj(j):  # majorant of B_j(n)/(j-1) valid for all n >= N_j = A j^4 (needs A j^4 >= 5001), nu = 1+TH/j
        Nj = A*j**4; assert Nj >= 5001
        yj = C*lam(Nj); w = 1-2/yj-17*exp(-2*yj)
        U = (exp(2*eta)*(zeta(3)/(c**3*w**3*sqrt(A)) + mpf('0.324')/(c**2*w**2*A*j**2))
             + j**2/2*zeta(2)*K*P999/plow(Nj))
        jW = TH/2-3*TH**2/(8*j)-2*j/yj-17*j*exp(-2*yj)-KAP/(c*sqrt(A)*j)
        assert jW > 0
        S1 = beta*exp(KAP*1.05/Nj+4*eta)*exp(TH+1/(A*j**3))/(e*c)*U*(mpf(j)/(j-1))/jW + 8*etab(Nj/2-3)*Nj**2/(j-1)
        nu2 = 6; s2 = (c/lam(Nj))*(1-nu2**-0.5-2/yj-17*exp(-2*yj))
        S2 = Nj**2*(Nj*beta*lam(K-1)**-5+8*eta)*exp(-s2*(Nj/2-1.05)+4*eta)*(nu2+1/Nj)**j/(j-1)
        yK = C*lam(Nj+K); s3 = (c/lam(Nj+K))*(1-4**-0.5-2/yK-17*exp(-2*yK))
        S3 = 3*Nj**2*exp(K*c/lam(Nj)+2*eta)*exp(-s3*(Nj-K)+4*eta)*(4*(Nj+K)/Nj+1/Nj)**j/(j-1)
        return S1+S2+S3, S1, S2, S3
    for j in [JC, JC+1, 2*JC, 10*JC, 100*JC, 10**4*JC]:
        r = Bmaj(j); print('  Bmaj(%d) =' % j, mp.nstr(r[0], 6), '(S1,S2,S3 =', mp.nstr(r[1], 4), mp.nstr(r[2], 3), mp.nstr(r[3], 3), ')')
    assert Bmaj(JC)[0] <= 1-mpf(10)**-6
    print('uniform check passed: B_j(n) <= j-1 for all j >= %d, n >= max(5001, %s j^4)' % (J0, A))
    sys.exit(0)
JMAX = int(sys.argv[1])
print('eta* =', mp.nstr(eta, 4), ' tau* =', mp.nstr(tau, 4))
for j in range(2, JMAX+1):
    nn, bb = n0(j)
    S = bb[3]
    print('j=%d n0=%d  B=%s (S1=%s S2=%s S3=%s) theta=%.2f nu2=%d  B/(j-1) at 10^12: %s' % (
        j, nn, mp.nstr(S[0], 6), mp.nstr(S[1], 4), mp.nstr(S[2], 3), mp.nstr(S[3], 3), bb[1], bb[2],
        mp.nstr(B(j, 10**12, 1+mpf(bb[1])/j, bb[2], 4)[0]/(j-1), 3)))
