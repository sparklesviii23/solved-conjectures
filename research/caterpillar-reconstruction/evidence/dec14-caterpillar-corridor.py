# Exact direct 3-adic replay for corridor.md. Python 3.10+, no dependencies.
# The ring is Z[i]/(3^K), i^2=-1; q=1+3z with z=1+i.
# No symbolic reduction formulas enter the word evaluations.
from itertools import permutations, product
from math import comb
from random import Random
from functools import lru_cache
K=32; M=3**K
class R:
    __slots__=('a','b')
    def __init__(x,a,b=0):x.a=a%M;x.b=b%M
    def __repr__(x):return str((x.a,x.b))
    def __add__(x,y):
        if type(y)==int:return R(x.a+y,x.b)
        return R(x.a+y.a,x.b+y.b)
    __radd__=__add__
    def __neg__(x):return R(-x.a,-x.b)
    def __sub__(x,y):return x+(-y)
    def __rsub__(x,y):return y+(-x)
    def __mul__(x,y):
        if type(y)==int:return R(x.a*y,x.b*y)
        return R(x.a*y.a-x.b*y.b,x.a*y.b+x.b*y.a)
    __rmul__=__mul__
    def __pow__(x,n):
        if n<0:return x.inv()**(-n)
        y=one
        while n:
            if n&1:y*=x
            n//=2
            if n:x*=x
        return y
    def inv(x):return R(x.a,-x.b)*pow((x.a*x.a+x.b*x.b)%M,-1,M)
    def __truediv__(x,y):return x*(R(y) if type(y)==int else y).inv()
    def __floordiv__(x,p):
        assert x.a%p==x.b%p==0
        return R(x.a//p,x.b//p)
    def div(x,y):
        for k in range(K):
            if not y.zero(3):return x/y
            x=x//3;y=y//3
        assert False
    def zero(x,p=3):return not(x.a%p or x.b%p)
one=R(1);i=R(0,1);z=1+i;q=1+3*z
x=[q**l for l in range(4)]
B=[(sum(x)-t)//3 for t in x]
def dot(f,g):return sum(x[j]*f[j]*g[j] for j in range(4))
def mm(a,b):
    return tuple(tuple(sum(u*v for u,v in zip(row,col)) for col in zip(*b)) for row in a)
def diag(a):return tuple(tuple(v if k==j else R(0) for k in range(4)) for j,v in enumerate(a))
def mpow(a,d):
    r=diag([one]*4)
    while d:
        if d&1:r=mm(r,a)
        d//=2
        if d:a=mm(a,a)
    return r
def op(g):return tuple(tuple(R(0) if j==k else -v for k,v in enumerate(g)) for j in range(4))
def eig(h):
    g=[a*b**h for a,b in zip(x,B)]
    # p(lambda)=lambda^4-e_2 lambda^2+2 e_3 lambda-3 e_4
    f=[one]
    for t in g:
        f=[a-b*t for a,b in zip([0]+f,f+[0])]
    f=[(j-3)*t for j,t in enumerate(f)]
    def lift(f,x):
        for _ in range(6):
            a=b=R(0)
            for c in reversed(f):b=b*x+a;a=a*x+c
            x-=a/b
        assert sum((c*x**j for j,c in enumerate(f)),R(0)).zero(3**26)
        return x
    def vec(r,k):return [R(3**k).div(t-r) for t in g]
    E=[vec(lift(f,R(0)),0)]
    if h==0:
        f=[sum(f[j]*comb(j,l)*3**l for j in range(l,5))//27 for l in range(5)]
    for b in [0,i*z,-i*z]:
        r=lift(f,1+b if h else -b if type(b)!=int else R(0))
        e=vec(r if h else 1+3*r,(not h)+(b==0))
        E.append(e)
    for e in E:
        a=[sum(t*v for t,v in zip(row,e)) for row in op(g)]
        assert all((u*v-w*t).zero(3**23) for u,w in zip(a,e) for v,t in zip(e,a))
    return E
E=[eig(0),eig(1)]
r=op(x)
@lru_cache(None)
def gap(d):return mpow(r,d)
markers=diag(B)
V2=[dot([one]*4,f)**2//9/dot(f,f) for f in E[0][1:]]
assert V2[0].zero(9) and not V2[0].zero(27)
assert not V2[1].zero() and not V2[2].zero()
W=[one,1+i*z,1-i*z]
def matrix(d):
    h,t=int(bool(d[0])),int(bool(d[-1]))
    m=gap(d[0])
    for k in d[1:]:
        m=mm(mm(m,markers),gap(k))
    w=mm(E[h],diag(x))
    return mm(mm(w,m),tuple(zip(*E[t])))
def obs(d):
    H=matrix(d)
    return {(i,j):(H[1+i][1+j]*H[0][1+i]).div(H[1+i][1+i]*H[0][1+j]*V2[i])
             for i,j in permutations(range(3),2)}
def verify(d,e,m):
    assert sum(d)==sum(e)
    L=len(d)-1
    F=obs(d);G=obs(e)
    d0=[d[k]+int(k in (0,L)) for k in range(L+1)]
    e0=[e[k]+int(k in (0,L)) for k in range(L+1)]
    assert all(a==b or min(a,b)>=m for a,b in zip(d0,e0))
    for i,j in F:
        y=W[i]/W[j]
        Z=sum(((int(a==m)-int(b==m))*y**(k-1) for k,(a,b) in enumerate(zip(d0,e0))),R(0))
        E=(-1)**(m+1)*Z
        if m>=2:
            S=[(sum(d[:k+1])-sum(e[:k+1])) for k in range(L+1)]
            assert all(a%3**(m-2)==0 for a in S)
            S=[a//3**(m-2) for a in S]
            A=sum(S[k]*y**k for k in range(L))
            B=sum((S[k-1]*y**(k-1) for k in range(1,L) if d[k]==1),R(0))
            E+=(1-y)*(W[j]**2*A+W[j]*B)
        diff=(F[i,j]-G[i,j])//(3**m)
        assert (diff+E/W[i]/W[j]).zero(),(d,e,m,i,j,diff,E)
rng=Random(57822)
cnt=0
for h,t,m in product(range(2),range(2),range(1,9)):
    for b in range(8):
        L=rng.randrange(3,9)
        d=[h]+[rng.randrange(1,9) for _ in range(L-1)]+[t]
        a,b=rng.sample([k for k in range(L+1) if d[k]],2)
        e=d.copy()
        k=3**max(m-2,0)*rng.choice([1,2,4])
        d[a]=e[a]=max(1,m-(a in (0,L)))+rng.randrange(2)
        d[b]=e[b]=max(1,m-(b in (0,L)))+rng.randrange(2)
        d[a]+=k;e[b]+=k
        verify(d,e,m);cnt+=6
print("Direct spectral 3-adic gap comparisons",cnt)
