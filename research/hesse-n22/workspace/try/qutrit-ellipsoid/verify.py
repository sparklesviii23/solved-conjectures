"""Rational comparisons for the analytic ellipsoid and rank-one theorem."""
from fractions import Fraction as Q
from math import isqrt
if not __debug__: raise RuntimeError("Enable assertions")
scale=10**14
k=isqrt(8*scale**2//9)
rho_lo=Q(k,scale)
rho_hi=Q(k+1,scale)
assert rho_lo**2<Q(8,9)<rho_hi**2
delta_lo=1-rho_hi
delta_hi=1-rho_lo
def edge(z,d):
    return 1-(z*z+4*z+2*d)/((1+z)*(2+z))
def slope(v,z):
    a=(1-v)/3
    return 2*a*v*(1-z)/(1-a)
def target(z):
    return (z*z+2*delta_hi*(1+z))/(2+z)
z0=Q(217,2500)
v0=Q(79315,100000)
def cubic(v):return 72*v**3-36*v**2-18*v+1
assert cubic(Q(3,4))<0<cubic(v0)
assert edge(z0,delta_hi)>v0
assert delta_hi<Q(3,50) and z0<Q(1,10)
assert 8-6*delta_hi-z0**2>0
print("sqrt(8/9)",rho_lo,rho_hi)
print("endpoint lower bound",edge(z0,delta_hi),">",v0)
print("cubic at cutoff",cubic(v0))
lo=Q(0)
for hi,v in [(Q(3,100),Q(9,10)),(Q(4,100),Q(888,1000)),(z0,Q(87,100))]:
    assert lo<hi
    assert min(Q(9,10),edge(lo,delta_lo))<=v
    assert slope(v,hi)>target(hi)
    print("interval",lo,hi,"cap",v,"positive excess",slope(v,hi)-target(hi))
    lo=hi
assert lo==z0
# For 0 <= t <= 8/9, (1+t-8/9) - (1+t)^2/9 = t(7-t)/9.
assert Q(7)-rho_hi**2>0
# Equality example on the tetrahedron. k labels suffice for an origin distance
# squared at least (4/k-1)/3 by the regular tetrahedral inner products.
for m in (1,2,3):
    assert (Q(4,m)-1)/3>=Q(1,9)
print("PASS")
