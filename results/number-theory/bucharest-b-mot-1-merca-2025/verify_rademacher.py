"""Independent check of p(n) from the recurrence: evaluate Rademacher's convergent series
    p(n) = 1/(pi sqrt 2) * sum_{k>=1} A_k(n) sqrt(k) d/dn[ sinh(C lam / k) / lam ],
    lam = sqrt(n - 1/24), C = pi sqrt(2/3),
    A_k(n) = sum_{0<=h<k, (h,k)=1} cos(pi (s(h,k) - 2 n h / k)),  s = Dedekind sum,
truncated at K terms with Lehmer's remainder bound, round, and compare the last 20 digits and the
size with the value printed by pdelta.c (checks.txt).

usage: python -I verify_rademacher.py n K
"""
import sys, math
from fractions import Fraction
from mpmath import mp, mpf, sqrt, sinh, cosh, cospi, pi, nint, log10

n, K = int(sys.argv[1]), int(sys.argv[2])
digits = int(math.pi * math.sqrt(2 * n / 3) / math.log(10)) + 40
mp.dps = digits

def dedekind(h, k):
    # Dedekind sum s(h,k) by the reciprocity law s(h,k) + s(k,h) = (h/k + k/h + 1/(hk))/12 - 1/4
    h %= k
    if h == 0:
        return Fraction(0)
    return (Fraction(h, k) + Fraction(k, h) + Fraction(1, h * k)) / 12 - Fraction(1, 4) - dedekind(k, h)

lam = sqrt(mpf(n) - mpf(1) / 24)
C = pi * sqrt(mpf(2) / 3)
total = mpf(0)
for k in range(1, K + 1):
    A = mpf(0)
    for h in range(k):
        if math.gcd(h, k) != 1:
            continue
        s = dedekind(h, k) if k > 1 else Fraction(0)
        ph = (s - Fraction(2 * n * h, k)) % 2
        A += cospi(mpf(ph.numerator) / ph.denominator)
    x = C * lam / k
    total += sqrt(k) * A * (C / (2 * k * lam ** 2) * cosh(x) - sinh(x) / (2 * lam ** 3))
val = total / (pi * sqrt(2))
# Lehmer's bound for the remainder after K terms
rem = 44 * math.pi ** 2 / (225 * math.sqrt(3)) * K ** -0.5 + math.pi * math.sqrt(2) / 75 * math.sqrt(K / (n - 1)) * math.sinh(math.pi / K * math.sqrt(2 * n / 3))
pn = int(nint(val))
print(f"n={n} K={K} Lehmer remainder bound={rem:.3g} distance to nearest integer={float(abs(val - nint(val))):.3g}")
print(f"log10 p(n)={float(log10(val)):.9f}  p(n) mod 10^20 = {pn % 10**20}")
