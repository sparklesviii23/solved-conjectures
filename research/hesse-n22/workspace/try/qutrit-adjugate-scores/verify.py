"""Exact scalar part of the complementary-plane theorem. Python stdlib only."""
from fractions import Fraction as Q
from math import comb
if not __debug__:raise RuntimeError('Assertions required')
v=Q(159,200)
# h=1/3 is also allowed.
nu=Q(4,297)
q=Q(3,8)+Q(45,2)*nu**2+Q(36,5)*(Q(1,18)-nu)**2
assert q==Q(931,2376)
assert 45*nu-Q(72,5)*(Q(1,18)-nu)==0 and 0<nu<Q(1,18)
t=Q(291,500)
c=(1+t/2)/(1+t)**2
assert c*t**4-t**3/2<0
L=3*t/2-2*c*t*t+c*q+(c*t**4-t**3/2)*Q(21,32)*Q(9,2)
ell=Q(6093,10000)
assert L>ell
print('weighted determinant >=',q)
print('weighted square root >=',L,'>',ell)
def margin(h):
    # Positive if the mean alone suffices.
    return (Q(20,3)*h*h+Q(7,2)*(1-h)**2)/9-v*v
def squared(h):
    return ell**2*(1-h)**2/4*(1+(8*v-2)*h+9*h*h)-margin(h)**2
def bern(f,d,lo,hi):
    # Newton forward interpolation at equally spaced rational points.
    tab=[f(lo+(hi-lo)*Q(i,d)) for i in range(d+1)]
    poly=[Q(0)]*(d+1);base=[Q(1)]
    for i in range(d+1):
        for j,a in enumerate(base):poly[j]+=tab[0]*a
        tab=[y-x for x,y in zip(tab,tab[1:])]
        base=[Q(-i*x+d*y,i+1) for x,y in zip(base+[0],[0]+base)]
    b=[sum(p*Q(comb(k,i),comb(d,i)) for i,p in enumerate(poly[:k+1])) for k in range(d+1)]
    for x in [Q(1,7),Q(1,2),Q(5,9)]:
        assert sum(b[i]*comb(d,i)*x**i*(1-x)**(d-i) for i in range(d+1))==f(lo+x*(hi-lo))
    return min(b)
def cover(lo,hi,depth=0):
    a=bern(margin,2,lo,hi)
    b=bern(squared,4,lo,hi)
    if max(a,b)>0:
        print('interval',lo,hi,'via','mean' if a>0 else 'square','min',max(a,b))
        return 1
    assert depth<20
    mid=(lo+hi)/2
    return cover(lo,mid,depth+1)+cover(mid,hi,depth+1)
assert (8*v-2)**2<36
print('leaves',cover(Q(-1,3),Q(1)))
assert 72*v**3-36*v**2-18*v+1>0 and v>Q(3,4)
print('PASS',v)
