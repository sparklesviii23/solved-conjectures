"""Finite exact antithetic quadrature, cell lower, and two-column identities."""
from fractions import Fraction as F
from random import Random
n=0
for k in range(1,111):
    a=F(k,300); b=F(1,k+3); mid=a+b/2
    for j in range(17):
        u=a+b*F(j,16)
        v=2*mid-u
        m,c=F(2,7),F(2*k,13)
        assert ((m*u+c)+(m*v+c))/2==m*mid+c
        assert ((u-mid)**2+(v-mid)**2)/2<=b*b/4
        n+=1
rng=Random(514)
for k in range(1,79):
    for j in range(14):
        cells=[F(rng.randrange(1,70),100) for _ in range(k)]
        assert sum(t**3 for t in cells)*k*k>=sum(cells)**3
        t,u=F(j+1,19),F(k+2,91)
        r,s=F(8,3),F(7,4)
        assert t*(s*u)-u*(r*t)==t*u*(s-r)!=0
        n+=1
print(f"{n} exact antithetic, gap, and determinant checks")
