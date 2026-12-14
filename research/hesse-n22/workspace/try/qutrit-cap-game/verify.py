"""Rational enclosures for the exact seven-contact cap game. No dependencies."""
from fractions import Fraction as F
from math import isqrt
if not __debug__:raise RuntimeError('Assertions required')
S=10**14
def root(x):
    k=isqrt(x.numerator*S*S//x.denominator)
    assert F(k*k,S*S)<=x<F((k+1)**2,S*S)
    return F(k,S),F(k+1,S)
a=F(25,81);s=F(37,50);h=1-s
assert 3*F(27,56)*(1-a)==1 and 6*F(27,56)*a+F(3,28)==1
assert s*a<h<s and s+h==1
x=1-3*a*(1-a)
r,R=root(x)
c,C=(1+r)/2,(1+R)/2
d,D=1-C,1-c
prod=(1-x)/4  # c^2 d^2 in the proof
p,P=root(prod)
ll=s*c-h;uu=s*C-h
assert ll>0 and s*D<h
t,T=s*p/uu,s*P/ll
assert 0<t<=T<1
lo=(s*d+h-s*s*prod/ll)/2
hi=(s*D+h-s*s*prod/uu)/2
assert F('.07202264616')<lo<=hi<F('.07202264617')
assert F('.78393206150')<1-3*hi<=1-3*lo<F('.78393206152')
assert h>2*hi
bound=s*a/(1+s+2*root(s*(1-a))[1])
assert hi<bound<a and hi<a
# Projection of e_0 on the smaller-singular-value axis of the pair.
b=a*(1+(1-3*a)/(2*R))/(1-r)
B=a*(1+(1-3*a)/(2*r))/(1-R)
assert 0<b<=B<1
q=1-T*T;Q=1-t*t
g=root((1-a)*q*b)[0]-T*root(a)[1]
G=root((1-a)*Q*B)[1]-t*root(a)[0]
third=s*max(g*g,G*G)+h*Q*(1-b)
assert third<F('.028')<lo
assert 2*hi+third<F(7,40)
def cubic(v):return 72*v**3-36*v**2-18*v+1
assert cubic(F('.793'))<0<cubic(F('.794'))
print('exact lower/upper for cap cost',lo,hi)
print('cap visibility in (0.78393206150,0.78393206152)')
print('axis plus one of each arm, cost at least',bound)
print('third cost < 0.028 and total < 7/40')
print('PASS')
