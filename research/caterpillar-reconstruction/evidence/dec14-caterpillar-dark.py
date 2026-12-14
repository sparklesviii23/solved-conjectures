# Supplementary audit of dec14-caterpillar-dark.md.
# Truncated-series class adapted from dec14-caterpillar-jensen.py.
from itertools import product, permutations
from functools import lru_cache
from collections import defaultdict
from random import Random

p = 1009
sz = 17
inv = lambda x: pow(x, -1, p)
class T(tuple):
    def __new__(cls, x=0):
        if isinstance(x, int):
            x = (x,)
        x = tuple(v%p for v in x)
        return tuple.__new__(cls, (x + (0,)*sz)[:sz])
    def __add__(x,y):
        if isinstance(y,int):
            return T((x[0]+y,)+x[1:])
        return T(a+b for a,b in zip(x,y))
    __radd__ = __add__
    def __neg__(x):
        return T(-a for a in x)
    def __sub__(x,y):
        return x+(-y)
    def __rsub__(x,y):
        return y+(-x)
    def __mul__(x,y):
        if isinstance(y,int):
            return T(a*y for a in x)
        z = [0]*sz
        for i,a in enumerate(x):
            if a:
                for j,b in enumerate(y[:sz-i]):
                    z[i+j] += a*b
        return T(z)
    __rmul__ = __mul__
    def __pow__(x,n):
        if n<0:
            return x.recip()**(-n)
        y = T(1)
        while n:
            if n&1:
                y *= x
            n >>= 1
            if n:
                x *= x
        return y
    @lru_cache(None)
    def recip(x):
        a = inv(x[0])
        y = [a]
        for i in range(1,sz):
            y.append(-a*sum(x[j]*y[i-j] for j in range(1,i+1))%p)
        return T(y)
    def __truediv__(x,y):
        return x*(inv(y) if isinstance(y,int) else y.recip())
    def log(x):
        assert x[0] == 1
        v = x-1
        return v-v*v/2+v**3/3

eps = T((0,1))
from fractions import Fraction as F
from math import factorial



def cv(x):
    return x.numerator*inv(x.denominator)%p
def drop(x,n):
    assert not any(x[:n])
    return T(x[n:])
q=eps
xs=[q**i for i in range(4)]
B=[sum(xs)-x for x in xs]
g=[x*b for x,b in zip(xs,B)]
ordg=[1,1,2,3]
def vector(w):
    return [q**(3-h)/(drop(y,h)+w*q**(3-h)) for y,h in zip(g,ordg)]
def secular(w):
    return sum(1-w*x for x in vector(w))-1
w=T(cv(-F(3,2)))
dw=(secular(w+q)-secular(w))[1]
assert secular(w)[0]==0
for k in range(1,sz):w-=q**k*(secular(w)[k]*inv(dw))
assert secular(w)==T()
v=vector(w)
mu=sum((1-w*x)*x for x in v).recip()
assert mu[0]==cv(F(1,4))
def K(z):
    s=sum(z)
    return [s-x for x in z]

def direct(ells,end=False):
    # Raw series for q^(3+3D) times the amplitude (2).
    row=v
    for j,ell in enumerate(ells[::-1]):
        if j:row=K(row)
        row=[u*x*b**ell for u,x,b in zip(row,xs,B)]
    if not end:row=[a*b*mu for a,b in zip(row,v)]
    s=sum(row)*w**(1-len(ells))
    return next((i-3*len(ells),x) for i,x in enumerate(s) if x)

def mark(a,i):
    if i==0:return 1,-a
    if a<0:return -1,1
    return 0,2 if i==3 else -1

def expect(ells,end=False):
    d=len(ells)-1
    a,b=ells[0]-1,ells[-1]-1
    if d==0:
        if not end:return 0,F(1)
        if a==1:return 2,-F(3,2)
        return 1,-a
    if not end and d==1:
        if a==b==-1:return 0,F(2,3)
        if min(a,b)>0:return 0,F(1)
        return 0,F(6+max(a,b),6)
    order0=-3*d+(0 if end else 3)
    coeff0=(-F(2,3))**d*(1 if end else F(1,4))
    middle=ells[:-1] if end else ells[1:-1]
    out=defaultdict(int)
    for colors in product(range(4),repeat=len(middle)):
        if any(i==j for i,j in zip(colors,colors[1:])):continue
        x,h=mark(b,colors[-1])
        y,t=(0,1) if end else mark(a,colors[0])
        cost=sum(i or m for i,m in zip(colors,middle))
        out[x+y+cost]+=h*t
    low=min(out)
    assert out[low]
    return order0+low, coeff0*out[low]


def posvec(w):
    return [(w+drop(y,1)).recip() for y in g]
def possec(w):
    return sum(1-w*x for x in posvec(w))-1
W=T(1)
dw=(possec(W+q)-possec(W))[1]
assert possec(W)[0]==0
for k in range(1,sz):W-=q**k*(possec(W)[k]*inv(dw))
assert possec(W)==T()
V=posvec(W)
MU=sum((1-W*x)*x for x in V).recip()
assert MU[0]==2
def posorder(ells,end=False):
    row=V
    for j,ell in enumerate(ells[::-1]):
        if j:row=K(row)
        row=[u*x*b**ell for u,x,b in zip(row,xs,B)]
    if not end:row=[a*b*MU for a,b in zip(row,V)]
    s=sum(row)*W**(1-len(ells))
    return next(i-len(ells) for i,x in enumerate(s) if x)

counts=[0,0]
for end in (False,True):
    for d in range(5):
        for ell in product(range(4),repeat=d+1):
            if ell[-1]==1 or (end and ell[0]==0) or (not end and ell[0]==1):continue
            u,c=expect(ell,end)
            val=direct(ell,end)
            assert val==(u,cv(c)), (ell,end,val,u,c)
            positive=posorder(ell,end)
            adj=abs(c)*F(2,3)**(sum(ell)-len(ell)-positive)
            if u>=(-2 if end else -4):assert adj<=1 and (u>=0 or adj<1), (ell,end,u,c,positive,adj)
            counts[int(end)]+=1
print("interior/end leading terms:",counts)
