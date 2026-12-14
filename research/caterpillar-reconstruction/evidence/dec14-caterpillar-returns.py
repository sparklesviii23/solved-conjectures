# Supplementary local checks for dec14-caterpillar-returns.md and its extensions.
# Series class adapted from dec14-caterpillar-jensen.py.
from itertools import product, permutations
from functools import lru_cache
from collections import defaultdict
from random import Random

p = 1009
sz = 29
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

def K(z):
    s=sum(z)
    return [s-x for x in z]

def dot(x,y):
    return sum(a*b for a,b in zip(x,y))

def pair(x,y):
    return sum(x)*sum(y)/3-dot(x,y)

sz=9
eps=T((0,1))
@lru_cache(None)
def root(a):
    return next(i for i in range(p) if (i*i-a)%p==0)

def sqr(z,first):
    first%=p
    assert first*first%p==z[0] and first
    y=T(first)
    for i in range(1,sz):
        y+=(z-y*y)[i]*inv(2*first)*eps**i
    return y

def check1():
    imag=root(-1)
    a=[0,root(5)*inv(2)%p,-root(5)*inv(2)%p]
    C=[cv(F(9,80)),cv(F(1,10)),cv(F(1,10))]
    slopes=[1,cv(F(2,3)),cv(F(1,3))]
    curve=[-1,cv(F(188,9)),cv(F(383,9))]
    x=[T([cv((F(c)-F(3,2))**i/factorial(i)) for i in range(sz)]) for c in range(4)]
    one=[T(1)]*4
    B=[(sum(x)-y)/3 for y in x]
    G=[x,[a*b for a,b in zip(x,B)],[a*b*b for a,b in zip(x,B)]]
    # 0,1,2 negative, index 3 positive
    lam={}
    vec={}
    for s,i in product(range(3),range(4)):
        k=int(i<3)
        def eigval(w):return -1-eps*w if k else w
        def vl(w):return [drop(g+eigval(w),k).recip() for g in G[s]]
        def sec(w):return sum(vl(w))-3*eps**k/eigval(w)
        w=T(slopes[s]*a[i] if k else 3)
        assert sec(w)[0]==0
        dw=(sec(w+eps)-sec(w))[1]
        for u in range(1,sz-k):w-=eps**u*(sec(w)[u]*inv(dw))
        lam[s,i]=eigval(w)
        v=vl(w)
        z=sqr(lam[s,i]/dot(v,[y*t for y,t in zip(v,G[s])]),
              imag*slopes[s]*root(C[i]) if k else root(12))
        vec[s,i]=[z*t for t in v]
    L=[dot(G[1],vec[0,i]) for i in range(4)]
    H={(i,j):pair(vec[0,i],vec[1,j]) for i,j in product(range(4),repeat=2)}
    def h(i,j):return root(C[i])*root(C[j])*inv(a[i]-a[j])%p
    for i,j in product(range(4),repeat=2):
        assert H[i,j][0]==int(i==j)
        if i==j:assert H[i,j][1]==0
        elif max(i,j)<3:
            assert H[i,j][1]==h(i,j)
            for s in range(2):
                r=(lam[s,i]/lam[s,j]).log()
                assert r[1]==(a[i]-a[j])*slopes[s]%p
                assert r[2]==(C[i]-C[j])*curve[s]%p
        elif i==3:
            assert H[i,j][1]==imag*root(C[j])*inv(root(12))%p
            assert H[i,j][1]==-H[j,i][1]%p
            assert (L[j]/L[3])[1]==-H[i,j][1]*inv(3)%p

    def apply(c,v):
        return K([g*u for g,u in zip(G[c],v)])
    def trans(s,c,i,j):
        return pair(vec[s,i],apply(c,apply(c,vec[s,j])))
    def tr(s,i,j):
        return pair(vec[s,i],vec[1-s,j])
    def E(s,i):
        return L[i] if s==0 else pair(one,vec[s,i])
    catalog={(0,1):(F(-2),F(2216,9)),(1,0):(F(4,3),F(-3088,9)),
             (1,2):(F(-28,9),F(8816,27))}
    switches=[cv(-F(293,3)),cv(F(-102))]
    for i,j in permutations(range(3),2):
        for s,c in catalog:
            tmp=trans(s,c,i,j)/(root(C[i])*root(C[j]))
            rho,kappa=map(cv,catalog[s,c])
            assert tmp[2]==rho
            assert tmp[3]*(a[i]-a[j])%p==kappa*(C[i]-C[j])%p
            assert trans(s,c,3,i)[1]==cv(-8*(c-s))*H[3,i][1]%p
            q=(trans(s,c,i,i)/trans(s,c,j,j)).log()
            assert q[1]==(a[i]-a[j])*slopes[c]*2%p
            assert q[2]==(C[i]-C[j])*(2*curve[c]-cv(F(2,3)))%p
        for s in range(2):
            r=tr(s,i,j)
            if i==0:assert r[2]*(a[i]-a[j])%p==r[1]*switches[s]*(C[i]-C[j])%p
            assert ((E(s,i)/E(s,3))[1]-H[3,i][1]*cv(-F(1,3) if s==0 else -2))%p==0
    print("switches and return types",2*6,3*6)
    rng=Random(316)
    count=[0,0,0,0]
    # 0 = horizontal, 1 = vertical. Each run has positive
    # direction and true lengths. Insert 0,1,2 pairs or turn.
    entries={}
    for i,j in product(range(4),repeat=2):
        for s in (0,1):entries[s,None,i,j]=tr(s,i,j)
        for s,c in catalog:entries[s,c,i,j]=trans(s,c,i,j)
    for trial in range(46):
        start=trial%2
        phases=[start]
        joins=[]
        for t in range(3+trial%4):
            s=phases[-1]
            opts=[None,None,1] if s==0 else [None,None,0,2]
            c=rng.choice(opts)
            joins.append(c)
            phases.append(1-s if c==None else s)
        r=len(phases)
        aa=[rng.randint(1,4) for _ in phases]
        D=[rng.randint(10,22) for _ in phases]
        n=sum(aa)
        choices=[j for j in range(r-1) if joins[j] is not None]
        Dp=D.copy()
        for j in choices:
            w=rng.randint(-3,3)
            Dp[j]+=w
            Dp[j+1]-=w
        cut={sum(aa[:j+1]):j for j in range(r-1)}
        def sign(b):
            if b not in cut:return 0
            k=cut[b]
            return phases[k+1]-phases[k]
        def rho(b):
            if b not in cut:return 0
            k=cut[b]
            return cv(catalog[phases[k],joins[k]][0]) if joins[k]!=None else 0
        def phys(b):
            j=cut[b]
            return sum(D[:j+1])+2*sum(c!=None for c in joins[:j])+int(joins[j]!=None)
        def omega(b):
            if b not in cut:return 0
            j=cut[b]
            return sign(b) if sign(b) else cv(F(8,3)*(joins[j]-phases[j]))
        total=sum(D)+2*len(choices)
        def left(b):
            if b==0:return cv(-F(1,3) if start==0 else -2)
            return omega(b)*pow(-3,phys(b),p)%p if b in cut else 0
        def right(b):
            if b==0:return cv(-F(1,3) if phases[-1]==0 else -2)
            if n-b not in cut:return 0
            factor=-sign(n-b) if sign(n-b) else omega(n-b)
            return factor*pow(-3,total-phys(n-b),p)%p
        def positions(dirs):
            return {(j,i):lam[phases[j],i]**dirs[j] for j in range(r) for i in range(4)}
        xd,yp=positions(D),positions(Dp)
        def wt(w,powers):
            y=E(start,w[0])*E(phases[-1],w[-1])
            for j,i in enumerate(w):
                y*=powers[j,i]
                if j:y*=entries[phases[j-1],joins[j-1],w[j-1],i]
            return y
        ref=wt([3]*r,xd)
        for i in range(3):
            ret=defaultdict(T)
            for a0 in range(r):
                for b0 in range(a0+1,r+1):
                    if (a0,b0)==(0,r):continue
                    ret[n-sum(aa[a0:b0])]+=wt([3]*a0+[i]*(b0-a0)+[3]*(r-b0),xd)/ref
            for t,f in ret.items():
                val=sum(left(j)*right(t-j) for j in range(t+1))
                assert f[2]*pow(-3,total,p)%p==-C[i]*inv(12)*val%p
                count[0]+=1
        # Individual marker shifts leave all true phase totals,
        # all direct slopes and all return types in order.
        def zeta(b):
            if not rho(b):return 0
            k=cut[b]
            return rho(b)*slopes[phases[k]]*(sum(D[:k+1])-sum(Dp[:k+1]))%p
        for i,j in permutations(range(3),2):
            top=E(start,i)*E(phases[-1],j)*h(i,j)
            base=drop(top,2)*wt([j]*r,xd) # remove end factors again below
            base=drop(base,2)/drop(E(start,j)*E(phases[-1],j),2)
            ret=defaultdict(T)
            for w in product((i,j),repeat=r):
                if len(set(w))==1:continue
                if sum(x!=y for x,y in zip(w,w[1:]))>3:continue
                ret[sum(d for d,m in zip(aa,w) if m==i)]+=wt(w,xd)-wt(w,yp)
            for t,f in ret.items():
                assert not any(f[:5])
                assert f[5]==base[0]*(a[i]-a[j])**2*(zeta(t)-zeta(n-t))%p
                count[1]+=1
        if start==phases[-1]:
            # Direct leading three-negative and first subleading marker position at z^6
            ret=defaultdict(T)
            for w in product(range(3),repeat=r):
                if len(set(w))<3:continue
                if sum(x!=y for x,y in zip(w,w[1:]))>4:continue
                ret[tuple(sum(t for t,k in zip(aa,w) if k==i) for i in range(3))]+=wt(w,xd)-wt(w,yp)
            for m,f in ret.items():
                assert not any(f[:6])
                g=0
                for i,j,k in permutations(range(3)):
                    u,v,w=m[i],m[j],m[k]
                    num=(a[i]-a[j])**2*zeta(u)*(-sign(n-w))-(a[k]-a[j])**2*sign(u)*zeta(n-w)
                    g+=num*h(i,j)*h(k,j)*E(start,i)[1]*E(start,k)[1]
                assert f[6]==g*(-1)**total%p
                count[2]+=1
        else:count[3]+=1
    print("return interval and variations",count)
check1()
