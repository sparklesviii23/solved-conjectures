"""Exact checks for the binary restriction criterion."""
from fractions import Fraction as F
from math import comb

def test(values, h):
    return sum((-1)**r * comb(2*h, r) * values[r] * values[2*h-r]
               for r in range(2*h+1))

def dim(n, a, b):
    # Two-row Jacobi-Trudi dimension.
    d = lambda k: comb(n+k-1, k) if k >= 0 else 0
    return d(a)*d(b) - d(a+1)*d(b-1)

count = 0
for n in range(1, 21):
    for d in range(2, 31):
        D = comb(n+d-1, d)
        sizes = [dim(n, 2*d-2*j, 2*j) for j in range(d//2 + 1)]
        assert sizes[0] == comb(n+2*d-1, 2*d)
        assert sum(sizes) == D*(D+1)//2
        count += 1
print("Orthogonal sum dimension checks:", count)
count = 0
for d in range(2, 25):
    for h in range(1, d//2 + 1):
        for a,b,c,e in [(1,0,0,1), (3,1,-1,2), (0,1,1,0), (-1,-3,2,4)]:
            # u=(a,c), v=(b,e)
            powers = [a**(d-r) * b**r for r in range(d+1)]
            values = []
            for r in range(d+1):
                t = comb(d-1,r)*c*a**(d-1-r)*b**r if r<d else 0
                t += comb(d-1,r-1)*e*a**(d-r)*b**(r-1) if r else 0
                values.append(F(t,comb(d,r)))
            assert test(powers,h) == 0
            expected = -F(2,d*d)*a**(2*d-4)*(a*e-b*c)**2 if h == 1 else 0
            assert test(values,h) == expected
            count += 1
print("Pure powers and unique Gram example:", count)
