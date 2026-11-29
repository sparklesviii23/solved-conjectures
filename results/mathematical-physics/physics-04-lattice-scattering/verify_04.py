from itertools import product
from random import Random
import sympy as S
rng=Random(343)
I=S.I
def R(v,z):
    E=z+1/z
    f=z
    for x in reversed(v):
        f=S.expand_complex(1/(E-x-f)).simplify()
    return S.simplify((z-f)/(f-1/z))
def power(x):return S.simplify(x*S.conjugate(x))
n=0
for v in [(0,),(2,),(-2,), (0,2), (2,0,1),(-2,1,-2), (0,0,0)]:
    for h in (S.Rational(1,2),S.Rational(2,3)):
        z=(1+I*h)/(1-I*h);z=S.simplify(z)
        r=R(v,z)
        for b in (-2,1):
            rb=S.simplify(b/(1/z-z-b))
            # Combined footprint starts at 0, not 1, so shift the phase origin.
            full=S.simplify(R((b,)+v,z)/z**2)
            assert S.simplify(1-power(full)-(1-power(rb))*(1-power(r))/power(1-rb*r))==0
            n+=1
print(n,'exact comparisons of transfer recursion and reference intensity identity')
