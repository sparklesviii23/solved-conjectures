from itertools import product
from fractions import Fraction as Q
import sympy as S

# Gauge witness for every positive rational 2x2 array on a 4-cycle.
for vals in product([Q(1,3),Q(1,2),Q(1),Q(2),Q(3)],repeat=4):
    x,y,z,w=vals
    # Normalize q11=x, q12=y, q21=z using tree.
    u1,u2,v1,v2=Q(1),z/x,x,y
    assert [u1*v1,u1*v2,u2*v1]==[x,y,z]
    assert w/(u2*v2)==x*w/(y*z)
    assert (w==u2*v2)==(x*w==y*z)
# Exact 4-cycle split in log coordinates (phases handled identically modulo 2pi).
for k in range(-50,51):
    a=Q(k,7)
    r=[a/4,-a/4,-a/4,a/4]
    assert r[0]-r[1]-r[2]+r[3]==a
    assert max(map(abs,r))==abs(a)/4
E,F,E0,W,x,c=S.symbols('E F E0 W x c')
Ric=lambda energy,y:E0-energy+2*W*y-y*y
assert S.expand(Ric(E,c*x)-c*Ric(F,x)+(c*c-c)*x*x-E0+E+c*(E0-F))==0
print("625 exact gauge arrays, sharp single-cycle split and Darboux Riccati comparison PASS.")
