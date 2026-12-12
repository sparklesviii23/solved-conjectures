"""Paired rational certificates for the trine family with one merged flag."""
from fractions import Fraction as Q
from functools import lru_cache
from math import isqrt

assert __debug__
scale = 10**31

def down(x):
    assert x >= 0
    return Q(isqrt(x.numerator*scale**2//x.denominator),scale)

def up(x):
    return down(x) + Q(1,scale)

V = Q('0.830795972918')
A = (1-V)/3
U = Q('0.830795972920')
assert U < Q(5,6) and V < U
x = Q('0.6562462023729254')
d = Q('1.8148143764622164')
h = Q('0.48520886483137804')
assert Q(1,2) < x < 1 and d > 0 and h > 0
p = d+h
r2 = x*(1-x)
u = (1+d-up((1+d)**2-4*d*(1-x)))/2
D = (1-d*(1-2*x))**2 + d**2*r2
lam = (1+2*h-d-up(D))/2
lam_hi = (1+2*h-d-down(D))/2
g2 = 3*d*d*r2/4
assert 1+h-d*(1-x) > 0 and lam <= lam_hi < -up(g2)
m = d+lam+g2/lam
test = [Q(1,3),u/(2+p),min(d,u+h)/(1+2*p),
        (h+d*(1-2*up(r2)))/(3*p),m/(1+2*p)]
margin = min(test)-(1-U)/3
assert margin > Q(3,10**13)
print('PASS strict separating witness at',U,'x',x)
print('normalized gap > 3/10^13, supporting types ffK and fKL')

# b=s-1.  Choose the orientation of the one f column by bisection.
@lru_cache(None)
def cap(b):
    a = 1-b
    u = A*(1+b)
    assert a >= 0 and 0 <= u <= b
    left,right = Q(1,2),Q(1)
    if a:
        for i in range(47):
            l = (left+right)/2
            y = V+u-b+u*(1-l)
            z = a-y
            assert z >= 0
            if (y >= z and 4*(y-z)**2*l*(1-l) >= (2*l-1)**2*y*z):
                left = l
            else:
                right = l
    l = left
    y = V+u-b+u*(1-l)
    z = a-y
    assert 0 <= l <= 1 and y >= 0 and z >= 0
    return down(y*z)+(u*down(l*(1-l))+down(3*b*(b-u)))/2

B = Q(7,100)
assert V > up(3*B) and 1-V-2*A*(1+B) > 0 and V > B
assert down((V+A-B)*(1-V-2*A*(1+B))) > V*up(B)-B*down(Q(3))/2
print('PASS direct construction for 0 <= b <=',B)

def cover(lo,hi,depth=0):
    assert depth < 40
    mid = (lo+hi)/2
    if all(2*cap(t)*down(mid) > V*(t+mid) for t in (lo,hi)):
        return 1,depth
    n,j = cover(lo,mid,depth+1)
    m,k = cover(mid,hi,depth+1)
    return n+m,max(j,k)

n,depth = cover(B,Q(1))
print('PASS exact tangent majorization over [7/100,1], intervals',n,'depth',depth)
print('PASS family infimum in [',V,',',U,') width',U-V)
