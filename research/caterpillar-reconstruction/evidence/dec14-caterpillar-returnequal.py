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
    # Nontrivial A=1,B=2 polarized jets, with x=0 and a period-four zeta.
    # All long runs occupied; switches are at two-site returns.
    count=0
    for ca,cb in permutations([0,2,None],2):
        for m in [0,2]:
            loc={i:m for i in [1,3,5,7,9,11]}
            if ca!=None:loc[4]=ca
            if cb!=None:loc[8]=cb
            cuts=[0]+sorted(loc)+[12]
            # Motif arrays of real sites, in slope units normalized by 2/3.
            # X/a1=40u+3/2 on these cuts, but rival has −3/2 on odd cuts.
            def half(t):
                if t not in loc:return F(0)
                return F(3-loc[t],2)
            def pos(t,changed):
                if t not in loc:return F(40*t)
                return F(40*t)+F(3,2)*(-1 if changed and t%2 else 1)
            D=[]
            for changed in [False,True]:
                L=[]
                for u,v in zip(cuts,cuts[1:]):
                    f=pos(v,changed)-pos(u,changed)-half(v)-half(u)
                    assert f>0 and f.denominator==1
                    L.append(int(f))
                D.append(L)
            assert sum(D[0])==sum(D[1])
            def rho(c):
                return catalog[1,c][0] if c!=None else F(0)
            def cost(c):
                return F(-196,3) if c==0 else F(572,9) if c==2 else F(0)
            zeta=2*rho(m)
            y=rho(ca)-rho(cb)
            e=5
            for i,j in permutations(range(3),2):
                space=defaultdict(T)
                W={(v,a,b):trans(1,c,a,b) for v,c in loc.items() for a,b in product((i,j),repeat=2)}
                r=len(cuts)-1
                for changed in range(2):
                    blocks={(u,a):lam[1,a]**D[changed][u] for u in range(r) for a in (i,j)}
                    for word in product((i,j),repeat=r):
                        mass=sum(v-u for u,v,d in zip(cuts,cuts[1:],word) if d==i)
                        if mass!=e:continue
                        term=E(1,word[0])*E(1,word[-1])
                        for k,w in enumerate(word):
                            term*=blocks[k,w]
                            if k:term*=W[cuts[k],word[k-1],w]
                        space[changed]+=term
                f=space[0]-space[1]
                assert not any(f[:7])
                expected=E(1,i)[1]*E(1,j)[1]*h(i,j)*(-1)**sum(D[0])*(C[i]-C[j])*(a[i]-a[j])**2
                assert f[7]==expected*cv(zeta*(cost(ca)-cost(cb)-y))%p
                count+=1
    print("Order-seven nontrivial mixed marker-position jets",count)
check1()
