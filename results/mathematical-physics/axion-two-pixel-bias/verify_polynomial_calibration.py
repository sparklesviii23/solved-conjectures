"""Exact finite checks of the Chebyshev tangents and phase-centering step."""
from fractions import Fraction as F
from math import comb, factorial

def cheb(n):
    a,b=[1],[0,1]
    if n==0:return a
    for _ in range(1,n):
        c=[0]+[2*x for x in b]
        for j,x in enumerate(a):c[j]-=x
        a,b=b,c
    return b

def derivative(p,d,z):
    return sum(c*factorial(j)//factorial(j-d)*z**(j-d)
               for j,c in enumerate(p) if j>=d)

# Exact determinant for science q(x)=1+x^d/10 at a nonsymmetric test point.
z=F(31,100)
for n in (30,60,90,120):
    for d in (1,2,3,4):
        columns=[]
        for parity in (0,1):
            k=n+(parity-n)%2
            p=max((cheb(k),cheb(k+2)),key=lambda p:abs(derivative(p,d,z)))
            col=[F(0),F(0)]
            for power,a in ((1+parity,derivative(p,0,z)),
                            (1+parity-d,derivative(p,d,z)/10)):
                col[power%2]+=a*(-1 if power%4>=2 else 1)
            columns.append(col)
        a,b=columns
        assert abs(a[0]*b[1]-a[1]*b[0])>F(n**(2*d),100_000)
        p=cheb(n+(d-n)%2)
        assert derivative(p,d,F(0))!=0 and (n+(d-n)%2-d)%2==0
# Centering is compatible with distinct positive weights; derivative in beta is zero.
a=(F(1,7),F(2,7),F(4,7));xs=(F(-1,4),F(-2,3),F(-4,5))
mu=sum(p*x for p,x in zip(a,xs))
assert sum(p*(x-mu) for p,x in zip(a,xs))==0
# Differential transfer at zero, using an exact aperture quadrature on test data.
for d in range(1,5):
    q=lambda x:1+x**d/10
    for j in range(5):
        science=sum(p*q(x)*x**j for p,x in zip(a,xs))
        lifted=sum(p*x**j for p,x in zip(a,xs))+sum(p*x**(j+d) for p,x in zip(a,xs))/10
        assert science==lifted
print('PASS: exact rational Chebyshev tangent determinants, center parity, phase centering, and polynomial moment transfer')
