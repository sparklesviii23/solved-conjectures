# Finite-field truncated Taylor checks for dec14-caterpillar-lattice.md.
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
xs = [(1+eps)**j for j in range(4)]
S = sum(xs)
B = [S-x for x in xs]
def lift(start,f):
    a = T(start)
    assert f(a)[0] == 0
    df = (f(a+eps)-f(a))[1]
    for i in range(1,sz):
        a -= eps**i * (f(a)[i]*inv(df))
    assert f(a) == T()
    return a

def dot(u,v):
    return sum(x*a*b for x,a,b in zip(xs,u,v))
def sec(t):
    return sum(x/(x+t) for x in xs)-1
lam = [lift(3,sec)]
vec = [[(x+lam[0]).recip() for x in xs]]
slopes = [None]
def negsec(t):
    return sum(x/(T(x[1:])-t) for x in xs)-eps
for a in range(4,p):
    if sum(inv(j-a) for j in range(4)) % p == 0:
        aa = lift(a,negsec)
        slopes.append(a)
        lam.append(-1-eps*aa)
        vec.append([(T(x[1:])-aa).recip() for x in xs])
assert len(lam) == 4
nu = [dot(y,y).recip() for y in vec]
mu = [nu[0]]+[v*eps**2 for v in nu[1:]]
H = [S+l-m for l,m in zip(lam,mu)]
K = [dot(y,B) for y in vec]
Z = [[dot(y,[b*t for b,t in zip(B,w)]) for w in vec] for y in vec]
I = (1,2,3)
ell = {i:(-lam[i]).log() for i in I}
gg = {i:(H[i]/3).log()+ell[i]/3 for i in I}
for i,j in permutations(I,2):
    assert nu[i][0] == (9*inv(80)%p if 2*slopes[i]%p == 3 else inv(10))
    assert gg[i][1] == 2 and ell[i][1] == slopes[i]
    assert (9*(gg[i]-gg[j])[2]-197*(nu[i][0]-nu[j][0]))%p == 0
assert nu[0][0] == 4 and lam[0][0] == 3

@lru_cache(None)
def amplitude(word):
    v = K[word[0]]*K[word[-1]]
    for i in word:
        v *= nu[i]
    for i,j in zip(word,word[1:]):
        v *= Z[i][j]
    return v

@lru_cache(None)
def power(i,d):
    return lam[i]**d

def check(a,d):
    r = len(a)
    A = sum(a)
    D = sum(d)
    X = D-r*inv(3)
    t = [sum(a[:j]) for j in range(r+1)]
    z = [sum(d[:j]) for j in range(r+1)]
    y = [z[j]-j*inv(3) for j in range(r+1)]
    cuts = defaultdict(list)
    ints = defaultdict(list)
    for k in range(1,r):
        cuts[t[k]].append((k,y[k]))
        cuts[A-t[k]].append((r-k,X-y[k]))
        for b in range(1,k):
            ints[t[k]-t[b]].append(y[k]-y[b])

    # Independent raw projector terms, grouped by direction masses.
    G = defaultdict(T)
    for palette in [(0,1),I]:
        for w in product(palette,repeat=r):
            if len(set(w)) <= 1:
                continue
            m = [0]*4
            s = [0]*4
            for i,u,b in zip(w,a,d):
                m[i] += u
                s[i] += b
            term = amplitude(w)
            for i in palette:
                term *= power(i,s[i])
            G[tuple(m)] += term

    count = [0,0,0]
    for i,j in permutations(I,2):
        l = ell[i]-ell[j]
        g = gg[i]-gg[j]
        normal = -lam[i]*lam[j]*mu[i]*mu[j]/H[i]*H[j]**(r-1)*power(j,D)
        for u in range(1,A):
            m = [0]*4
            m[i],m[j] = u,A-u
            s = T()
            for k,v in cuts[u]:
                s += 1+l*v+(l*v)**2/2+(l*v)**3/6+g*k+g*k*l*v
            for b,c,ivs in [(j,i,ints[u]),(i,j,[X-v for v in ints[A-u]])]:
                s -= mu[b]*lam[b]/(lam[c]*H[b])*(len(ivs)+l*sum(ivs))
            assert G[tuple(m)] == normal*s,(a,d,m,G[tuple(m)],normal*s)
            count[0] += 1

    # Three negative modes: every preassigned pair of distinct internal cuts.
    lead = -1 if D%2 else 1
    for i in I:
        lead = lead*nu[i][0]%p
    lead = lead*pow(3,r-3,p)%p
    expected = defaultdict(T)
    for b in range(1,r):
        for k in range(b+1,r):
            for i,j,h in permutations(I):
                m = [0]*4
                m[i],m[j],m[h] = t[b],t[k]-t[b],A-t[k]
                first = slopes[i]+slopes[h]
                for color,L,U in [(i,b,z[b]),(j,k-b,z[k]-z[b]),(h,r-k,D-z[k])]:
                    first += (nu[color][1]*inv(nu[color][0])
                              +(L-1)*(6-slopes[color])*inv(3)
                              +U*slopes[color])
                expected[tuple(m)] += lead*eps**6*(1+first*eps)
    for m in set(G)|set(expected):
        if all(m[i] for i in I):
            assert G[m] == expected[m]
            count[1] += 1

    # Mixed positive and negative modes, including endpoint factors.
    W = [1]+[4]*(r-1)+[1]
    predicted = defaultdict(int)
    for k in range(1,r+1):
        for b in range(k):
            predicted[t[k]-t[b]] += W[k]*W[b]*pow(-3,z[b]-z[k],p)
    normal = lam[0]**2*mu[0]*H[0]**(r-1)*power(0,D)
    for u in range(1,A):
        raw = G[(A-u,u,0,0)]/normal
        assert raw[:3] == (0,0,nu[1][0]*inv(36)*predicted[u]%p)
        count[2] += 1
    return count

if __name__ == '__main__':
    rng = Random(31785)
    totals = [0,0,0]
    for r in range(2,8):
        for itr in range(12):
            a = [rng.randint(1,1+itr%4) for j in range(r)]
            d = [rng.randint(-4,5) for j in range(r)]
            counts = check(a,d)
            totals = [x+y for x,y in zip(totals,counts)]
    print(totals)
