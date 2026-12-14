# Finite-field truncated Taylor checks for dec14-caterpillar-blocks.md.
# Run Python 3 with assertions enabled. No third-party dependencies.
from itertools import product, permutations
from functools import lru_cache
from collections import defaultdict
from random import Random

p = 1009
sz = 8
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

def rational():
    # Forward differences in §6, common denominator 216*(...).
    def df(f,t):return f(t+1)-f(t)
    for j in range(2):
        assert df(K0,j+1)<0 and df(lambda e:L0(e)+3*K0(e)/2,j+1)<0
    # Coefficient signs by interpolation at nonnegative integers.
    def interpolate(f,d):
        coeff = [F(0)]*(d+1)
        poly = [F(1)]
        for i in range(d+1):
            v = (f(i)-sum(c*i**j for j,c in enumerate(coeff)))/factorial(i)
            for j,a in enumerate(poly):coeff[j] += v*a
            poly = [a-i*b for a,b in zip([0]+poly,poly+[0])]
        return coeff
    for f in [lambda e:-K0(e), lambda e:-L0(e)-3*K0(e)/2, lambda e:kapp(e)-3*K0(e)]:
        def poly(x):
            e = x+2
            return df(f,e)*216*(3*e-2)*(3*e+1)*(4*e-3)**2*(4*e+1)**2
        # Degree <=7, from the denominators and the quadratic polynomial part.
        assert all(c>=0 for c in interpolate(poly,7)) and poly(0)>0
    # Polynomial identities after clearing denominators have degree <=5.
    for x in range(6):
        e=x+13
        assert kapp(e)-1-3*K0(e)==F((x+12)*(12*x*x+151*x+7),12*(3*x+37)*(4*x+49))
        assert R(x+2,1)+F(3,2)==-F(6*x*x+4*x+3,6*(2*x+1))
        assert R(x+3,2)+F(3,2)==-F(6*x*x+28*x+41,18*(2*x+5))
    hits=[]
    for u in range(2,13):
        assert L0(u)/K0(u)<0
        for i in range(3,14):
            for j in range(3,i):
                if L0(u)/K0(u)==R(i,j):
                    change=F((2*j-5)*(3*i+3*j-7),i)*K0(u)-kapp(u)+1
                    hits.append((u,i,j,change))
    assert hits==[(3,6,3,F(145,189))]
    return hits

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
    def rd(a):return a.numerator*inv(a.denominator)%p
    def f(e):return (-e*inv(m)+(m+1)*e*(e-1)//2*inv(m*m))%p
    def k(e):return (1-e*(m+1)*inv(m))%p
    def ka(e):return f(e)*inv(k(e))%p
    def b(e):return (e*(e-1)//2*inv(m*m)-(m+1)*e*(e-1)*(e-2)//6*inv(m**3)+e*f(e)*inv(2*m))%p
    def g(e):return e*(2*e+195)*inv(9)%p
    def norm(x):return x/x[0]
    def sqrt(x):
        # constant one
        assert x[0]==1
        h=T(1)
        for _ in range(3):h=(h+x/h)/2
        return h
    @lru_cache(None)
    def W(e):return [(S-x)**e for x in xs]
    @lru_cache(None)
    def K(i,e):return dot(vec[i],W(e))
    @lru_cache(None)
    def Z(i,j,e):return dot(vec[i],[x*y for x,y in zip(W(e),vec[j])])
    @lru_cache(None)
    def H(i,e):return nu[i]*Z(i,i,e)
    @lru_cache(None)
    def B(i,j,e):return T(Z(i,j,e)[2:])/sqrt(norm(H(i,e)*H(j,e)))/m**e
    cnt=[0]*4
    for i,j in permutations(modes,2):
        for e in range(1,39):
            assert K(i,e)[0]==0
            K1=T(K(i,e)[1:])/m**e
            assert K1[:2]==(k(e),alpha[i]*f(e)%p)
            assert Z(i,j,e)[:2]==(0,0)
            assert B(i,j,e)[:2]==(f(e),((alpha[i]+alpha[j])*b(e))%p)
            assert H(i,e)[0]==pow(m,e,p)
            assert Z(i,0,e)[1]==(-e*m**(e-1))%p
            if m==3:
                ll=ell[i]-ell[j]
                d=nu[i][0]-nu[j][0]
                Y1=norm(T(K(i,e)[1:])/T(K(j,e)[1:])).log()-ll*ka(e)
                Y2=norm(H(i,e)/H(j,e)).log()+ll*e/3
                assert Y1[:3]==(0,0,d*100*rd(L0(e))%p)
                assert Y2[:3]==(0,0,d*g(e)%p)
            cnt[0]+=1

    @lru_cache(None)
    def power(i,d):return lam[i]**d
    rng=Random(31785+m)
    for r in range(1,7):
        for t0 in range(10):
            a=[rng.randint(1,1+t0%4) for _ in range(r)]
            d=[rng.randint(-4,6) for _ in range(r)]
            e=[rng.randint(1,9) for _ in range(r+1)]
            Tm=sum(a); L=sum(e); D=sum(d)
            P=[sum(a[:j]) for j in range(r+1)]
            Q=[sum(d[:j]) for j in range(r+1)]
            cuts=defaultdict(list)
            N=defaultdict(int)
            pred=defaultdict(int)
            for j in range(1,r):
                cuts[P[j]].append((e[j],e[0],e[1:j],Q[j]))
                cuts[Tm-P[j]].append((e[j],e[r],e[j+1:r],D-Q[j]))
                for i in range(1,j):
                    N[P[j]-P[i]] += f(e[i])*f(e[j])
            for j in range(1,r+1):
                for i in range(j):
                    wi=e[i]-m*inv(m+1)*(i==0)
                    wj=e[j]-m*inv(m+1)*(j==r)
                    pred[P[j]-P[i]] += wi*wj*pow(-m,Q[i]-Q[j],p)
            # Raw products use scaled r_i, not the Taylor expressions.
            G=defaultdict(T)
            for palette in [(0,1),tuple(modes)]:
                for w in product(palette,repeat=r):
                    if palette==(0,1) and 0 not in w:continue
                    J=[0]*(m+1)
                    A=K(w[0],e[0])*K(w[-1],e[-1])
                    for h,y in enumerate(w):
                        J[y]+=a[h]
                        A*=nu[y]*power(y,d[h])
                        if h:A*=Z(w[h-1],y,e[h])
                    G[tuple(J)] += A
            def mono(i):return tuple(Tm*(i==u) for u in range(m+1))
            for i,j in permutations(modes,2):
                ln=ell[i]-ell[j]
                for u in range(1,Tm):
                    mvec=tuple(u*(i==h)+(Tm-u)*(j==h) for h in range(m+1))
                    raw=T(G[mvec][4:])/T((G[mono(j)]*mu[i])[4:])
                    expected=T()
                    for local,end,prev,offset in cuts[u]:
                        X=offset+ka(end)-(2*sum(prev)+local)*inv(2*m)
                        expo=ln*X+ln**2*X*X/2
                        if m==3:
                            Y=100*rd(L0(end))+sum(g(t)for t in prev)+g(local)*inv(2)
                            expo+=eps**2*(nu[i][0]-nu[j][0])*Y
                        expected+=B(i,j,local)*(1+expo)
                    expected+=mu[j]*N[u]+mu[i]*N[Tm-u]
                    t=3 if m==3 else 2
                    assert raw[:t]==expected[:t],(pal,e,d,a,i,j,u,raw,expected)
                    if m==2:
                        # Odd log-ratio terms cancel in sum with modes swapped.
                        mvec2=tuple(u*(j==h)+(Tm-u)*(i==h)for h in range(m+1))
                        raw2=T(G[mvec2][4:])/T((G[mono(i)]*mu[j])[4:])
                        other=T()
                        for local,end,prev,offset in cuts[u]:
                            X=offset+ka(end)-(2*sum(prev)+local)*inv(2*m)
                            other+=B(i,j,local)*(1-ln*X+ln**2*X*X/2)
                        other+=mu[i]*N[u]+mu[j]*N[Tm-u]
                        assert (raw+raw2)[:3]==(expected+other)[:3]
                    cnt[1]+=1
            for u in range(1,Tm):
                raw=G[(Tm-u,u)+(0,)*(m-1)]/G[mono(0)]
                assert raw[:3]==(0,0,nu[1][0]*(m+1)*inv(m*m)*pred[u]%p)
                cnt[2]+=1
            if m==3:
                lead=pow(3,L,p)*k(e[0])*k(e[-1])*(-1 if D%2 else 1)
                for i in modes:lead=lead*nu[i][0]%p
                triples=defaultdict(int)
                for i in range(1,r):
                    for j in range(i+1,r):
                        for x,y,z in permutations(modes):
                            J=[0]*4
                            J[x],J[y],J[z]=P[i],P[j]-P[i],Tm-P[j]
                            triples[tuple(J)]+=lead*f(e[i])*f(e[j])
                for J,A in G.items():
                    if all(J[1:]):
                        assert A[:7]==(0,)*6+(triples[J]%p,)
                        cnt[3]+=1
    return cnt

if __name__=='__main__':
    print(rational())
    for pal in [(0,1,2,3),(0,1,3)]:print(pal,series(pal))
