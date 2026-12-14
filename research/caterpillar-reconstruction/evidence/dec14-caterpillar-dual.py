# Regression for dec14-caterpillar-dual.md. Run Python 3 with assertions.
# The truncated-series class is adapted from dec14-caterpillar-jensen.py.
from itertools import product, permutations
from functools import lru_cache
from collections import defaultdict
from random import Random

p = 1009
sz = 10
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


def test_irred(poly,m):
    for d in range(1,(len(poly)-1)//2+1):
        for coeff in product(range(m), repeat=d):
            g = coeff+(1,)
            h = list(reversed(poly))
            while len(h)>d:
                lead=h.pop()
                for k in range(d):h[len(h)-d+k]-=lead*g[k]
            assert any(z%m for z in h)

test_irred([1,0,-1707,-33740,-168168],19)
test_irred([1,1707,4*168168,4*168168*1707-33740**2],11)
test_irred([1,0,-213,-1080],11)
print("specialization checks ok")

def cv(x):
    return x.numerator*inv(x.denominator)%p

def shift(t):
    assert t[0]==0
    return T(t[1:])

def check(pal):
    m=len(pal)-1
    gamma=[(j-sum(pal)*inv(m+1))%p for j in pal]
    xx=[T(v**k*inv(factorial(k)) for k in range(sz)) for v in gamma]
    S=sum(xx)
    g=[v*(S-v)/m for v in xx]
    C=[(S-v).recip()*m for v in xx]
    def prod(u,v,w=False):return sum(x*a*b*(c if w else 1) for x,a,b,c in zip(g,u,v,C))
    def lift(x,f):
        v=T(x)
        assert f(v)[0]==0
        df=(f(v+eps)-f(v))[1]
        for k in range(1,sz):v-=eps**k*(f(v)[k]*inv(df))
        assert f(v)==T()
        return v
    lam0=lift(m,lambda t:sum(x/(t+x) for x in g)-1)
    v0=[(lam0+x).recip() for x in g]
    mu0=prod(v0,v0).recip()
    H0=mu0*prod(v0,v0,True)
    one=[T(1)]*(m+1)
    count=0
    for alpha in range(p):
        if alpha in gamma or sum(inv(j-alpha) for j in gamma)%p:continue
        count+=1
        a=cv(F(m-1,m))
        # epsilon*v_i is regular on a negative branch, as is mu_i/epsilon^2.
        t=lift(alpha*a,lambda t:sum(x/(shift(x-1)-t) for x in g)-eps)
        lam=-1-eps*t
        v=[(shift(x-1)-t).recip() for x in g]
        mu=prod(v,v).recip()
        Hi=mu*prod(v,v,True)
        I=shift(prod(v0,v,True))
        X=lam0/lam
        H=H0/Hi
        V=H0/(mu0*I)
        U=eps**2*mu*mu0*I**2/(Hi*H0)
        assert (X[0],H[0],V[0])==((-m)%p,1,cv(F(m-1,m+1)))
        jets=[(j/j[0]).log() for j in (X,H,V)]
        for j,r in zip(jets,[-F(m-1,m),-F(1,m),-F(2*m-1,m*(m-1))]):
            assert j[1]==alpha*cv(r)%p
        if m==3:
            assert (alpha*alpha)%p in (0,cv(F(5,4)))
            expected=([F(49,180),F(17,120),-F(49,96)] if alpha else
                      [F(1,90),F(37,90),F(37,144)])
            assert [j[2] for j in jets]==list(map(cv,expected))
        for d in [(3,),(1,1),(4,7,3),(7,2,3,1),(2,5,1,1,3),(8,1,4,2,3,7)]:
            # Direct rank-one transfer projected on the two actual branches.
            out=one
            for k,l in enumerate(reversed(d)):
                if k:out=[a*c for a,c in zip(out,C)]
                aa=lam0**l*mu0*prod(v0,out)
                bb=lam**l*mu*prod(v,out)
                out=[aa*x+bb*y for x,y in zip(v0,v)]
            pos=lam0**sum(d)*mu0*H0**(len(d)-1)
            val=(prod(one,out)/pos-1)*X**sum(d)*H**len(d)
            tot=T()
            for sub in product((0,1),repeat=len(d)):
                runs=sum(x and (k==0 or not sub[k-1]) for k,x in enumerate(sub))
                if not runs: continue
                ex=sum(w for w,b in zip(d,sub) if not b)
                tot+=X**ex * H**sub.count(0) * V**(sub[0]+sub[-1]) * U**runs
            assert val[:5]==tot[:5]
    assert count==m
    print(pal, "negative branches:",count, "checks ok")
check((0,1,2,3))
check((0,1,3))

from fractions import Fraction as F
def j(alpha,c):
 a=F(2,3)
 e=F(5,6)-F(4,3)*c
 hp=-F(25,72)
 hi=-F(5,4)+(a*a*c+e)/2+F(5,8)*(4*a*a*c+a*a*alpha)
 io=-F(5,2)+F(5,8)*(F(5,4)+e)+F(17,16)*(F(5,9)+a*a*alpha)
 return [F(25,36)-e+a*a*alpha/2,hp-hi+alpha/18,hp-F(115,144)-2*io+F(25,72)*alpha]
J=j(F(5,4),F(1,10));K=j(F(0),F(9,80))
X,Y,Z=[(x-F(8,9)*y)*F(4,5) for x,y in zip(J,K)]
print(J,K,X,Y,Z)
# X=−3 exp(−2/3 + X), H=exp(−1/3 + Y), V=1/2 exp(−5/6+Z)
p=lambda a,b:a*a/2+b
for A,B in [(-7,1)]:
 v=-F(3,2)*p(-F(3,2)-F(B,3),Z+X+B*Y)-F(1,2)*p(-F(5,6)-F(A,3),Z+A*Y)+3*p(-F(2,3),X)
 print(v)

assert (X,Y,Z,v)==(F(17,81),-F(29,162),-F(383,648),-F(23,18))
