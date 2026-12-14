"""Exact checks for the two weights and the optimizing distribution."""
from fractions import Fraction as F

count = 0
for d in range(2, 40):
    for k in range(1,d):
        p = 1+F(k,d)
        conjugate = p/(p-1)
        assert conjugate*(2-p)+p == conjugate
        assert p/(p-1) == conjugate and 1/(2-p) > 1
        assert (2-p) + p/conjugate == 1
        # Choose a_i=t_i^d / sum(t_i^d), b_i=t_i^k.
        # Weighted sum of b_i a_i^(2-p) = (sum t_i^d)^(k/d).
        t = [1,2,3,7]
        z = sum(x**d for x in t)
        numerator = sum(x**k * x**(d-k) for x in t)
        assert numerator**d == z**(d-k)*z**k
        assert sum(F(x**d,z)**2 / F(x**d,z) for x in t) == 1
        count += 1
print("Rational exponent and weight checks:",count)
count = 0
for l in range(-10,11):
    for r in range(l,11):
        for j in range(-20,21):
            assert int(j>=l)-int(j>=r+1) == int(l<=j<=r)
            count += 1
print("Interval multiplier checks:", count)
