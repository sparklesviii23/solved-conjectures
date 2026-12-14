"""Finite rational checks. No simulated data."""
from fractions import Fraction as Q
from math import comb, factorial as fact


def laplace(poly,rate):
    return sum(c*fact(i)/rate**(i+1) for i,c in enumerate(poly))


rates = [Q(0), Q(1,8), Q(1,3), Q(1), Q(2), Q(17), Q(1000)]
for j in range(1,31):
    poly = [Q((-1)**i * comb(j-1,i),fact(i)) for i in range(j)]
    for x in rates:
        assert x*laplace(poly,x+1)==(x/(x+1))**j
print("Laguerre transform: 30 orders at 7 rates")
for m in range(2,26):
    poly = [Q(0)]*(m-1)+[Q(2**m*(-1)**j*comb(m,j),fact(m+j-1)) for j in range(m+1)]
    for x in rates:
        assert laplace(poly,x+1)==(2*x/(1+x)**2)**m
    square = [Q(0)]*(2*len(poly)-1)
    for i,c in enumerate(poly):
        for j,d in enumerate(poly):
            square[i+j] += c*d
    # Plancherel gives 4^m B(m+1/2,m-1/2)/(2 pi).
    norm = Q(4**m*fact(2*m)*fact(2*m-2),
             2*4**(2*m-1)*fact(m)*fact(m-1)*fact(2*m-1))
    assert laplace(square,Q(2))==norm
print("Test transform and squared integral: orders 2 to 25")
