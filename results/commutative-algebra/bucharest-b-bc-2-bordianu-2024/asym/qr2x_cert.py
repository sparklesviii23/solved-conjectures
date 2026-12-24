# Quotient case, region R2 of proof_quot.md: 0.8 sqrt(n) < k <= 0.02 n, n >= N2 = 10^5 (B-BC-2 copy: N2 = 10^5, c in c0 +- 3e-5) (path and cycle).
# Circle |t| = r, r the smallest positive root of sigma1(r) := r p'(r)/p(r) = k (so r <= R_LO).
# Positivity criterion (Lemma Q3):  e^{-eps} cos(eps) [sqrt(2 pi/b) - 2 e^{-b th0^2/2}/(b th0)] > 2 pi e^{-X (1 - cos th0)},
#   th0 = (6 eps/c3)^{1/3},  with the root-sum bounds  X >= X_lo, b in [b_lo, b_hi], c3 <= c3_hi  (all = s * coef(r), s = r n).
# The script checks the criterion on boxes in (r, sigma = s^{-1/3}) with interval arithmetic, and the tail sigma -> 0
# by the monotonicity argument in proof_quot.md.  Also checks the R1 inequalities and sigma1(R_LO) > 0.02 n.
# Replay: python3 qr2_cert.py
import mpmath as mp
from mpmath import iv
from qxlib import lo, hi, grid     # end points rounded outward
iv.dps = 30
N2 = 10**5
QC0 = mp.mpf('0.4381986761017090639070927485016132116064')
c_lo, c_hi = iv.mpf(QC0 - mp.mpf('3e-5')), iv.mpf(QC0 + mp.mpf('3e-5'))
R_LO = iv.mpf('0.045'); EPS = iv.mpf(1); inv = iv.mpf(1)/N2
a_lo = iv.mpf('0.5') - c_hi - inv/2; a_hi = iv.mpf('0.5') - c_lo + inv/2       # a/n
# sigma1(R_LO)/n >= R_LO (D-2+a)/n - R_LO^2 (3D+4)/n
s1 = R_LO*(iv.mpf('0.5') - inv/2 - 2*inv + a_lo) - R_LO**2*(iv.mpf('1.5') + iv.mpf('5.5')*inv)
assert s1.a > iv.mpf('0.02').b; print('sigma1(R_LO)/n >=', mp.nstr(s1.a, 6), '> 0.02')
def coefs(r):
    X = (iv.mpf('0.5') - iv.mpf('2.5')*inv) - 2*r*(iv.mpf('1.5') + iv.mpf('5.5')*inv) - iv.mpf('1.6')*r**2*(1+inv)
    blo = X + a_lo
    bhi = (iv.mpf('0.5') + iv.mpf('1.5')*inv) + a_hi/(1-r)**2
    c3 = (iv.mpf('0.5') + iv.mpf(1)/3 + iv.mpf('3.2')*inv)*(1+3*r)/(1-3*r)**3 + a_hi*(1+r)/(1-r)**3
    return X, blo, bhi, c3
def margin(r, sig):
    X, blo, bhi, c3 = coefs(r); s = 1/sig**3
    th0 = sig*(6*EPS/c3)**(iv.mpf(1)/3)
    lhs = iv.exp(-EPS)*iv.cos(EPS)*(iv.sqrt(2*iv.pi/(s*bhi)) - 2*iv.exp(-s*blo*th0**2/2)/(s*blo*th0))
    if lhs.a <= 0: return iv.mpf(-1)
    return iv.log(lhs) - (iv.log(2*iv.pi) - s*X*(1-iv.cos(th0)))
# s >= s_min from k >= 0.8 sqrt(n): sigma1(r) <= r (D+1) + a r/(1-r)
# The r-boxes cover [0, hi(R_LO)] (r -> 0 is needed: r ~ k/n can be arbitrarily small for large n); the sigma-boxes
# cover [sig_lo, s_lo^{-1/3}] with sig_lo <= 10^-4 (the tail below is s >= 10^12).
worst = mp.inf; NR = 90
gr = grid(mp.mpf(0), hi(R_LO), NR)
for i in range(NR):
    ra, rb = gr[i], gr[i+1]
    r = iv.mpf([ra, rb])
    smin = iv.mpf('0.8')*iv.sqrt(N2)/((iv.mpf('0.5') + iv.mpf('1.5')*inv) + a_hi/(1-r.b))
    s_lo = max(lo(smin), lo(iv.mpf(ra)*N2))
    sig_hi = hi(iv.exp(-iv.log(iv.mpf(s_lo))/3)); sig_lo = lo(iv.mpf('1e-4'))
    # geometric grid in sigma
    g = sig_hi; 
    while g > sig_lo:
        g2 = g*mp.mpf('0.97'); m = margin(r, iv.mpf([g2, g])).a
        assert m > 0, 'R2 fails at r in [%s,%s], sigma in [%s,%s]' % (ra, rb, g2, g)
        worst = min(worst, m); g = g2
print('R2 criterion holds for r in (0, %s], s from s_min to 10^12; smallest log-margin %s' % (mp.nstr(R_LO.b, 4), mp.nstr(worst, 6)))
# tail s >= 10^12: log-margin >= A s^{1/3} - (1/2) log s - B with A, B below; increasing in s once A s^{1/3}/3 > 1/2
X, blo, bhi, c3 = coefs(R_LO); c3 = c3   # worst-case coefficients over r <= R_LO (X decreasing, c3 increasing in r)
A = X*(6*EPS/c3)**(iv.mpf(2)/3)/2*(1 - (6*EPS/c3)**(iv.mpf(2)/3)*iv.mpf(10)**-8/12)
print('tail constant A =', mp.nstr(A.a, 6), ' (needs A*10^4/3 > 1/2):', (A*10**4/3).a > 0.5)
assert (A*10**4/3).a > 0.5
# R1: T_s nonincreasing for k <= 0.8 sqrt(n): rho_0 <= (c n + 1) k^2 / (m (m - k)), rho_s <= (b+1) k^2/((2m-k)(m-k+2))
nn = iv.mpf(N2); k = iv.mpf('0.8')*iv.sqrt(nn); m = (1-c_hi)*nn - 3
rho0 = (c_hi*nn+1)*k**2/(m*(m-k)); rho1 = (c_hi*nn+2)*k**2/((2*m-k)*(m-k))
print('R1: rho_0 <= %s, rho_s(s>=1) <= %s, T_0\'/T_0 <= %s' % (mp.nstr(rho0.b, 5), mp.nstr(rho1.b, 5), mp.nstr((k**2/(m*(m-1))).b, 5)))
assert rho0.b < iv.mpf('0.95').a and rho1.b < 1 and (1 - rho0 - k**2/(m*(m-1))).a > 0
print('qr2_cert: OK')
