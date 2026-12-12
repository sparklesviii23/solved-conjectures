"""Independent finite-field audit of all signed cost transfers and all targets."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import replay as r
from itertools import permutations
from math import prod
p=1009
if not __debug__:raise ValueError('Run without -O')
assert all(p%k for k in range(2,32))
om=next(k for k in range(2,p) if pow(k,3,p)==1)
def inv(x):
    assert x%p
    return pow(x,-1,p)
def dot(a,b):return sum(u*v for u,v in zip(a,b))%p
def test(data,ph):
    # Two-Trine. Remove the common 1/sqrt(3) column normalization.
    w=next(t for t in range(2,p) if t*t%p==2)
    def row(j,h):
        return [1,w*pow(om,h*j,p) if j<3 else 0,w*pow(om,h*j,p) if j>=3 else 0]
    v=[[t*pow(ph,h*j,p)%p for t in row(j,h)] for h in (1,-1) for j in range(6)]
    V,U=v[:6],v[6:]
    for i in range(3):
        for j in range(3):
            assert sum(b[i]*u[j] for b,u in zip(V,U))%p==6*(i==j)
    G=[[dot(u,b)*inv(3)%p for b in V] for u in U]
    # One cost ray per mark, obtained by projecting arbitrary coordinates.
    def proj(q,u,b):
        t=dot(q,u)*inv(3)
        return [(a-y*t)%p for a,y in zip(q,b)]
    C=[proj([1,i+5,i*i+3],U[i],V[i]) for i in range(6)]
    D=[proj([1,i+5,i*i+3],V[i],U[i]) for i in range(6)]
    s=[dot(q,b) for q,b in zip(C,D)]
    assert all(not dot(q,b) for q,b in zip(C,U))
    assert all(not dot(q,b) for q,b in zip(D,V))
    assert sum(s)%p
    def mark(J,h,m):
        a,b,x=m
        z=prod(G[J[e//4]][J[e%4]] for e in x)
        return z*(s[J[h]] if a<0 else dot(D[J[h]],V[J[a]])*dot(U[J[b]],C[J[h]])*inv(3))%p
    tri=list(permutations(range(6),3))
    def total(A):
        assert not set(A)-{r.ZERO}
        result=0
        for h,Y in enumerate(A[r.ZERO]):
            for m,k in Y.items():
                result+=k*sum(mark(J,h,m) for J in tri)
        return result*inv(6)%p
    for i in range(len(data['z'])):
        z=[0]*len(data['z']);z[i]=1;z[-1]=1
        H=r.Proof({**data,'z':z})
        H.targets()
        assert total(H.C)==20*sum(s)*H.mult%p,i
    quad=list(permutations(range(6),4))
    n=0
    for k,i,j,x,t,b in data['transfer']:
        if k:continue
        n+=1
        H=r.Proof({**data,'transfer':[[k,i,j,x,t,1]]})
        H.transfers()
        m=(i,j,tuple(x));mm=r.adjoint(m)
        a=sum(mark(J,0,m)+mark(J,0,mm) for J in quad)
        assert (total(H.C)+a*81*inv(32)*H.mult)%p==0,n
    print('base phase',ph,'targets',len(data['z']),'transfers',n)
data=r.read(sys.argv[1])
test(data,1);test(data,23)
print('PASS')
