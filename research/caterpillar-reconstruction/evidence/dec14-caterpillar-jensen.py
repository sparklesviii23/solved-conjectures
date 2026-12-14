# Finite-field jet checks for dec14-caterpillar-jensen.md.
# Run Python 3 with assertions enabled. No third-party dependencies.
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

def kapp(e):return F(e*(2*e-5),3*(3-4*e))
def K0(e):return -F(e*(e-1)*(12*e-23),12*(3*e-2)*(4*e-3))
def L0(e):return -F(e*(e-1)*(2*e**2-52*e+93),27*(4*e-3)**2)
def R(i,j):return F((3*(i+j)-7)*(2*i*j-5*(i+j)+2),9*(2*(i+j)-5))

def series(pal):
    m = len(pal)-1
    gamma=[(j-sum(pal)*inv(m+1))%p for j in pal]
    xs=[T(c**k*inv(factorial(k)) for k in range(sz)) for c in gamma]
    S=sum(xs)
    def dot(u,v):return sum(x*a*b for x,a,b in zip(xs,u,v))
    def lift(start,f):
        a = T(start)
        assert f(a)[0] == 0
        df = (f(a+eps)-f(a))[1]
        for i in range(1,sz):a -= eps**i * (f(a)[i]*inv(df))
        assert f(a) == T()
        return a
    lam=[lift(m,lambda t:sum(x/(t+x) for x in xs)-1)]
    vec=[[(x+lam[0]).recip() for x in xs]]
    alpha=[None]
    for a in range(p):
        if a not in gamma and sum(inv(c-a) for c in gamma)%p==0:
            aa=lift(a,lambda t:sum(x/(T(x[1:])-t) for x in xs)-eps)
            alpha.append(a)
            lam.append(-1-eps*aa)
            vec.append([(T(x[1:])-aa).recip() for x in xs])
    assert len(lam)==m+1
    modes=range(1,m+1)
    nu=[dot(v,v).recip() for v in vec]
    mu=[nu[0]]+[a*eps**2 for a in nu[1:]]
    ell={i:(-lam[i]).log() for i in modes}

    # Independent direct product of the projector factors.
    def R(i):return dot(vec[i],[v*(S-x) for v,x in zip(vec[i],xs)])*nu[i]
    @lru_cache(None)
    def K(i):return dot(vec[i],[S-x for x in xs])
    @lru_cache(None)
    def Z(i,j):return dot(vec[i],[v*(S-x) for v,x in zip(vec[j],xs)])
    def calc(d,I,i):
        r=len(d)
        j=[i if b else 0 for b in I]
        num=K(j[0])*K(j[-1])
        for a,b in zip(j,j[1:]):num*=Z(a,b)
        for a,g in zip(j,d):num*=nu[a]*lam[a]**g
        den=K(0)**2*nu[0]*R(0)**(r-1)*lam[i]**sum(d)*(R(i)/R(0))**r
        den*=nu[i]*nu[0]/(R(0)*R(i))
        G=num/den
        assert G[:2]==(0,0)
        return T(G[2:])
    X=-m*(1-eps)
    H=1+eps/m
    V=(1+eps)/(m+1)
    if m==3:
        X-=3*eps**2*19/36
        H+=eps**2*13/54
        V+=eps**2*199/1728
        assert (V*(H-X)-H)[:3]==(0,0,inv(108))
    def predicted(d,I):
        runs=sum(b and (j==0 or not I[j-1]) for j,b in enumerate(I))
        if runs>1:return T()
        return X**sum(x for x,b in zip(d,I) if not b)*H**I.count(0)*V**(I[0]+I[-1])
    central=next((i for i in modes if alpha[i]==0),-1)
    extreme=next(i for i in modes if alpha[i])
    rng=Random(1924)
    counts=[0,0,0,0]
    for r in range(1,7):
        for trial in range(4):
            d=[rng.randrange(1,200) for j in range(r)]
            for I in product((0,1),repeat=r):
                if not any(I):continue
                f=calc(d,I,extreme)
                want=predicted(d,I)
                assert f[0]==want[0] and f[1]*inv(alpha[extreme])%p==want[1]
                if m==3:
                    z=calc(d,I,central)
                    assert (f[2]-z[2]*8*inv(9))*4*inv(5)%p==want[2], (d,I,f[:3],z[:3],want[:3])
                counts[sum(b and (j==0 or not I[j-1]) for j,b in enumerate(I))]+=1
    print('palette',pal,'by_runs',counts)

def bounds():
    intervals=[]
    for a,(sl,tl,ul) in ((F(1,5),(-86,12,15)),(F(1,4),(-131,24,29))):
        E=a*(1-a+2*a**2-a**3+a**4)
        T=a*(1+a*a-a**3)
        sl,tl,ul=map(lambda x:F(x,1000),(sl,tl,ul))
        sr,tr,ur=[x+F(1,1000) for x in (sl,tl,ul)]
        f=lambda y:y**4+E*y*y+2*a**3*(1-a+a*a-a**3)*y-3*a**6
        g=lambda y:y**3+T*y-2*a**4
        assert f(sl)>0>f(sr) and f(tl)<0<f(tr) and g(ul)<0<g(ur)
        # Enclosures of 1+Re(U) in each palette.
        intervals.append([
         ((sr+tr)**2/(2*(E+sl**2+sr*tl+tr**2)),(sl+tl)**2/(2*(E+sr**2+sl*tr+tl**2))),
         (ul**2/(2*(T+ur**2)), ur**2/(2*(T+ul**2)))])
    print('arc lower bounds:')
    for (x,y),(z,t) in zip(*intervals):
        assert x<y<z<t and z-y>F(7,10000)
        print(z-y)
    assert 432*1200<10**12//10**6
    assert 10*5**6*100<10**12
    assert 10**10*201**2 < 2**(2*200-10)
    print('bounds passed')

def trades():
    # Exact finite stress on §§3–4 equations: offsets |a|<=40, ordinals <=40.
    count=0
    for J in range(2,41):
        for i,j in product(range(1,41), repeat=2):
            for a in (None,*range(-40,41)):
                def admissible(x):
                    if a is None:return (1-x)*(J-j)+x==i-j
                    if a<0:return ((1-x)*(J-j)+x)*x**(-a)==(i-j)*(x**(-a)-1)
                    return (1-x)*(J-j)+x==(i-j)*(1-x**a)
                if admissible(-3) and admissible(-2):
                    assert a is None and i==J==j+1
                    count+=1
            for a in range(1,41):
                for u,v in ((i,j),(j,i)):
                    if all(i+j*x**(a+1)-u*x-v*x**a==((1-x)*J+x)*(1-x**a) for x in (-3,-2)):
                        assert i==J==j+1 and (a==1 or v==i)
                        count+=1
    print('unresolved before curvature',count)
    assert F(1,4)*(F(19,36)*3+F(13,54)+F(1,3)-3+4*F(199,432))-F(13,54)==F(1,108)

if __name__=='__main__':
    bounds()
    series((0,1,2,3))
    series((0,1,3))
    trades()
