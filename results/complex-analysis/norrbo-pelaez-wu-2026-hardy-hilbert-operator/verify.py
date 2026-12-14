"""Finite exact moment and radial tests."""
from fractions import Fraction as Q
from math import comb, factorial

if not __debug__:
    raise RuntimeError("Run without -O.")
count = 0
for m in range(10):
    for n in range(50):
        for k in range(3):
            # Forward differences for f(t)=t^m.
            lhs = sum((-1)**(k-j)*comb(k, j)*Q(1, n+m+j+1) for j in range(k+1))
            rhs = Q((-1)**k*factorial(k)*factorial(n+m), factorial(n+m+k+1))
            assert lhs == rhs
            count += 1
print(count, "moment differences checked, including the constant block.")

# At p=4, G(z)=z^n, the supremum has h=1.
# Its square is the integral of (1-r)^2 r^(4n) on [0,1].
for n in range(256):
    integral = Q(1, 4*n+1)-Q(2, 4*n+2)+Q(1, 4*n+3)
    assert integral == Q(2, (4*n+1)*(4*n+2)*(4*n+3))
    assert Q(1, 32) <= integral*(n+1)**3 <= Q(1, 3)
print("256 monomial radial integrals checked at p=4.")
