"""Exact Bernstein net on the symmetric common-line cell."""
from fractions import Fraction as F
import sys,json
from math import comb,floor
from pathlib import Path
from itertools import product
path=Path(__file__).resolve().parent
sys.path.insert(0,str(path.parent/'qutrit-pure-quadratic-guard'))
from certify import score
assert __debug__
degree=(10,6,2,2)
nodes=list(product(*[range(n+1) for n in degree]))
def invert(n):
    def w(x,j):return comb(n,j)*x**j*(1-x)**(n-j)
    A=[[w(F(i,n),j)for j in range(n+1)]+[F(i==j) for j in range(n+1)] for i in range(n+1)]
    for j in range(n+1):
        p=A[j][j]
        assert p
        A[j]=[t/p for t in A[j]]
        for k in range(n+1):
            if k!=j:
                A[k]=[u-A[k][j]*v for u,v in zip(A[k],A[j])]
    return [v[n+1:] for v in A]
def root(delta):
    Z=[F(c,10**10) for c in json.loads((path/'coeff.json').read_text())]
    Y={}
    for node in nodes:
        u,v,t,a=[F(i,j) for i,j in zip(node,degree)]
        u*=F(4,3);r=2*v-1;a/=2
        w=1+u*u;x=u*u/w
        s=score(x,r,t,a,(1-t)/2-a,Z,u/w)
        Y[node]=(s-delta)*w**5
    for j,n in enumerate(degree):
        V=invert(n)
        Y={p:sum(val*Y[p[:j]+(i,)+p[j+1:]] for i,val in enumerate(V[p[j]])) for p in nodes}
    return Y
if __name__=="__main__":
    delta=F(sys.argv[1]) if len(sys.argv)>1 else F(3,1000)
    Y=root(delta)
    O=2**40
    N=[floor(O*Y[k]) for k in nodes]
    print('target',delta,'controls',len(N),'min',min(N),'max',max(N))
    assert len(N)==693 and max(map(abs,N))<2**60
    (path/'net.hpp').write_text('constexpr I root[693]={'+','.join(map(str,N))+'};\n')
