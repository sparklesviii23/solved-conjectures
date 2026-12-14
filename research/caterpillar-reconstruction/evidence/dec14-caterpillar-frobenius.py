# Finite-field truncated Taylor checks for dec14-caterpillar-frobenius.md.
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

    @lru_cache(None)
    def W(e):return [(S-x)**e for x in xs]
    @lru_cache(None)
    def K(i,e):return dot(vec[i],W(e))
    @lru_cache(None)
    def Z(i,j,e):return dot(vec[i],[x*y for x,y in zip(W(e),vec[j])])
    return m,lam,alpha,nu,K,Z

def disc():
    # Weighted e_i(t) are not needed; compute the product f and
    # its discriminant by fraction-free determinant over Z.
    def mul(a,b):
        v=[0]*(len(a)+len(b)-1)
        for i,x in enumerate(a):
            for j,y in enumerate(b):v[i+j]+=x*y
        return v
    A=[1,5,15,5,1]
    B=[1,2,6,13,23,12,5,1]
    f=mul(mul(A,B),B[::-1])
    g=[i*a for i,a in enumerate(f) if i]
    n=len(f)+len(g)-2
    rows=[[0]*j+h+[0]*(n-len(h)-j) for h in (f,g) for j in range(n-len(h)+1)]
    q=1
    for i in range(n-1):
        a=rows[i][i]
        assert a
        for j in range(i+1,n):
            for k in range(i+1,n):
                D=rows[j][k]*a-rows[j][i]*rows[i][k]
                assert D%q==0
                rows[j][k]=D//q
        q=a
    assert abs(rows[-1][-1])==2**24*3**61*7**9*13**14*19**4*31**6
    return abs(rows[-1][-1])

r=Random(37)
def check(J):
    m,lam,al,nu,K,Z=series(J)
    w=[None]+[(nu[i][0]) for i in range(1,m+1)]
    # independent table checks
    for i in range(1,m+1):
        a,c=al[i],w[i]
        if m==3:
            if a==0: assert (80*c-9)%p==0
            else: assert (10*c-1)%p==0 and (4*a*a-5)%p==0
        elif J in ((0,1,2),(1,2,3)):
            assert (3*a*a-1)%p==0 and (9*c-1)%p==0
        else:
            assert (9*a*a-7)%p==0 and (189*c-49-(30 if J==(0,1,3) else -30)*a)%p==0
    eta=m*inv(m+1)
    cnt=[0,0,0]
    for trial in range(15):
        # Independent y_i factors, set y_0=1.
        y=[1]+[r.randrange(2,p) for i in range(m)]
        def tensor(e,a,delta,s):
            L=sum(e)
            assert len(e)==len(a)+1==len(delta)+1
            n=len(e)
            T=[sum(a[:j]) for j in range(n)]
            D=[sum(delta[:j]) for j in range(n)]
            W=[(x-(j==0 or j==n-1)*eta)%p for j,x in enumerate(e)]
            mod=[[(lam[i]**d)*pow(y[i],h,p) for i in range(m+1)] for h,d in zip(a,delta)]
            # Compute all assignments at once by a transfer over modes.
            z=[K(i,e[0])*nu[i]*mod[0][i] for i in range(m+1)]
            for j in range(1,n-1):
                z=[nu[i]*mod[j][i]*sum(z[h]*Z(h,i,e[j]) for h in range(m+1)) for i in range(m+1)]
            result=sum(z[i]*K(i,e[-1]) for i in range(m+1))
            approx=0
            for l in range(n):
                for k in range(l+1,n):
                    for i in range(1,m+1):
                        factor=(pow(y[i],T[k]-T[l],p)-(s==0))
                        approx+=factor*W[l]*W[k]*w[i]*pow(al[i]*(D[k]-D[l]),s,p)
            approx*=pow(m+1,2,p)*pow(m,L+D[-1]-2,p)*inv(factorial(s))
            return result,approx%p
        def compare(s,Y1,Y2):
            v1,h1=tensor(*Y1,s)
            v2,h2=tensor(*Y2,s)
            assert not any((v1-v2)[:s+2])
            assert ((v1-v2)[s+2]-(h1-h2))%p==0
            cnt[s]+=int(h1!=h2)
        def part(total,n):
            z=[0]+sorted(r.sample(range(1,total),n-1))+[total]
            return [b-a for a,b in zip(z,z[1:])]
        def offset(total,n):
            a=[r.randint(-5,5) for _ in range(n-1)]
            return [(p-1)*x for x in a+[total-sum(a)]]
        def pal(n):
            A=[r.randint(1,9) for i in range((n+1)//2)]
            return A+A[:n//2][::-1]
        n=4+trial%3
        A=part(24,n); E=part(27,n+1); D=offset(2,n)
        compare(0,(E,A,D),(part(27,n+2),part(24,n+1),offset(2,n+1)))
        compare(1,(E,A,D),(E,A,offset(2,n)))
        E=pal(n+1); A=pal(n)
        H=[0]+pal(n-1)+[0]
        G=[d+(p-1)*(b-a) for a,b,d in zip(H,H[1:],D)]
        compare(2,(E,A,D),(E,A,G))
    assert all(t>=12 for t in cnt)
    return cnt

if __name__=="__main__":
    print('disc',disc())
    for J in ((0,1,2,3),(0,1,2),(0,1,3),(0,2,3),(1,2,3)):
        print(J,check(J))
