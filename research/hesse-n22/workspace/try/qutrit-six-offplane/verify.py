"""Rational endpoint checks for the six-contact adversary."""
from fractions import Fraction as Q
if not __debug__:raise ValueError('enable assertions')
b,c,eps=Q(1,5),Q(3,25),Q(1,100000)
def bracket(x,lo,hi):
    l,r=Q(lo),Q(hi)
    assert 0<l<r and l*l<x<r*r
    return l,r
l2,h2=bracket(2,'1.41421','1.41422')
lx,hx=bracket(Q(1,3),'.57735','.57736')
ls,hs=bracket(Q(2,3),'.81649','.81650')
def cubic(t):return 8*t**3-6*t-1
cl,ch=Q('.93969'),Q('.93970')
assert Q(1,2)<cl<ch and cubic(cl)<0<cubic(ch)
lo=(5-4*ch)/18
hi=(5-4*cl)/18
assert 0<lo<hi
p=1+b
s=2*c
assert 1-c>b
loss={
    'three plane labels':1-2*h2/3+b-3*hi*p,
    'three flags':s-3*hi*s,
    'one plane label':c-hi*(p+2*s),
    'one repeated plane label':b+c-hi*(2*p+s),
    'one column on the plane or flag':min(1-hs,b+c)-hi*(2*p+s)}
print('alpha enclosed by',lo,hi)
for name,value in loss.items():print(name,value)
assert min(loss.values())>Q(7,5000)
radius=Q(1,3000)
assert min(loss.values())-12*eps-3*radius>Q(1,4000)
assert 1-hx>Q(3,5)**2
assert 3*2**2*Q(5,3)**2<6**2
assert 12*eps/(1-6*eps)<13*eps<radius and 2*eps<radius
print('uniform lower bound after perturbation',Q(1,4000))
# For q=1/8 the radical sqrt((2/3)(1-2q)) simplifies to sqrt(2)/2.
escape=1-l2/2-(1+lx)/8+(b+c)/4-lo*(2*p+s)
assert escape+12*eps<-Q(3,500)
print('tilted basis upper bound after perturbation',escape+12*eps)
# A closed direction-independent margin also holds at the rational test visibility.
assert lo < (1-Q('0.79313'))/3 < hi
print('PASS')
