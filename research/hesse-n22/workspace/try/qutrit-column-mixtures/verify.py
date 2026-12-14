"""Rational comparisons for a sharp overlap-sum test using two basis rotations."""
from fractions import Fraction as Q
from math import isqrt
if not __debug__:raise RuntimeError('Assertions required')
lo=Q(20687,300000);hi=Q('.068958')
def f(v):return 72*v**3-36*v**2-18*v+1
assert f(1-3*hi)<0<f(1-3*lo) and 1-3*hi>Q(3,4)
def eq(r,a):return ((2-a)*r-5*a)**2-16*a*(1-r)
def root(a):
    x=Q('.54');y=Q('.55')
    assert eq(x,a)<0<eq(y,a)
    for _ in range(70):
        z=(x+y)/2
        if eq(z,a)<0:x=z
        else:y=z
    return x,y
rl,rh=root(lo)[0],root(hi)[1]
assert Q('.545327')<rl<rh<Q('.545333')
bl,bh=rl**2,rh**2
assert Q('.297382')<bl<bh<Q('.297388')
assert (Q(3,4)-bl)*Q(2,9)<Q('.100582')
print('r* range, outward millionths',545327,545333)
print('at 79313/100000, overlap-sum lower in 1e-14',int(bl*10**14))
print('sufficient defect 0.100582')
# Interior amplitude test from determinant-columns, equations (5) and (6).
R=lo*(1-lo);t=Q('.2722')
assert hi/(1-hi)<t*t and 4*R>Q('.24')
def F(P,Z):
    return R*(5+2*Q('1.414')*P-2*t*Z+lo/(1-lo)*(1-2*P*P))
assert Q('1.414')**2<2 and 8*Q('.354')**2>1
for p in (Q('.1'),Q('.354')):
    assert F(p,1+(6-2*Q('1.414'))*p)>bh
for p in (0,Q('.1')):
    assert F(p,(6+2*Q('.8')**2/Q('.2'))*p)>bh
w=Q('.96');r0=Q('.979')
assert r0*r0<w and R*(2*r0-t*Q('.04')/(2*r0))**2>Q('.24')
print('interior minimizers below cutoff force a pair above 0.24')
# Rotation region
rmin=Q('.489')
assert rmin**2<Q('.24')
assert lo-(bh-rmin*rmin)>0
assert lo-(bh-rmin*rmin)>(Q(1,10)+(bh-rmin*rmin)/2)*(bh-rmin*rmin)
assert 1/(10*hi)>Q(1,2)
assert (1-hi)*(1+rmin)>1-rmin
assert (bl-hi)/(1-rmin*rmin)>Q('.29')
assert (2+Q('.29'))**2>4*(1+Q('.29'))*Q('1.008')**2
assert Q('1.008')-(1+rh)/2-hi/(4*rmin)>Q('.2')
assert rmin>2*hi
# Last positivity on a containing interval. Treat r and r* as independent.
N=100
margin=1
for i in range(N):
    l=rmin+(rh-rmin)*i/N
    r=rmin+(rh-rmin)*(i+1)/N
    tl=lo-bh+l*l
    th=hi-bl+r*r
    ql=bl-r*r
    qh=bh-l*l
    assert 0<tl<=th<1 and 1-r-qh>0 and Q('.1')+ql/2>0
    gap=4*(1-th)*(1-r-qh)*(Q('.1')+ql/2)-(r-2*tl)**2
    assert gap>0
    margin=min(margin,gap)
print('third-compression scalar boxes',N,'least gap lower in millionths',int(margin*10**6))
print('PASS')
