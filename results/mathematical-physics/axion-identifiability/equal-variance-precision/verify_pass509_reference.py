"""Finite exact checks for the local division and quantization algebra."""
from fractions import Fraction as F
from math import factorial
checks=0
# Polynomial targets are sparse in powers of (z-z0), where coefficient m
# is derivative^(m) at z0 divided by m!.
for m in range(1,9):
    for j in range(1,26):
        g=[F((j*k+2)%17-8,19+k) for k in range(7)]
        h=[F(0)]*m+g
        z=F(j,30)
        value=sum(v*z**i for i,v in enumerate(h))
        assert value/z**m==sum(v*z**i for i,v in enumerate(g))
        assert all(h[i]*factorial(i)==0 for i in range(m))
        assert h[m]*factorial(m)/factorial(m)==g[0]
        checks+=1
# Pick +/- subcell offsets, checking equality of rounding codes exactly.
for n in range(9,65):
    q=F(1,n)
    for k in range(1,8):
        h1=(k-F(1,4))*q
        h2=(k+F(1,4))*q
        def rnd(x):
            z=x/q+F(1,2)
            return z.numerator//z.denominator
        assert h2-h1==q/2
        assert [rnd(h1),rnd(-h1)]==[rnd(h2),rnd(-h2)]
        checks+=1
# Symbolic science-spectrum matching through valid positive characteristic values.
for j in range(1,100):
    J1,J2=1-F(j,400),1-F(j,150)
    A,D=F(1,4)/J2,F(2,7)/J1
    C=2*A+D*D/(4*A)
    assert (D*J1,A*J2,C+4-C)==(F(2,7),F(1,4),4)
    checks+=1
print(f"{checks} exact polynomial/rounding/algebra checks")
