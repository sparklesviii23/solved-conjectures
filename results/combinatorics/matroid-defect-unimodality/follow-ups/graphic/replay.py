"""Direct classical catalecticant ranks over Q for M(G_t), and exact profile formula checks."""
import math,sys, itertools
from sympy.polys.matrices import DomainMatrix
from sympy import ZZ

def C(n,k):return math.comb(n,k) if 0<=k<=n else 0
def profiles(t):
    s=t-2;r=t+1;I=lambda j:min(C(s-1,j),C(s-1,j-1))
    even=lambda d:sum(c*C(s,d-a) for a,c in enumerate([1,6,6,1]))
    odd=lambda d:s*sum(c*C(s-1,d-1-a) for a,c in enumerate([1,3,1]))
    h0=[even(d)+odd(d) for d in range(r+1)]
    delta=[C(s,d-1)+s*(I(d-1)+2*I(d-2)) for d in range(r+1)]
    def published(d):
        return sum(c*C(s,r-d-a) for a,c in enumerate([1,6,7,1]))+s*(C(s-1,d-1)+I(d-1)+3*C(s-1,d-2)+2*I(d-2)+C(s-1,d-3))
    assert all(delta[d]+h0[d]==published(d) for d in range(r+1))
    assert all(delta[i]<=delta[i+1] for i in range(delta.index(max(delta))))
    assert all(delta[i]>=delta[i+1] for i in range(delta.index(max(delta)),r))
    return h0,delta

def exact_class(t):
    e=[(0,1),(2,3)]+[(i,j+2) for i in range(2) for j in range(t)]
    return exact_graph(t+2,e)

def exact_graph(n,e):
    r=n-1
    def merge(par,a,b):
        x,y=par[a],par[b]
        if x==y:return par
        lo,hi=sorted([x,y]);return tuple(lo if i==hi else i for i in par)
    start=tuple(range(n));layers=[{start}]
    for k in range(r):
        layers.append({q for p in layers[-1] for x,y in e if (q:=merge(p,x,y))!=p})
    def connected(p,q):
        par=p
        for a,b in enumerate(q):par=merge(par,a,b)
        return len(set(par))==1
    h=[]
    for d in range((r//2)+1):
        p,q=sorted(layers[d]),sorted(layers[r-d])
        matrix=[[int(connected(x,y)) for y in q] for x in p]
        h.append(DomainMatrix.from_list(matrix,ZZ).rank())
    return (h+h[-2::-1]) if r%2==0 else (h+h[::-1])

if __name__=='__main__':
    end=int(sys.argv[1]) if len(sys.argv)>1 else 5
    for t in range(3,end+1):
        actual=exact_class(t);hyp,delta=profiles(t);assert actual==hyp,(actual,hyp)
        print(f't={t} H0={actual}; delta={delta}', flush=True)
    for t in range(3,251):profiles(t)
    print('Exact analytic coefficient cross-check t=3..250.')
