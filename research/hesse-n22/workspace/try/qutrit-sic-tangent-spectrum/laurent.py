"""Exact character blocks for the derivative of the full Gram matrix of squared overlaps.
Ring Q[z,z^-1,omega,i,sqrt(2)]. The argument of z is the common edge phase.
"""
from fractions import Fraction as F
from itertools import product,combinations,permutations
from functools import lru_cache
if not __debug__:raise ValueError('Run without -O')
class L(dict):
    # Keys give powers of z, omega, i, sqrt(2), in this order.
    def __init__(self,x):
        if not isinstance(x,dict):x={(0,0,0,0):x}
        super().__init__((k,F(v))for k,v in x.items()if v)
    def __add__(self,x):
        if not isinstance(x,L):x=L(x)
        t=dict(self)
        for k,r in x.items():t[k]=t.get(k,0)+r
        return L(t)
    __radd__=__add__
    def __neg__(self):return L({k:-q for k,q in self.items()})
    def __sub__(self,x):return self+(-x)
    def __rsub__(self,x):return -self+x
    def __mul__(self,x):
        if not isinstance(x,L):return L({k:q*x for k,q in self.items()})
        d={}
        for (z,w,i,b),p in self.items():
            for (Z,W,I,B),q in x.items():
                t=p*q*(-1)**((i+I)//2)*2**((b+B)//2)
                for k,r in (((0,-1),(1,-1))if w+W==2 else ((w+W,1),)):
                    key=z+Z,k,(i+I)%2,(b+B)%2
                    d[key]=d.get(key,0)+r*t
        return L(d)
    __rmul__=__mul__
    def __pow__(self,n):
        assert type(n)==int and n>=0
        return L(1) if n==0 else self*(self**(n-1))
    def bar(self):
        return sum((L({(-z,0,i,b):p*(-1)**i})*om**(2*w) for (z,w,i,b),p in self.items()),L(0))
    def real2(self):return self+self.bar()
z=L({(1,0,0,0):1})
om=L({(0,1,0,0):1})
im=L({(0,0,1,0):1})
u=L({(0,0,0,1):F(1,2)})
def dot(x,y):return sum(r.bar()*s for r,s in zip(x,y))
def move(g,x):
    a,b=g
    X=[q*om**((j*b)%3)for j,q in enumerate(x)]
    return X[-a:]+X[:-a]
group=list(product(range(3),repeat=2))
def diff(g,h):return tuple((a-b)%3 for a,b in zip(g,h))
zero=(0,0)
def chi(K,g):return om**(sum(a*b for a,b in zip(K,g))%3)
def vectors(g):
    v=move(g,[u,-z*u,L(0)])
    f=move(g,[u,z*u,L(0)])
    h=move(g,[L(0),L(0),L(1)])
    return v,[f,[im*r for r in f],h,[im*r for r in h]]
@lru_cache(None)
def D(g,h):
    v,T=vectors(g);w,_=vectors(h)
    return [(dot(t,w)*dot(w,v)).real2() for t in T]
def normal(g):
    # First block row of D^T D. Off-diagonal block from both ordered pairs.
    if g!=zero:return [[2*x*y for y in D(g,zero)]for x in D(zero,g)]
    Z=[D(zero,h)for h in group]
    return [[2*sum(v[i]*v[j]for v in Z)for j in range(4)]for i in range(4)]
def det(M):
    n=len(M)
    z=L(0)
    for p in permutations(range(n)):
        t=L((-1)**sum(p[i]>p[j]for i,j in combinations(range(n),2)))
        for i,j in enumerate(p):t=t*M[i][j]
        z+=t
    return z
def verify():
    N={g:normal(g)for g in group}
    for g,h in product(group,repeat=2):
        v,T=vectors(g);w,_=vectors(h)
        assert dot(v,w)*dot(w,v)==L(1 if g==h else F(1,4))
        assert D(g,h)==D(zero,diff(h,g))
    a=F(9,2)
    def root(k):return L(3)-F(3,2)*(z**3*om**k).real2()
    for K in group:
        H=[[sum(chi(K,g)*N[g][i][j]for g in group)for j in range(4)]for i in range(4)]
        assert all(H[i][j]==H[j][i].bar()for i,j in product(range(4),repeat=2))
        if K==zero:vals=[L(0),L(0),root(0),root(0)]
        elif K[1]!=0:vals=[L(0),L(a),L(a),L(a)]
        else:vals=[L(0),L(a),root(1),root(2)]
        for m in range(1,5):
            prod=L(0);ref=L(0)
            for J in combinations(range(4),m):
                prod+=det([[H[i][j]for j in J]for i in J])
                u=L(1)
                for i in J:u=u*vals[i]
                ref+=u
            assert prod==ref,(K,m,prod,ref)
        print(K,"characteristic coefficients verified")
    print("PASS 9 character blocks, 36 eigenvalues and covariance of all derivative rows")
if __name__=="__main__":verify()
