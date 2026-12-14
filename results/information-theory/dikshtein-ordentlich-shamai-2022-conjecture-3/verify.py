"""Finite exact checks. The analytic tail bound is in the paper."""
from fractions import Fraction as Q
from itertools import product

if not __debug__:
    raise RuntimeError("Run without -O.")

for k in range(3, 10003):
    j = k // 2
    coeff = Q(j*j if k % 2 else j*(j-1), 2*k*(k-1))
    assert 0 < coeff <= Q(1, 8)
print("10,000 coefficient bounds passed.")

# Conditional probabilities of an individual symbol given the two bits.
channels = [(Q(i, 4), Q(j, 4)) for i, j in product(range(5), repeat=2) if i+j]
count = 0
for u, v, h in product(channels, channels, range(9)):
    p = Q(h, 16)
    a = (u[0]-u[1])/sum(u)
    b = (v[0]-v[1])/sum(v)
    joint = sum(u[x]*v[y]*(p if x != y else 1-p)/2
                for x, y in product(range(2), repeat=2))
    assert 4*joint == sum(u)*sum(v)*(1+(1-2*p)*a*b)
    count += 1
print(count, "posterior likelihood identities passed.")
