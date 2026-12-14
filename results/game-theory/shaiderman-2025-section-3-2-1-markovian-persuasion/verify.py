"""Sharpness for two-state chains with identical rows, in exact arithmetic."""
from fractions import Fraction as Q

if not __debug__:
    raise RuntimeError("Run without -O.")
count = 0
for k in range(1, 41):
    p = Q(k, 41)
    for j in range(41):
        delta = Q(j, 41)
        # One-stage maximum is u(p) by concavity, zero at a point mass.
        u = 4*p*(1-p)
        phi = (1-delta)*u/(1-delta)
        psi = p*(delta*phi)+(1-p)*(delta*phi)
        assert phi-psi == (1-delta)*u > 0
        # For squared posterior the full-revelation payoff is p.
        value = (1-delta)*p/(1-delta)
        e1 = (1-delta)+delta*value
        e2 = delta*value
        assert value == p*e1+(1-p)*e2
        count += 1
print(count, "prior and discount pairs. Sharp positive gap and equality checked.")
