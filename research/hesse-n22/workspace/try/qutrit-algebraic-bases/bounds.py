"""Exact bounds for both preconditioners. Python 3.10+ standard library."""
from fractions import Fraction as Q
if not __debug__:raise ValueError('enable assertions')
c0,c1=Q(93969,100000),Q(93970,100000)
def cubic(c):return 8*c**3-6*c-1
assert c0>Q(1,2) and cubic(c0)<0<cubic(c1)
p0,p1=Q(27854,10000),Q(27855,10000)
r0,r1=Q(61237,100000),Q(61238,100000)
assert p0**2<4+4*c0<4+4*c1<p1**2
assert r0**2<Q(3,8)<r1**2
q0,q1=(1+4*c0)/2,(1+4*c1)/2
h0,h1=p0*q0-r1,p1*q1-r0
assert h0>0 and q0>2
u0,u1=p0/r1,p1/r0
t0,t1=Q(3,2)+2*r0,Q(3,2)+2*r1
# Lower bounds on scaled singular values. For 0<lambda<=1 use AM-GM.
assert 4*(2+q0)*u0/6>(Q(3,5)*h1)**2
# For 1<=lambda<=3 use concavity and check the endpoints.
assert min((2+q0)**2,3*q0**2)>(Q(3,5)*h1)**2
# For an anchored projected pair use AM-GM for every lambda.
assert 4/(6*r1)>Q(9,25)*t1
# Separate the two terms in the general polar upper bound.
a,b=Q(481,100),Q(112,100)
assert a**2>4*((3+q1)/3)**3
assert b**2>Q(3,5)*Q(36,25)**2
assert a+u1*b<Q(5,3)*h0
# Anchored upper maximum, squared.
assert 4*((2+r1)/3)**3<Q(25,9)*r0**2*t0
print('K and D at reference',Q(9,4),Q(3,8))
print('both initial singular value ranges enclosed by',Q(3,5),Q(5,3))
assert (1-Q(3,5))/(1+Q(3,5))==(Q(5,3)-1)/(Q(5,3)+1)==Q(1,4)
for m in (1,2,3,4,5):
    err=12*Q(1,4)**(2**m)
    print('steps',m,'upper bound on normalized operator error',err)
    if m==4:assert err<Q(3,10**9)
print('PASS')
