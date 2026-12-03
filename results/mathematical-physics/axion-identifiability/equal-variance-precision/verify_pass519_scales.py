"""Finite exact dyadic-wide bounds and central invariant checks."""
from fractions import Fraction as F
n=0
for r in range(1,8):
    for j in range(1,16):
        h=F(1,2**j); L=h**-2; d=r+2
        assert h**(1-r-d)*L**(1-d)==h
        assert h**(-r)*h**(r+1)==h
        dy=sum(F(2**(r*i)) for i in range(j+1))
        assert dy<=2*h**-r
        n+=1
for t0 in range(1,80):
    t=F(t0,100); G=F(t0+37,21)
    A=G*t*t/4; D=G*t*(1-t)
    T=2*A+G*(1-t)**2
    assert 4*A*(T-2*A)==D*D
    assert G==(4*A+D)**2/(4*A)
    n+=1
print(f"{n} exact dyadic, balance, and central-inverse checks")
